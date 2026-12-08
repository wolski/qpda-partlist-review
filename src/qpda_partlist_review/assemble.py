"""Assembly of all reviews into ``comparison.md``."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.partlist import Part, Partlist, load_partlist
from qpda_partlist_review.profile import GitHistory, ToolProfile, load_profile
from qpda_partlist_review.reports import (
    ADVERSARY_FILE,
    REPORT_FILE,
    AdversaryReview,
    Defect,
    Review,
    Verdict,
    load_adversary,
    load_review,
)
from qpda_partlist_review.runinfo import RunInfo, load_run_info
from qpda_partlist_review.tools import Component, ToolEntry, load_tool, tool_ids

COMPARISON_FILE = "comparison.md"
"""Assembled comparison, at the repository root."""

MARK = "†"
"""Marks a verdict disputed, or a feature found a false claim, by an adversary review."""

MISSING = "—"
"""Cell content for a value that does not exist."""

NOT_FOUND = "no"
"""Feature cell entry of a run that looked for the feature and did not find it."""

UNCLEAR = "?"
"""Feature cell entry of a run that could not decide whether the tool offers the feature."""

VERDICT_SYMBOLS = {"✓": "✓", "✗": "✗", "not claimed": "n/c"}
"""Verdicts as listed in a verdict cell, where runs are separated by spaces."""

IDENTIFIER = re.compile(
    r"(?<![\w.$:/\"'])[A-Za-z][A-Za-z0-9_]*(?:(?:\.|::|\$)[A-Za-z_][A-Za-z0-9_]*)*"
)
"""A name in a feature's implementation, such as ``impute.counts`` or ``DataSet.preprocess``."""

SHORT_LENGTH = 30
"""Length of a feature cell's text when the implementation names no identifier."""

FRONT_MATTER = """\
---
title: "QPDA tools compared part by part"
hide:
  - navigation
---
<!-- Assembled by `qpda assemble` from partlist.yaml, tools/ and reviews/; do not edit. -->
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

    def short_model(self) -> str:
        """Return the model id without its provider, e.g. ``Qwen4-35B-A3B-FP8``."""
        return self.model().rsplit("/", 1)[-1]

    def model_label(self) -> str:
        """Return the model id, with the effort level when ``run.json`` records one."""
        return self.info.model_label() if self.info else self.review.model

    def name(self) -> str:
        """Return ``<harness>/<model>`` without the harness version, e.g. ``codex/gpt-6.2-sol``."""
        harness = self.info.harness if self.info else self.review.harness.split(" ", 1)[0]
        return f"{harness}/{self.model()}"

    def link(self) -> str:
        """Return a Markdown link from :meth:`name` to the report."""
        return f"[{self.name()}]({self.path.as_posix()})"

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
    """Write ``comparison.md`` from the part list, tool entries, profiles and reviews.

    The document starts with the tables: per part a criteria table and a feature table, each
    with one column per tool entry (also for tools not reviewed yet) whose cells list what
    every run found, in one fixed order. Then follow each verdict's reason, a numbered list of
    the reports with their adversary reviews, the defects the reviews noticed, and the tool
    profiles.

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
    order = sorted({run.label for run in runs})
    tools = [entry.tool for entry in entries]
    lines = [
        FRONT_MATTER,
        *_tables_section(partlist, tools, ordered, order),
        *_reasons_section(partlist, tools, ordered, order),
        *_details_section(partlist, ordered),
        *_defects_section(partlist, ordered),
        *_profile_section(entries, profiles),
    ]
    path = root / COMPARISON_FILE
    path.write_text("\n".join(lines).rstrip("\n") + "\n", encoding="utf-8")
    return path


def short_name(implementation: str) -> str:
    """Return the first function- or option-like name in a feature's implementation.

    A name is function-like when a parenthesis follows (``impute_from_model()`` when the
    parentheses are empty, else ``impute.counts``), and option-like when it contains ".",
    "_", "::" or "$" (``DataSet.preprocess``) or an argument "=" follows. Names inside a
    version or file name such as ``pkg_1.2.3.tar.gz`` are skipped.

    Returns:
        The name, or the first 30 characters of the implementation, with "…" when cut.
    """
    for match in IDENTIFIER.finditer(implementation):
        name, rest = match.group(0), implementation[match.end() :]
        if rest.startswith("()"):
            return f"{name}()"
        if re.match(r"\.\d|\w", rest):
            continue
        if rest.startswith("(") or re.search(r"[._$]|::", name) or re.match(r"\s*=(?!=)", rest):
            return name
    flat = " ".join(implementation.split())
    return flat if len(flat) <= SHORT_LENGTH else flat[:SHORT_LENGTH].rstrip() + "…"


