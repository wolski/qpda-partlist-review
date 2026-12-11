"""The comparison as data: one JSON document the viewer reads and other tools can consume.

The export holds the part list, its tables as configured, the active tool entries with their profiles, every review the
comparison shows, and the scores. The viewer draws it and computes no score of its own.
"""

from __future__ import annotations

import json
from collections import Counter
from dataclasses import asdict
from datetime import UTC, datetime
from fractions import Fraction
from pathlib import Path

from qpda_partlist_review.assemble import (
    PROJECT_TITLE,
    SCORE_LEVELS,
    Comparison,
    ReviewRun,
    adversary_findings,
    load_comparison,
    short_name,
)
from qpda_partlist_review.fields import read_tsv
from qpda_partlist_review.partlist import TABLES, Part, Partlist
from qpda_partlist_review.profile import ComponentProfile, ToolProfile
from qpda_partlist_review.runner import repository_state
from qpda_partlist_review.sync import read_standards, standard_anchors
from qpda_partlist_review.tools import ToolEntry, tool_path

EXPORT_FORMAT = 2
"""Version of the export's structure; the viewer refuses other versions."""

EXPORT_FILE = "qpdac.json"
"""File name of the export."""

REPOSITORY = "https://github.com/wolski/qpda-partlist-review"
"""Public repository of the comparison."""

STANDARDS_URL = "https://stats-devguide.ropensci.org/standards.html"
"""Published rOpenSci statistical software standards, with one anchor per standard."""

type Json = dict[str, object]
"""A JSON object."""


def export_data(root: Path, now: datetime | None = None) -> Json:
    """Return the comparison as one JSON object, in the structure of ``schema/qpdac.schema.json``.

    Args:
        root: Repository root.
        now: Time to record as the export time; defaults to the current time.

    Raises:
        QpdaError: If any input is invalid.
    """
    comparison = load_comparison(root)
    partlist = comparison.partlist
    commit, dirty = repository_state(root)
    anchors = standard_anchors(read_standards(root))
    cited = sorted({code for part in partlist.parts for c in part.criteria for code in c.standards})
    generated = (now or datetime.now(UTC)).strftime("%Y-%m-%dT%H:%M:%SZ")
    return {
        "format": EXPORT_FORMAT,
        "title": PROJECT_TITLE,
        "repository": REPOSITORY,
        "build": {"commit": commit, "dirty": dirty, "generated": generated},
        "standards": {
            "url": STANDARDS_URL,
            "repository": partlist.standards_source.repository,
            "commit": partlist.standards_source.commit,
            "labels": dict(partlist.standards_source.labels),
            "pages": {code: anchors[code] for code in cited},
        },
        "parts": [_part(part) for part in partlist.parts],
        "tables": _tables(root),
        "vocabularies": _vocabularies(partlist),
        "models": _models(comparison.runs),
        "tools": [
            _tool(root, entry, comparison.profiles[entry.tool]) for entry in comparison.entries
        ],
        "runs": [_run(run) for run in comparison.runs],
        "scores": _scores(comparison),
    }


def write_export(root: Path, folder: Path) -> Path:
    """Write the export to ``folder/qpdac.json``, creating the folder.

    Returns:
        Path of the written file.
    """
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / EXPORT_FILE
    text = json.dumps(export_data(root), ensure_ascii=False, indent=1)
    path.write_text(text + "\n", encoding="utf-8")
    return path


def _tables(root: Path) -> list[Json]:
    """Return the part-list tables as their files hold them: columns and rows of cells."""
    return [
        {
            "id": Path(path).stem,
            "path": path,
            "columns": list(columns),
            "rows": [
                [row[column] for column in columns] for row, _ in read_tsv(root / path, columns)
            ],
        }
        for path, columns in TABLES
    ]


def _part(part: Part) -> Json:
    return {
        "id": part.id,
        "title": part.title,
        "label": part.label(),
        "covers": part.covers,
        "criteria": [
            {
                "id": criterion.id,
                "title": criterion.title,
                "family": criterion.family,
                "status": criterion.status,
                "statement": criterion.statement,
                "standards": list(criterion.standards),
            }
            for criterion in part.criteria
        ],
        "features": [
            {
                "id": feature.id,
                "label": feature.label,
                "description": feature.description,
                "prepaired_row": feature.prepaired_row,
                "class": feature.feature_class,
                "caution": feature.caution,
                "references": list(feature.references),
                "terms": [
                    {"snapshot": ref.snapshot, "id": ref.term.id, "relation": ref.relation}
                    for ref in feature.psi_terms
                ],
            }
            for feature in part.features
        ],
    }


def _vocabularies(partlist: Partlist) -> list[Json]:
    return [
        {
            "id": vocabulary.id,
            "title": vocabulary.title,
            "source_url": vocabulary.source_url,
            "path": f"config/{vocabulary.path.as_posix()}",
            "terms": [asdict(term) for term in vocabulary.terms.values()],
        }
        for vocabulary in partlist.vocabularies
    ]


