"""Parts, criteria and feature rows read from the manifest and its part files."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.fields import (
    integer,
    mapping,
    mappings,
    one_of,
    optional_text,
    read_yaml,
    text,
    texts,
    unique,
)
from qpda_partlist_review.vocabulary import (
    TermReference,
    Vocabulary,
    load_vocabularies,
    term_references,
)

PARTLIST_FILE = "config/partlist.yaml"
"""Part-list manifest, relative to the repository root."""

STATUSES = ("agreed", "candidate")
"""Allowed criterion statuses."""

FEATURE_CLASSES = ("standard", "disputed", "unsafe")
"""Classes of a feature row's method: established; valid only under assumptions that often
fail; known to break the test's error control unless the tool accounts for it."""


@dataclass(frozen=True)
class Criterion:
    """One criterion of a part, judged ✓, ✗ or "not claimed" by a review."""

    id: str
    family: str
    status: str
    statement: str
    standards: tuple[str, ...]
    title: str | None = None

    def markdown_label(self) -> str:
        """Return the readable name and the stable ID used in review reports."""
        return f"**{self.title}** (`{self.id}`)" if self.title else f"`{self.id}`"


@dataclass(frozen=True)
class Feature:
    """One feature row of a part; ``prepaired_row`` names the matching PrePAIReD table row."""

    label: str
    prepaired_row: str | None
    id: str | None = None
    description: str | None = None
    psi_terms: tuple[TermReference, ...] = ()
    feature_class: str = "standard"
    """One of ``FEATURE_CLASSES``; ``class`` in the part file."""
    caution: str | None = None
    """Why the method is disputed or unsafe; required exactly for those classes."""
    references: tuple[str, ...] = ()
    """DOIs behind the caution."""


@dataclass(frozen=True)
class Part:
    """One part of a QPDA tool, reviewed on its own."""

    id: str
    title: str
    covers: str
    criteria: tuple[Criterion, ...]
    features: tuple[Feature, ...]
    prepaired_rows: tuple[str, ...]
    short_title: str | None = None
    retired_criteria: tuple[str, ...] = ()
    """Former criteria of the part: existing reports may hold verdicts for them, which are
    read and dropped."""

    def label(self) -> str:
        """Return the short title for narrow places such as table headers, else the title."""
        return self.short_title or self.title

    def criterion_ids(self) -> tuple[str, ...]:
        """Return the criterion ids in part-list order."""
        return tuple(criterion.id for criterion in self.criteria)

    def feature_labels(self) -> tuple[str, ...]:
        """Return the feature row labels in part-list order."""
        return tuple(feature.label for feature in self.features)


@dataclass(frozen=True)
class StandardsSource:
    """Where the vendored rOpenSci standards text comes from."""

    repository: str
    commit: str
    licence: str
    files: tuple[str, ...]
    labels: dict[str, str] = field(default_factory=dict[str, str])


@dataclass(frozen=True)
class Partlist:
    """The whole part list."""

    standards_source: StandardsSource
    parts: tuple[Part, ...]
    vocabularies: tuple[Vocabulary, ...] = ()

    def part_ids(self) -> tuple[str, ...]:
        """Return the part ids in part-list order."""
        return tuple(part.id for part in self.parts)

    def part(self, part_id: str) -> Part:
        """Return the part with id ``part_id``.

        Raises:
            QpdaError: If there is no such part.
        """
        for part in self.parts:
            if part.id == part_id:
                return part
        known = ", ".join(self.part_ids())
        raise QpdaError(f"unknown part {part_id!r}; {PARTLIST_FILE} has: {known}")


def find_root(start: Path) -> Path:
    """Return the nearest directory at or above ``start`` that contains the manifest.

    Raises:
        QpdaError: If no such directory exists.
    """
    start = start.resolve()
    for directory in (start, *start.parents):
        if (directory / PARTLIST_FILE).is_file():
            return directory
    raise QpdaError(f"no {PARTLIST_FILE} in {start} or any parent; pass --root")