def _check_place(path: Path, root: Path, tool: str, part: str) -> None:
    folder_tool, folder_part = path.relative_to(root).parts[1:3]
    if (tool, part) != (folder_tool, folder_part):
        raise QpdaError(
            f"{path}: reports on {tool}/{part} but is filed under {folder_tool}/{folder_part}"
        )


def _cell(value: str) -> str:
    return value.replace("|", "\\|").replace("\n", " ")


def _inline(value: str) -> str:
    return " ".join(value.split())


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
        "## Tool profiles",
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


def slug(title: str) -> str:
    """Return the anchor the site gives a heading, e.g. "Missing values" -> "missing-values"."""
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")


def _tables_section(
    partlist: Partlist, tools: list[str], ordered: list[ReviewRun], order: list[str]
) -> list[str]:
    names = [next(run.short_model() for run in ordered if run.label == label) for label in order]
    answers = (
        "Each cell gives one answer per model, in this order: "
        + ", ".join(f"{number}. {name}" for number, name in enumerate(names, start=1))
        + "."
        if names
        else "No reviews yet."
    )
    lines = [
        "Open-source tools for the downstream analysis of quantitative proteomics data, reviewed "
        "one part at a time by AI agents that read the code at a pinned commit. A second model "
        "then tries to refute each review. [How the reviews are run](docs/running.md).",
        "",
        answers,
        "",
        '??? note "How to read the tables"',
        "",
        "    | Mark | Meaning |",
        "    | --- | --- |",
        "    | ✓ | criterion met; the mark links to the report |",
        "    | ✗ | criterion not met |",
        f"    | {VERDICT_SYMBOLS['not claimed']} | not claimed: the tool does not offer this |",
        "    | a function name | feature found; the name links to the code |",
        f"    | {NOT_FOUND} | feature not found |",
        f"    | {UNCLEAR} | the reviewer could not decide |",
        f"    | {MARK} | an adversary review disputes the answer |",
        f"    | {MISSING} | no review yet |",
        "    | (candidate) | criterion from a family still under discussion |",
        "",
    ]
    for part in partlist.parts:
        runs = [run for run in ordered if run.review.part == part.id]
        by_tool = {tool: [_run_of(runs, tool, label) for label in order] for tool in tools}
        lines += [f"## {part.title}", "", *_part_criteria(part, tools, by_tool)]
        lines += _part_features(part, tools, by_tool, runs)
    return lines


def _part_criteria(
    part: Part, tools: list[str], by_tool: dict[str, list[ReviewRun | None]]
) -> list[str]:
    rows = [
        [
            f"[{criterion.id}](docs/criteria.md#{slug(part.title)})"
            + (" (candidate)" if criterion.status == "candidate" else ""),
            *(_verdict_cell(by_tool[tool], criterion.id) for tool in tools),
        ]
        for criterion in part.criteria
    ]
    return _table(["Criterion", *tools], rows)


def _part_features(
    part: Part,
    tools: list[str],
    by_tool: dict[str, list[ReviewRun | None]],
    runs: list[ReviewRun],
) -> list[str]:
    labels = list(part.feature_labels())
    new = sorted({feature.label for run in runs for feature in run.review.new_features})
    if not labels and not new:
        return ["No feature rows.", ""]

    def rows(row_labels: list[str]) -> list[list[str]]:
        return [
            [label, *(_feature_cell(by_tool[tool], label) for tool in tools)]
            for label in row_labels
        ]

    lines = _table(["Feature", *tools], rows(labels)) if labels else []
    if new:
        proposed = _table(["Proposed feature (new)", *tools], rows(new))
        lines += [
            f'??? note "Feature rows proposed by the reviews: {len(new)}"',
            "",
            *(f"    {line}" if line else "" for line in proposed),
        ]
    return lines


def _cell_entries(entries: list[str], separator: str) -> str:
    """Join the answers of all runs; one "no review yet" mark when no run has an answer."""
    if all(entry == MISSING for entry in entries):
        return MISSING
    return separator.join(entries)


def _feature_cell(runs: list[ReviewRun | None], label: str) -> str:
    return _cell_entries([_feature(run, label) if run else MISSING for run in runs], "; ")


def _feature(run: ReviewRun, label: str) -> str:
    feature = run.review.feature(label)
    if feature is None:
        return MISSING
    if not feature.found():
        return f"[{UNCLEAR if feature.unclear() else NOT_FOUND}]({run.path.as_posix()})"
    mark = MARK if label in run.false_claims() else ""
    return f"[{_link_text(short_name(feature.implementation))}]({feature.evidence}){mark}"


