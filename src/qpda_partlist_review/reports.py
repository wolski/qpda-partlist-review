"""Review and adversary reports: the ``qpda:`` block of a ``.qmd`` front matter.

The formats are fixed by ``skills/qpda-review/references/report-template.md`` and
``skills/qpda-adversary-review/references/adversary-template.md``.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.fields import (
    field,
    integer,
    mapping,
    mappings,
    one_of,
    parse_yaml,
    text,
    texts,
    unique,
)
from qpda_partlist_review.partlist import Part, Partlist

REPORT_FILE = "report.qmd"
"""File name of a review report."""

ADVERSARY_FILE = "adversary.qmd"
"""File name of an adversary review."""

VERDICTS = ("✓", "✗", "not claimed")
"""Allowed verdict values of a review."""

VERDICT_OUTCOMES = ("confirmed", "disputed")
"""Allowed outcomes of an adversary verdict check."""

FEATURE_OUTCOMES = ("confirmed", "false claim", "not checked")
"""Allowed outcomes of an adversary feature check."""

PROMPT_CHECKS = ("passed", "failed")
"""Allowed values of an adversary review's prompt check."""


@dataclass(frozen=True)
class ReviewedComponent:
    """A component as the reviewer checked it out."""

    name: str
    repository: str
    version: str
    commit: str


@dataclass(frozen=True)
class Verdict:
    """The verdict on one criterion."""

    criterion: str
    verdict: str
    reason: str


@dataclass(frozen=True)
class Defect:
    """A defect the reviewer noticed: code or output contradicting the documented design.

    Defects never change a verdict; they are reported to the tool's authors.
    """

    summary: str
    evidence: str


@dataclass(frozen=True)
class Review:
    """The machine-read part of a review report."""

    tool: str
    part: str
    components: tuple[ReviewedComponent, ...]
    harness: str
    model: str
    verdicts: tuple[Verdict, ...]
    not_run: tuple[str, ...]
    defects: tuple[Defect, ...] = ()

    def verdict(self, criterion_id: str) -> Verdict | None:
        """Return the verdict on ``criterion_id``, or None if the report has none."""
        for verdict in self.verdicts:
            if verdict.criterion == criterion_id:
                return verdict
        return None


@dataclass(frozen=True)
class ReviewedReport:
    """Which review an adversary review checked."""

    harness: str
    model: str


@dataclass(frozen=True)
class VerdictCheck:
    """An adversary's outcome for one verdict of the checked report."""

    criterion: str
    outcome: str
    reason: str


@dataclass(frozen=True)
class FeatureCheck:
    """An adversary's outcome for one declared feature."""

    label: str
    outcome: str
    reason: str


@dataclass(frozen=True)
class AdversaryReview:
    """The machine-read part of an adversary review."""

    tool: str
    part: str
    harness: str
    model: str
    reviewed_report: ReviewedReport
    prompt_check: str
    verdict_checks: tuple[VerdictCheck, ...]
    feature_checks: tuple[FeatureCheck, ...]
    not_run: tuple[str, ...]

    def disputed(self) -> frozenset[str]:
        """Return the ids of the criteria whose verdicts this review disputes."""
        return frozenset(
            check.criterion for check in self.verdict_checks if check.outcome == "disputed"
        )

    def false_claims(self) -> frozenset[str]:
        """Return the labels of the declared features this review found to be false claims."""
        return frozenset(
            check.label for check in self.feature_checks if check.outcome == "false claim"
        )


def front_matter(path: Path) -> dict[str, object]:
    """Return the YAML front matter of a ``.qmd`` file.

    Raises:
        QpdaError: If the file is missing, has no ``---`` delimited front matter, or the front
            matter is not a YAML mapping.
    """
    if not path.is_file():
        raise QpdaError(f"{path}: file not found")
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].rstrip() != "---":
        raise QpdaError(f"{path}: no front matter; the file must start with a line '---'")
    for end in range(1, len(lines)):
        if lines[end].rstrip() in ("---", "..."):
            return mapping(parse_yaml("\n".join(lines[1:end]), str(path)), f"{path}: front matter")
    raise QpdaError(f"{path}: front matter is not closed by a line '---'")