def load_partlist(root: Path) -> Partlist:
    """Read and validate the manifest and its ordered part files under ``root``.

    Args:
        root: Repository root.

    Returns:
        The part list.

    Raises:
        QpdaError: If the file is missing or invalid.
    """
    where = PARTLIST_FILE
    manifest = root / PARTLIST_FILE
    data = mapping(read_yaml(manifest), where)
    if integer(data, "schema", where) != 1:
        raise QpdaError(f"{where}: unsupported schema {data['schema']!r}; expected 1")
    source = mapping(data.get("standards_source"), f"{where}.standards_source")
    labels_where = f"{where}.standards_source.labels"
    labels = mapping(source.get("labels", {}), labels_where)
    standards_source = StandardsSource(
        repository=text(source, "repository", f"{where}.standards_source"),
        commit=text(source, "commit", f"{where}.standards_source"),
        licence=text(source, "licence", f"{where}.standards_source"),
        files=texts(source, "files", f"{where}.standards_source"),
        labels={code: text(labels, code, labels_where) for code in labels},
    )
    paths = [manifest.parent / name for name in texts(data, "parts", where)]
    vocabularies = load_vocabularies(data, manifest)
    parts = tuple(
        _part(mapping(read_yaml(path), str(path)), str(path), vocabularies) for path in paths
    )
    unique([part.id for part in parts], "part id", where)
    unique([c.id for part in parts for c in part.criteria], "criterion id", where)
    return Partlist(
        standards_source=standards_source, parts=parts, vocabularies=tuple(vocabularies.values())
    )


def _part(data: dict[str, object], where: str, vocabularies: dict[str, Vocabulary]) -> Part:
    criteria = tuple(_criterion(item, label) for item, label in mappings(data, "criteria", where))
    features = tuple(
        _feature(item, label, vocabularies)
        for item, label in mappings(data, "features", where, optional=True)
    )
    unique([feature.label for feature in features], "feature label", where)
    unique([feature.id for feature in features if feature.id is not None], "feature id", where)
    retired = texts(data, "retired_criteria", where, optional=True)
    unique(list(retired), "retired criterion", where)
    active = {criterion.id for criterion in criteria}.intersection(retired)
    if active:
        raise QpdaError(f"{where}.retired_criteria: {', '.join(sorted(active))} still a criterion")
    return Part(
        id=text(data, "id", where),
        title=text(data, "title", where),
        covers=text(data, "covers", where),
        criteria=criteria,
        features=features,
        prepaired_rows=texts(data, "prepaired_rows", where, optional=True),
        short_title=optional_text(data, "short_title", where),
        retired_criteria=retired,
    )


def _feature(data: dict[str, object], where: str, vocabularies: dict[str, Vocabulary]) -> Feature:
    feature_class = one_of(
        optional_text(data, "class", where) or "standard", FEATURE_CLASSES, f"{where}.class"
    )
    caution = optional_text(data, "caution", where)
    if (caution is None) != (feature_class == "standard"):
        raise QpdaError(f"{where}: a caution is required exactly for disputed and unsafe rows")
    return Feature(
        label=text(data, "label", where),
        prepaired_row=optional_text(data, "prepaired_row", where),
        id=optional_text(data, "id", where),
        description=optional_text(data, "description", where),
        psi_terms=term_references(data, where, vocabularies),
        feature_class=feature_class,
        caution=caution,
        references=texts(data, "references", where, optional=True),
    )


def _criterion(data: dict[str, object], where: str) -> Criterion:
    return Criterion(
        id=text(data, "id", where),
        family=text(data, "family", where),
        status=one_of(text(data, "status", where), STATUSES, f"{where}.status"),
        statement=text(data, "statement", where),
        standards=texts(data, "standards", where, optional=True),
        title=optional_text(data, "title", where),
    )
