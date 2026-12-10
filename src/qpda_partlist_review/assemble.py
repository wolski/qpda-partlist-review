"""Assembly of the reviews into the comparison: which tools, parts and reviews it shows.

``qpda export`` writes the result as data; the viewer draws it.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.partlist import Partlist, load_partlist
from qpda_partlist_review.profile import ToolProfile, load_profile
from qpda_partlist_review.reports import (
    ADVERSARY_FILE,
    REPORT_FILE,
    AdversaryReview,
    Review,
    load_adversary,
    load_review,
)
from qpda_partlist_review.runinfo import RunInfo, load_run_info
from qpda_partlist_review.tools import ARCHIVED_TOOLS_DIR, ToolEntry, load_tool, tool_ids

IDENTIFIER = re.compile(
    r"(?<![\w.$:/\"'])[A-Za-z][A-Za-z0-9_]*(?:(?:\.|::|\$)[A-Za-z_][A-Za-z0-9_]*)*"
)
"""A name in a feature's implementation, such as ``impute.counts`` or ``DataSet.preprocess``."""

SHORT_LENGTH = 30
"""Length of a feature's short name when the implementation names no identifier."""

PROJECT_TITLE = "Quantitative Proteomics Downstream Analysis Comparison (QPDAC)"

SCORE_LEVELS = 5
"""Number of colour steps for a score; step ``n`` covers ``n/5`` up to ``(n+1)/5``."""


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

    def name(self) -> str:
        """Return ``<harness>/<model>`` without the harness version, e.g. ``codex/gpt-6.2-sol``."""
        harness = self.info.harness if self.info else self.review.harness.split(" ", 1)[0]
        return f"{harness}/{self.model()}"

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


@dataclass(frozen=True)
class Comparison:
    """The active tools, their profiles, and the reviews the comparison shows."""

    partlist: Partlist
    entries: tuple[ToolEntry, ...]
    profiles: dict[str, ToolProfile | None]
    runs: tuple[ReviewRun, ...]
    """Reviews of active tools on the parts their entries include, ordered by part."""


def load_comparison(root: Path) -> Comparison:
    """Read the part list, the active tool entries and their profiles, and every review.

    Raises:
        QpdaError: If any input is invalid, or reviews exist for a tool with neither an active
            nor an archived entry.
    """
    partlist = load_partlist(root)
    entries = tuple(load_tool(root, tool_id) for tool_id in tool_ids(root))
    by_tool = {entry.tool: entry for entry in entries}
    profiles = {entry.tool: load_profile(root, entry.tool) for entry in entries}
    runs = collect_runs(root, partlist)
    inactive = {run.review.tool for run in runs} - set(profiles)
    unknown = sorted(
        tool for tool in inactive if not (root / ARCHIVED_TOOLS_DIR / f"{tool}.yaml").is_file()
    )
    if unknown:
        raise QpdaError(f"reviews of {', '.join(unknown)} have no tool entry in tools/")
    ordered = tuple(
        run
        for part in partlist.parts
        for run in runs
        if run.review.part == part.id
        and run.review.tool in by_tool
        and by_tool[run.review.tool].includes_in_comparison(part.id)
    )
    return Comparison(partlist, entries, profiles, ordered)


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


def adversary_findings(run: AdversaryRun, target: Review) -> list[str]:
    """Summarize an adversary review of ``target``: disputes, false claims, unchecked items.

    Returns:
        Findings such as "1 of 4 verdicts disputed" and "2 unchecked features".
    """
    review = run.review
    verdicts = {verdict.criterion for verdict in target.verdicts}
    checked = verdicts.intersection(check.criterion for check in review.verdict_checks)
    findings = [f"{len(review.disputed() & checked)} of {len(checked)} verdicts disputed"]
    features = target.feature_labels_to_check()
    false = len(review.false_claims() & features)
    if false:
        findings.append(f"{false} false feature claim{'s' if false > 1 else ''}")
    if review.prompt_check == "failed":
        findings.append("prompt check failed")
    unchecked_verdicts = len(verdicts - checked)
    if unchecked_verdicts:
        findings.append(
            f"{unchecked_verdicts} unchecked verdict{'s' if unchecked_verdicts != 1 else ''}"
        )
    unchecked_features = len(
        features.difference(
            check.label for check in review.feature_checks if check.outcome != "not checked"
        )
    )
    if unchecked_features:
        findings.append(
            f"{unchecked_features} unchecked feature{'s' if unchecked_features != 1 else ''}"
        )
    return findings