def _models(runs: tuple[ReviewRun, ...]) -> list[Json]:
    first = {run.label: run for run in reversed(runs)}
    return [
        {
            "label": label,
            "name": first[label].name(),
            "model": first[label].model(),
            "short": first[label].short_model(),
        }
        for label in sorted(first)
    ]


def _tool(root: Path, entry: ToolEntry, profile: ToolProfile | None) -> Json:
    measured = {(c.name, c.repository, c.version): c for c in profile.components} if profile else {}
    citations = {paper.doi: paper.cited_by_count for paper in profile.papers} if profile else {}
    return {
        "id": entry.tool,
        "title": entry.title,
        "excluded_parts": list(entry.excluded_parts),
        "yaml": tool_path(root, entry.tool).read_text(encoding="utf-8"),
        "profiled_on": profile.measured_on if profile else None,
        "papers": [{"doi": doi, "cited_by": citations.get(doi)} for doi in entry.papers],
        "components": [
            {
                "name": component.name,
                "repository": component.repository,
                "version": component.version,
                "licence": component.licence,
                "language": component.language,
                "parts": list(component.parts) if component.parts is not None else None,
                "profile": _component_profile(
                    measured.get((component.name, component.repository, component.version))
                ),
            }
            for component in entry.components
        ],
    }


def _component_profile(component: ComponentProfile | None) -> Json | None:
    if component is None:
        return None
    history = component.history
    stats = history.stats
    return {
        "first_commit": history.first_commit,
        "last_commit": history.last_commit,
        "commits": history.commits,
        "contributors": history.contributors,
        "tags": history.tags,
        "stats": None
        if stats is None
        else {
            "revision": stats.revision,
            "first_revision": stats.first_revision,
            "last_revision": stats.last_revision,
            "first_ai_date": stats.first_ai_date,
            "first_ai_revision": stats.first_ai_revision,
            "ai_commits": stats.ai_commits,
            "source_lines": stats.source_lines,
            "ci_configs": len(stats.ci_paths),
            "coverage_configured": stats.coverage_configured,
            "coverage_percent": stats.coverage_percent,
            "coverage_source": stats.coverage_source,
        },
    }


def _run(run: ReviewRun) -> Json:
    review = run.review
    disputed = run.disputed()
    false_claims = run.false_claims()
    findings = [
        *(
            {
                "label": feature.label,
                "status": feature.status,
                "proposed": False,
                "name": short_name(feature.implementation) if feature.found() else None,
                "implementation": feature.implementation,
                "evidence": feature.evidence,
                "documentation": feature.documentation,
                "note": feature.note,
                "false_claim": feature.label in false_claims,
            }
            for feature in review.features
        ),
        *(
            {
                "label": feature.label,
                "status": "found",
                "proposed": True,
                "name": short_name(feature.implementation),
                "implementation": feature.implementation,
                "evidence": feature.evidence,
                "documentation": feature.documentation,
                "note": "",
                "false_claim": feature.label in false_claims,
            }
            for feature in review.new_features
        ),
    ]
    return {
        "tool": review.tool,
        "part": review.part,
        "label": run.label,
        "harness": run.harness(),
        "effort": run.info.effort if run.info else None,
        "report": run.path.as_posix(),
        "verdicts": [
            {
                "criterion": verdict.criterion,
                "verdict": verdict.verdict,
                "reason": " ".join(verdict.reason.split()),
                "disputed": verdict.criterion in disputed,
            }
            for verdict in review.verdicts
        ],
        "features": findings,
        "defects": [
            {"summary": " ".join(defect.summary.split()), "evidence": defect.evidence.strip()}
            for defect in review.defects
        ],
        "adversaries": [
            {
                "label": adversary.label,
                "model": adversary.review.model,
                "report": adversary.path.as_posix(),
                "findings": adversary_findings(adversary, review),
            }
            for adversary in run.adversaries
        ],
    }


def _scores(comparison: Comparison) -> list[Json]:
    """Return the share of ✓ verdicts per model (``None``: all models), tool and part
    (``None``: every part), for every combination with at least one verdict."""
    ticks: Counter[tuple[str | None, str, str | None]] = Counter()
    votes: Counter[tuple[str | None, str, str | None]] = Counter()
    for run in comparison.runs:
        review = run.review
        for model in (None, run.label):
            for part in (None, review.part):
                key = (model, review.tool, part)
                ticks[key] += sum(verdict.verdict == "✓" for verdict in review.verdicts)
                votes[key] += len(review.verdicts)
    return [
        _score(model, tool, part, ticks[model, tool, part], count)
        for (model, tool, part), count in votes.items()
        if count > 0
    ]


def _score(model: str | None, tool: str, part: str | None, ticks: int, votes: int) -> Json:
    share = Fraction(ticks, votes)
    return {
        "model": model,
        "tool": tool,
        "part": part,
        "ticks": ticks,
        "votes": votes,
        "percent": int(share * 100 + Fraction(1, 2)),
        "level": min(SCORE_LEVELS - 1, int(share * SCORE_LEVELS)),
    }