def _link_text(value: str) -> str:
    """Escape what would end a link text: "[" and "]"."""
    return re.sub(r"([\[\]])", r"\\\1", value)


def _reasons_section(
    partlist: Partlist, tools: list[str], ordered: list[ReviewRun], order: list[str]
) -> list[str]:
    lines = [
        "## Reasons",
        "",
        "The reviewer's one-line reason for each verdict.",
        "",
    ]
    for part in partlist.parts:
        runs = [run for run in ordered if run.review.part == part.id]
        reasons = [
            _reason_line(criterion.id, tool, run, verdict)
            for criterion in part.criteria
            for tool in tools
            for label in order
            if (run := _run_of(runs, tool, label)) is not None
            and (verdict := run.review.verdict(criterion.id)) is not None
        ]
        if reasons:
            lines += [f"### {part.title}", "", *reasons, ""]
    return lines


def _run_of(runs: list[ReviewRun], tool: str, label: str) -> ReviewRun | None:
    for run in runs:
        if (run.review.tool, run.label) == (tool, label):
            return run
    return None


def _verdict_cell(runs: list[ReviewRun | None], criterion: str) -> str:
    return _cell_entries([_verdict(run, criterion) if run else MISSING for run in runs], " ")


def _verdict(run: ReviewRun, criterion: str) -> str:
    verdict = run.review.verdict(criterion)
    if verdict is None:
        return MISSING
    mark = MARK if criterion in run.disputed() else ""
    return f"[{VERDICT_SYMBOLS[verdict.verdict]}]({run.path.as_posix()}){mark}"


def _reason_line(criterion: str, tool: str, run: ReviewRun, verdict: Verdict) -> str:
    mark = MARK if criterion in run.disputed() else ""
    link = f"[{run.short_model()}]({run.path.as_posix()})"
    return f"- {criterion}, {tool}, {link}: {verdict.verdict}{mark} {_inline(verdict.reason)}"


def _details_section(partlist: Partlist, ordered: list[ReviewRun]) -> list[str]:
    lines = ["## Reports", ""]
    if not ordered:
        return [*lines, "No reviews yet.", ""]
    rows = [
        [
            run.review.tool,
            partlist.part(run.review.part).title,
            f"[{run.short_model()}]({run.path.as_posix()})",
            run.harness() + (f", effort {run.info.effort}" if run.info and run.info.effort else ""),
            "; ".join(_adversary_summary(adversary) for adversary in run.adversaries) or "none yet",
        ]
        for run in ordered
    ]
    lines += [
        "Every review, with the adversary reviews that checked it.",
        "",
        *_table(["Tool", "Part", "Review by", "Harness", "Checked by"], rows),
    ]
    return lines


def _adversary_summary(run: AdversaryRun) -> str:
    review = run.review
    findings = [f"{len(review.disputed())} of {len(review.verdict_checks)} verdicts disputed"]
    false = len(review.false_claims())
    if false:
        findings.append(f"{false} false feature claim{'s' if false > 1 else ''}")
    if review.prompt_check == "failed":
        findings.append("prompt check failed")
    name = review.model.rsplit("/", 1)[-1]
    return f"[{name}]({run.path.as_posix()}): {', '.join(findings)}"


def _defects_section(partlist: Partlist, ordered: list[ReviewRun]) -> list[str]:
    lines = [
        "## Defects noticed",
        "",
        "Places where a tool's code contradicts its own documentation. Reviews judge the "
        "documented design, so a defect never changes a verdict; it is listed here for the "
        "tool's authors.",
        "",
    ]
    tools = sorted({run.review.tool for run in ordered if run.review.defects})
    if not tools:
        return [*lines, "None noticed.", ""]
    for tool in tools:
        runs = [run for run in ordered if run.review.tool == tool]
        lines += [f"### {tool}", ""]
        lines += [_defect_item(partlist, run, d) for run in runs for d in run.review.defects]
        lines.append("")
    return lines


def _defect_item(partlist: Partlist, run: ReviewRun, defect: Defect) -> str:
    title = partlist.part(run.review.part).title
    evidence = defect.evidence.strip()
    if re.fullmatch(r"https?://\S+", evidence):
        evidence = f"[evidence]({evidence})"
    else:
        evidence = f"evidence: {_inline(evidence)}"
    return f"- {title}, {run.link()}: {_inline(defect.summary)} ({evidence})"
