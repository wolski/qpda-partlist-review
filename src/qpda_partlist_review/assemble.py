"""Assembly of all reviews into ``comparison.qmd``, and its rendering with Quarto."""

from __future__ import annotations

import subprocess
from dataclasses import dataclass
from pathlib import Path

from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.partlist import Part, Partlist, load_partlist
from qpda_partlist_review.profile import GitHistory, ToolProfile, load_profile
from qpda_partlist_review.reports import (
    ADVERSARY_FILE,
    REPORT_FILE,
    AdversaryReview,
    Review,
    load_adversary,
    load_review,
)
from qpda_partlist_review.runinfo import RunInfo, load_run_info
from qpda_partlist_review.tools import Component, ToolEntry, load_tool, tool_ids

COMPARISON_FILE = "comparison.qmd"
"""Assembled comparison, at the repository root."""

MARK = "†"
"""Marks a verdict disputed, or a feature found a false claim, by an adversary review."""

MISSING = "—"
"""Cell content for a value that does not exist."""

FRONT_MATTER = """\
---
title: "QPDA tools compared part by part"
format:
  html:
    toc: true
    embed-resources: true
  docx:
    toc: true
execute:
  eval: false
---
"""


@dataclass(frozen=True)
class AdversaryRun:
    """An adversary review, with its folder name and path relative to the repository root."""

    label: str
    path: Path
    review: AdversaryReview


@dataclass(frozen=True)
class ReviewRun:
    """A review, with its folder name, path relative to the repository root, adversaries, and
    the runner's ``run.json`` if the folder has one."""

    label: str
    path: Path
    review: Review
    adversaries: tuple[AdversaryRun, ...]
    info: RunInfo | None = None

    def harness(self) -> str:
        """Return the harness with its version: from ``run.json``, else from the report."""
        return self.info.harness_label() if self.info else self.review.harness

    def model(self) -> str:
        """Return the model id: from ``run.json``, else from the report."""
        return self.info.model if self.info else self.review.model

    def disputed(self) -> frozenset[str]:
        """Return the criteria whose verdicts any adversary review disputed."""
        return frozenset(c for run in self.adversaries for c in run.review.disputed())

    def false_claims(self) -> frozenset[str]:
        """Return the feature labels any adversary review found to be false claims."""
        return frozenset(label for run in self.adversaries for label in run.review.false_claims())


def collect_runs(root: Path, partlist: Partlist) -> list[ReviewRun]:
    """Read every review under ``reviews/`` with its adversary reviews.

    Reviews are ordered by tool, part and folder name.

    Raises:
        QpdaError: If a report is invalid, or its tool or part disagrees with its folder.
    """
    runs: list[ReviewRun] = []
    for report in sorted((root / "reviews").glob(f"*/*/*/{REPORT_FILE}")):
        review = load_review(report, partlist)
        _check_place(report, root, review.tool, review.part)
        adversaries: list[AdversaryRun] = []
        for path in sorted(report.parent.glob(f"adversary/*/{ADVERSARY_FILE}")):
            adversary = load_adversary(path, partlist)
            _check_place(path, root, adversary.tool, adversary.part)
            adversaries.append(AdversaryRun(path.parent.name, path.relative_to(root), adversary))
        runs.append(
            ReviewRun(
                report.parent.name,
                report.relative_to(root),
                review,
                tuple(adversaries),
                load_run_info(report.parent),
            )
        )
    return runs


