"""Review and adversary reports: the ``qpda:`` block of a ``.qmd`` front matter.

The formats are fixed by ``skills/qpda-review/references/report-template.md`` and
``skills/qpda-adversary-review/references/adversary-template.md``.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.fields import (
    field,
    integer,
    mapping,
    mappings,
    one_of,
    optional_text,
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

SHA = re.compile(r"[0-9a-f]{40}")
"""A full git commit SHA."""

FEATURE_STATUSES = ("found", "not found", "unclear")
"""Allowed statuses of a feature row in a review."""

FEATURE_OUTCOMES = ("confirmed", "false claim", "duplicate", "not checked")
"""Allowed outcomes of an adversary feature check; "duplicate" only for a proposed new row."""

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
class FeatureFinding:
    """What the reviewer found for one feature row of the part.

    ``implementation``, ``evidence`` (the implementing code) and ``documentation`` (where the
    tool documents it) are required when found, empty when not found, and optional when
    unclear, where ``note`` says why the reviewer could not decide.
    """

    label: str
    status: str
    implementation: str = ""
    evidence: str = ""
    documentation: str = ""
    note: str = ""

    def found(self) -> bool:
        """Return whether the reviewer found the feature."""
        return self.status == "found"

    def unclear(self) -> bool:
        """Return whether the reviewer could not decide."""
        return self.status == "unclear"


@dataclass(frozen=True)
class NewFeature:
    """A feature the reviewer found that no row of the part covers, with a proposed label."""

    label: str
    implementation: str
    evidence: str
    documentation: str

    def found(self) -> bool:
        """Return True: a new feature is listed only when found."""
        return True

    def unclear(self) -> bool:
        """Return False: a new feature is listed only when found."""
        return False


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
    features: tuple[FeatureFinding, ...] = ()
    new_features: tuple[NewFeature, ...] = ()

    def verdict(self, criterion_id: str) -> Verdict | None:
        """Return the verdict on ``criterion_id``, or None if the report has none."""
        for verdict in self.verdicts:
            if verdict.criterion == criterion_id:
                return verdict
        return None

    def feature(self, label: str) -> FeatureFinding | NewFeature | None:
        """Return the finding for a feature row, or the new feature, with label ``label``."""
        for feature in (*self.features, *self.new_features):
            if feature.label == label:
                return feature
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
    """An adversary's outcome for one feature the checked report found, or proposed as new."""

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
        """Return the labels of the found features this review found to be false claims."""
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

    The optional ``defects``, ``features`` and ``new_features`` lists are empty when absent.

    Raises:
        QpdaError: If a key is missing, a verdict or feature status is not allowed, a criterion
            or feature label does not belong to the part, a found feature has no implementation
            or evidence, or a new feature repeats a row label of the part.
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
    features = tuple(
        _finding(item, label, part)
        for item, label in mappings(header, "features", where, optional=True)
    )
    unique([feature.label for feature in features], "finding for feature", where)
    new_features = tuple(
        _new_feature(item, label, part)
        for item, label in mappings(header, "new_features", where, optional=True)
    )
    unique([feature.label for feature in new_features], "new feature", where)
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
        features=features,
        new_features=new_features,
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


def _finding(data: dict[str, object], where: str, part: Part) -> FeatureFinding:
    label = text(data, "label", where)
    if label not in part.feature_labels():
        raise QpdaError(
            f"{where}.label: {label!r} is not a feature row of part {part.id!r}; "
            "list a feature without a row under new_features"
        )
    status = one_of(text(data, "status", where), FEATURE_STATUSES, f"{where}.status")
    if status == "not found":
        return FeatureFinding(label, status)
    if status == "unclear":
        return FeatureFinding(
            label,
            status,
            optional_text(data, "implementation", where) or "",
            optional_text(data, "evidence", where) or "",
            optional_text(data, "documentation", where) or "",
            text(data, "note", where),
        )
    return FeatureFinding(
        label,
        status,
        text(data, "implementation", where),
        text(data, "evidence", where),
        text(data, "documentation", where),
    )


def _new_feature(data: dict[str, object], where: str, part: Part) -> NewFeature:
    label = text(data, "label", where)
    if label in part.feature_labels():
        raise QpdaError(
            f"{where}.label: {label!r} is already a feature row of part {part.id!r}; "
            "list it under features"
        )
    return NewFeature(
        label,
        text(data, "implementation", where),
        text(data, "evidence", where),
        text(data, "documentation", where),
    )


def check_complete(review: Review, part: Part, pinned: dict[str, str], where: str) -> None:
    """Check what a fresh review must fulfil beyond being well formed.

    Every criterion and every feature row of the part has an entry; each component named in
    ``pinned`` with a full commit SHA was checked out at that commit; and every evidence and
    documentation link of a feature starts with ``<repository>/blob/<commit>/`` of a reviewed
    component. Applied when a run is collected, not when an older report is read, because the
    part list may have gained rows since.

    Args:
        review: The review.
        part: Its part.
        pinned: Version per component name, from the tool entry.
        where: Label used in error messages.

    Raises:
        QpdaError: Naming the first thing that is missing or not pinned.
    """
    missing = [c for c in part.criterion_ids() if review.verdict(c) is None]
    if missing:
        raise QpdaError(f"{where}: no verdict for {', '.join(missing)}")
    rows = [label for label in part.feature_labels() if review.feature(label) is None]
    if rows:
        raise QpdaError(f"{where}: no entry for the feature rows {'; '.join(rows)}")
    for component in review.components:
        version = pinned.get(component.name)
        if version is None:
            raise QpdaError(f"{where}: component {component.name!r} is not in the tool entry")
        if SHA.fullmatch(version) and component.commit != version:
            raise QpdaError(
                f"{where}: {component.name} was checked out at {component.commit}, "
                f"but the tool entry pins {version}"
            )
    prefixes = tuple(
        f"{c.repository.removesuffix('.git')}/blob/{c.commit}/" for c in review.components
    )
    for feature in (*review.features, *review.new_features):
        for link in (feature.evidence, feature.documentation):
            if link and not link.startswith(prefixes):
                raise QpdaError(
                    f"{where}: feature {feature.label!r}: {link} does not start with "
                    "<repository>/blob/<checked-out commit>/ of a reviewed component"
                )