def qpda_header(path: Path, kind: str) -> dict[str, object]:
    """Return the ``qpda:`` block of a report's front matter.

    Args:
        path: The ``.qmd`` file.
        kind: Required value of ``qpda.kind``: "review" or "adversary".

    Raises:
        QpdaError: If the block is missing, has another schema, or is of another kind.
    """
    where = f"{path}: qpda"
    header = mapping(field(front_matter(path), "qpda", str(path)), where)
    if integer(header, "schema", where) != 1:
        raise QpdaError(f"{where}.schema: unsupported schema {header['schema']!r}; expected 1")
    found = text(header, "kind", where)
    if found != kind:
        raise QpdaError(f'{where}.kind: expected "{kind}", found "{found}"')
    return header


def load_review(path: Path, partlist: Partlist) -> Review:
    """Read and validate the ``qpda:`` block of a review report.

    Args:
        path: The ``report.qmd`` file.
        partlist: Part list to validate the part and criterion ids against.

    Returns:
        The review.

    The optional ``defects`` list is empty when absent.

    Raises:
        QpdaError: If a key is missing, a verdict value is not allowed, or a criterion does not
            belong to the part.
    """
    where = f"{path}: qpda"
    header = qpda_header(path, "review")
    part = partlist.part(text(header, "part", where))
    verdicts = tuple(
        Verdict(
            criterion=_criterion(item, label, part),
            verdict=one_of(text(item, "verdict", label), VERDICTS, f"{label}.verdict"),
            reason=text(item, "reason", label),
        )
        for item, label in mappings(header, "verdicts", where)
    )
    unique([verdict.criterion for verdict in verdicts], "verdict for criterion", where)
    return Review(
        tool=text(header, "tool", where),
        part=part.id,
        components=tuple(
            ReviewedComponent(
                name=text(item, "name", label),
                repository=text(item, "repository", label),
                version=text(item, "version", label),
                commit=text(item, "commit", label),
            )
            for item, label in mappings(header, "components", where)
        ),
        harness=text(header, "harness", where),
        model=text(header, "model", where),
        verdicts=verdicts,
        not_run=texts(header, "not_run", where, optional=True),
        defects=tuple(
            Defect(summary=text(item, "summary", label), evidence=text(item, "evidence", label))
            for item, label in mappings(header, "defects", where, optional=True)
        ),
    )


def load_adversary(path: Path, partlist: Partlist) -> AdversaryReview:
    """Read and validate the ``qpda:`` block of an adversary review.

    Args:
        path: The ``adversary.qmd`` file.
        partlist: Part list to validate the part and criterion ids against.

    Returns:
        The adversary review.

    Raises:
        QpdaError: If a key is missing, an outcome value is not allowed, or a criterion does not
            belong to the part.
    """
    where = f"{path}: qpda"
    header = qpda_header(path, "adversary")
    part = partlist.part(text(header, "part", where))
    reviewed = mapping(field(header, "reviewed_report", where), f"{where}.reviewed_report")
    verdict_checks = tuple(
        VerdictCheck(
            criterion=_criterion(item, label, part),
            outcome=one_of(text(item, "outcome", label), VERDICT_OUTCOMES, f"{label}.outcome"),
            reason=text(item, "reason", label),
        )
        for item, label in mappings(header, "verdict_checks", where)
    )
    unique([check.criterion for check in verdict_checks], "check for criterion", where)
    return AdversaryReview(
        tool=text(header, "tool", where),
        part=part.id,
        harness=text(header, "harness", where),
        model=text(header, "model", where),
        reviewed_report=ReviewedReport(
            harness=text(reviewed, "harness", f"{where}.reviewed_report"),
            model=text(reviewed, "model", f"{where}.reviewed_report"),
        ),
        prompt_check=one_of(
            text(header, "prompt_check", where), PROMPT_CHECKS, f"{where}.prompt_check"
        ),
        verdict_checks=verdict_checks,
        feature_checks=tuple(
            FeatureCheck(
                label=text(item, "label", label),
                outcome=one_of(text(item, "outcome", label), FEATURE_OUTCOMES, f"{label}.outcome"),
                reason=text(item, "reason", label),
            )
            for item, label in mappings(header, "feature_checks", where, optional=True)
        ),
        not_run=texts(header, "not_run", where, optional=True),
    )


def _criterion(data: dict[str, object], where: str, part: Part) -> str:
    criterion = text(data, "criterion", where)
    if criterion not in part.criterion_ids():
        known = ", ".join(part.criterion_ids())
        raise QpdaError(
            f"{where}.criterion: {criterion!r} is not a criterion of part {part.id!r} ({known})"
        )
    return criterion