def assemble(root: Path) -> Path:
    """Write ``comparison.qmd`` from the part list, tool entries, profiles and reviews.

    The document has a tool profile table, a feature matrix and a verdict table per part,
    and a numbered list of the reports with their adversary reviews.

    Args:
        root: Repository root.

    Returns:
        Path of the written file.

    Raises:
        QpdaError: If any input is invalid.
    """
    partlist = load_partlist(root)
    entries = [load_tool(root, tool_id) for tool_id in tool_ids(root)]
    profiles = {entry.tool: load_profile(root, entry.tool) for entry in entries}
    runs = collect_runs(root, partlist)
    unknown = sorted({run.review.tool for run in runs} - set(profiles))
    if unknown:
        raise QpdaError(f"reviews of {', '.join(unknown)} have no tool entry in tools/")
    ordered = [run for part in partlist.parts for run in runs if run.review.part == part.id]
    numbers = {run.path: number for number, run in enumerate(ordered, start=1)}
    lines = [
        FRONT_MATTER,
        "Assembled by `qpda assemble` from `partlist.yaml`, `tools/` and `reviews/`; "
        "do not edit by hand.",
        "",
        *_profile_section(entries, profiles),
        *_feature_section(partlist, entries, runs),
        *_verdict_section(partlist, ordered, numbers),
        *_details_section(partlist, ordered),
    ]
    path = root / COMPARISON_FILE
    path.write_text("\n".join(lines).rstrip("\n") + "\n", encoding="utf-8")
    return path


def render_command(formats: tuple[str, ...] = ("html", "docx")) -> list[str]:
    """Return the Quarto command that renders ``comparison.qmd``."""
    return ["quarto", "render", COMPARISON_FILE, "--to", ",".join(formats)]


def render(root: Path, formats: tuple[str, ...] = ("html", "docx")) -> None:
    """Render ``comparison.qmd`` with Quarto, in the repository root.

    Raises:
        QpdaError: If the file is missing, Quarto is not installed, or rendering fails.
    """
    if not (root / COMPARISON_FILE).is_file():
        raise QpdaError(f"{root / COMPARISON_FILE}: file not found; run qpda assemble first")
    command = render_command(formats)
    try:
        completed = subprocess.run(command, cwd=root, check=False)
    except FileNotFoundError as error:
        raise QpdaError("quarto: not found on PATH") from error
    if completed.returncode != 0:
        raise QpdaError(f"{' '.join(command)} exited with status {completed.returncode}")


def _check_place(path: Path, root: Path, tool: str, part: str) -> None:
    folder_tool, folder_part = path.relative_to(root).parts[1:3]
    if (tool, part) != (folder_tool, folder_part):
        raise QpdaError(
            f"{path}: reports on {tool}/{part} but is filed under {folder_tool}/{folder_part}"
        )


def _cell(value: str) -> str:
    return value.replace("|", "\\|").replace("\n", " ")


def _table(header: list[str], rows: list[list[str]]) -> list[str]:
    return [
        "| " + " | ".join(_cell(value) for value in header) + " |",
        "| " + " | ".join("---" for _ in header) + " |",
        *("| " + " | ".join(_cell(value) for value in row) + " |" for row in rows),
        "",
    ]


def _profile_section(
    entries: list[ToolEntry], profiles: dict[str, ToolProfile | None]
) -> list[str]:
    components: list[list[str]] = []
    papers: list[list[str]] = []
    measured: list[str] = []
    for entry in entries:
        profile = profiles[entry.tool]
        measured.append(f"{entry.tool} {profile.measured_on if profile else 'not profiled'}")
        history = {c.name: c.history for c in profile.components} if profile else {}
        citations = {p.doi: str(p.cited_by_count) for p in profile.papers} if profile else {}
        components += [_component_row(entry.tool, c, history.get(c.name)) for c in entry.components]
        papers += [[entry.tool, doi, citations.get(doi, MISSING)] for doi in entry.papers]
    header = ["Tool", "Component", "Version", "Licence", "Language", "First commit"]
    header += ["Last commit", "Commits", "Contributors", "Tags"]
    return [
        "# Tool profiles",
        "",
        "Repository history up to the pinned version; citations from OpenAlex. "
        f"Measured on: {'; '.join(measured) or 'no tools'}.",
        "",
        *_table(header, components),
        *_table(["Tool", "Paper (DOI)", "Cited by"], papers),
    ]


