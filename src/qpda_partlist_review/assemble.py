"""Assembly of all reviews into ``comparison.qmd``, and its rendering with Quarto."""

from __future__ import annotations

import re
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
    Defect,
    Review,
    Verdict,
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
    """Write ``comparison.qmd`` from the part list, tool entries, profiles and reviews.

    The document has a tool profile table; per part a feature table and a verdict table, each
    with one column per tool whose cells list what every run found, in one fixed order; each
    verdict's reason; a numbered list of the reports with their adversary reviews; and the
    defects the reviews noticed.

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
    lines = [
        FRONT_MATTER,
        "Assembled by `qpda assemble` from `partlist.yaml`, `tools/` and `reviews/`; "
        "do not edit by hand.",
        "",
        *_profile_section(entries, profiles),
        *_feature_section(partlist, ordered, order),
        *_verdict_section(partlist, ordered, order),
        *_details_section(partlist, ordered),
        *_defects_section(partlist, ordered),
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


def _feature_section(partlist: Partlist, ordered: list[ReviewRun], order: list[str]) -> list[str]:
    lines = [
        "# Features",
        "",
        "What the reviews found, not judged. One column per tool. A cell lists one entry per run, "
        "in the order given below the table: the implementation, linked to its code, when the run "
        f"found the feature; {NOT_FOUND} when it looked and did not find it; {UNCLEAR} when it "
        f"could not decide; {MISSING} no such "
        f"run, or no entry for the row. {MARK} an adversary review found the claim false. Rows "
        "marked (new) were proposed by a review and are not yet in partlist.yaml.",
        "",
    ]
    for part in partlist.parts:
        runs = [run for run in ordered if run.review.part == part.id]
        lines += [f"## {part.title}", "", *_part_features(part, runs, order)]
    return lines


def _part_features(part: Part, runs: list[ReviewRun], order: list[str]) -> list[str]:
    labels = list(part.feature_labels())
    new = sorted({feature.label for run in runs for feature in run.review.new_features})
    if not labels and not new:
        return ["No feature rows.", ""]
    if not runs:
        return ["No reviews yet.", ""]
    tools = sorted({run.review.tool for run in runs})
    by_tool = {tool: [_run_of(runs, tool, label) for label in order] for tool in tools}
    rows = [
        [
            label if label in labels else f"{label} (new)",
            *(_feature_cell(by_tool[tool], label) for tool in tools),
        ]
        for label in labels + new
    ]
    return [*_table(["Feature", *tools], rows), f"Order: {', '.join(order)}.", ""]


def _feature_cell(runs: list[ReviewRun | None], label: str) -> str:
    return "; ".join(_feature(run, label) if run else MISSING for run in runs)


def _feature(run: ReviewRun, label: str) -> str:
    feature = run.review.feature(label)
    if feature is None:
        return MISSING
    if not feature.found():
        return UNCLEAR if feature.unclear() else NOT_FOUND
    mark = MARK if label in run.false_claims() else ""
    return f"[{_link_text(short_name(feature.implementation))}]({feature.evidence}){mark}"


def _link_text(value: str) -> str:
    """Escape what would end a link text or start TeX math: "[", "]" and "$"."""
    return re.sub(r"([\[\]$])", r"\\\1", value)


def _verdict_section(partlist: Partlist, ordered: list[ReviewRun], order: list[str]) -> list[str]:
    lines = [
        "# Verdicts",
        "",
        "One column per tool. A cell lists one verdict per run, in the order given below the "
        f"table: ✓ met; ✗ not met; {VERDICT_SYMBOLS['not claimed']} not claimed, not offered in "
        f"this part; {MARK} disputed by an adversary review; {MISSING} no such run, or no "
        "verdict. Criteria marked (candidate) belong to a family not yet agreed. The reasons "
        "below each table link to the reports.",
        "",
    ]
    for part in partlist.parts:
        runs = [run for run in ordered if run.review.part == part.id]
        lines += [f"## {part.title}", "", *_part_verdicts(part, runs, order)]
    return lines


def _part_verdicts(part: Part, runs: list[ReviewRun], order: list[str]) -> list[str]:
    if not runs:
        return ["No reviews yet.", ""]
    tools = sorted({run.review.tool for run in runs})
    by_tool = {tool: [_run_of(runs, tool, label) for label in order] for tool in tools}
    rows = [
        [
            criterion.id + (" (candidate)" if criterion.status == "candidate" else ""),
            *(_verdict_cell(by_tool[tool], criterion.id) for tool in tools),
        ]
        for criterion in part.criteria
    ]
    reasons = [
        _reason_line(criterion.id, tool, run, verdict)
        for criterion in part.criteria
        for tool in tools
        for run in by_tool[tool]
        if run is not None and (verdict := run.review.verdict(criterion.id)) is not None
    ]
    lines = [*_table(["Criterion", *tools], rows), f"Order: {', '.join(order)}.", ""]
    return [*lines, "Reasons:", "", *reasons, ""] if reasons else lines


def _run_of(runs: list[ReviewRun], tool: str, label: str) -> ReviewRun | None:
    for run in runs:
        if (run.review.tool, run.label) == (tool, label):
            return run
    return None


def _verdict_cell(runs: list[ReviewRun | None], criterion: str) -> str:
    return " ".join(_verdict(run, criterion) if run else MISSING for run in runs)


def _verdict(run: ReviewRun, criterion: str) -> str:
    verdict = run.review.verdict(criterion)
    if verdict is None:
        return MISSING
    return VERDICT_SYMBOLS[verdict.verdict] + (MARK if criterion in run.disputed() else "")


def _reason_line(criterion: str, tool: str, run: ReviewRun, verdict: Verdict) -> str:
    mark = MARK if criterion in run.disputed() else ""
    return (
        f"- {criterion}, {tool}: {verdict.verdict}{mark} {run.link()} — {_inline(verdict.reason)}"
    )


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


def _defects_section(partlist: Partlist, ordered: list[ReviewRun]) -> list[str]:
    lines = [
        "# Defects noticed",
        "",
        "Code or output that contradicts a tool's documented design, noticed by the reviews and "
        "reported to the tool's authors; a defect never changes a verdict.",
        "",
    ]
    tools = sorted({run.review.tool for run in ordered if run.review.defects})
    if not tools:
        return [*lines, "None noticed.", ""]
    for tool in tools:
        runs = [run for run in ordered if run.review.tool == tool]
        lines += [f"## {tool}", ""]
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