def _component_row(tool: str, component: Component, history: GitHistory | None) -> list[str]:
    row = [tool, component.name, component.version, component.licence, component.language]
    if history is None:
        return [*row, *[MISSING] * 5]
    counts = [history.commits, history.contributors, history.tags]
    return [*row, history.first_commit, history.last_commit, *[str(count) for count in counts]]


def _feature_section(
    partlist: Partlist, entries: list[ToolEntry], runs: list[ReviewRun]
) -> list[str]:
    false_claims = {
        (run.review.tool, run.review.part, label) for run in runs for label in run.false_claims()
    }
    lines = [
        "# Features",
        "",
        "Methods declared in each tool entry, not judged; "
        f"{MARK} an adversary review found the declared method absent at the pinned version.",
        "",
    ]
    for part in partlist.parts:
        labels = [feature.label for feature in part.features]
        extra = sorted({f.label for e in entries for f in e.claim(part.id).features} - set(labels))
        rows: list[list[str]] = []
        for label in labels + extra:
            row = [label if label in labels else f"{label} (new label)"]
            for entry in entries:
                names = [
                    f.implementation for f in entry.claim(part.id).features if f.label == label
                ]
                mark = MARK if (entry.tool, part.id, label) in false_claims else ""
                row.append(", ".join(names) + mark)
            rows.append(row)
        table = _table(["Feature", *[e.tool for e in entries]], rows) if rows else []
        lines += [f"## {part.title}", "", *(table or ["No feature rows.", ""])]
    return lines


def _verdict_section(
    partlist: Partlist, ordered: list[ReviewRun], numbers: dict[Path, int]
) -> list[str]:
    lines = [
        "# Verdicts",
        "",
        '✓ met; ✗ not met; "not claimed": not offered in this part; '
        f"{MARK} disputed by an adversary review; {MISSING} no verdict. "
        "Criteria marked (candidate) belong to a family not yet agreed. "
        "Column numbers refer to the Details.",
        "",
    ]
    for part in partlist.parts:
        runs = [run for run in ordered if run.review.part == part.id]
        lines += [f"## {part.title}", ""]
        if not runs:
            lines += ["No reviews yet.", ""]
            continue
        header = ["Criterion"]
        header += [f"{run.review.tool}, {run.label} ({numbers[run.path]})" for run in runs]
        lines += _table(
            header, [_verdict_row(part, index, runs) for index in range(len(part.criteria))]
        )
    return lines


def _verdict_row(part: Part, index: int, runs: list[ReviewRun]) -> list[str]:
    criterion = part.criteria[index]
    row = [criterion.id + (" (candidate)" if criterion.status == "candidate" else "")]
    for run in runs:
        verdict = run.review.verdict(criterion.id)
        mark = MARK if criterion.id in run.disputed() else ""
        row.append(verdict.verdict + mark if verdict else MISSING)
    return row


def _details_section(partlist: Partlist, ordered: list[ReviewRun]) -> list[str]:
    lines = ["# Details", ""]
    if not ordered:
        lines += ["No reviews yet.", ""]
    for number, run in enumerate(ordered, start=1):
        review = run.review
        title = partlist.part(review.part).title
        adversaries = "; ".join(_adversary_summary(adversary) for adversary in run.adversaries)
        lines.append(
            f"{number}. {review.tool}, {title}: [{run.label}]({run.path.as_posix()}), "
            f"{run.harness()} / {run.model()}. Adversary reviews: {adversaries or 'none'}."
        )
    return [*lines, ""]


def _adversary_summary(run: AdversaryRun) -> str:
    review = run.review
    return (
        f"[{run.label}]({run.path.as_posix()}), prompt check {review.prompt_check}, "
        f"verdicts disputed {len(review.disputed())} of {len(review.verdict_checks)}, "
        f"false feature claims {len(review.false_claims())}"
    )
