"""The part list, read from the tables in ``config/``: parts, criteria, the standards they cite and
feature rows. The manifest names the standards source and the PSI vocabularies."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.fields import (
    integer,
    mapping,
    one_of,
    read_tsv,
    read_yaml,
    text,
    texts,
    unique,
)
from qpda_partlist_review.vocabulary import (
    TermReference,
    Vocabulary,
    load_vocabularies,
    term_reference,
)

PARTLIST_FILE = "config/partlist.yaml"
"""Part-list manifest, relative to the repository root."""

PARTLIST_SCHEMA = 2
"""Manifest schema: parts, criteria and standard labels in tables, not in the manifest."""

PARTS_FILE = "config/parts.tsv"
"""Parts, one per line, in display order."""

PART_COLUMNS = ("id", "title", "short_title", "covers")
"""Columns of ``PARTS_FILE``; ``short_title`` is optional, for narrow headings."""

CRITERIA_FILE = "config/criteria.tsv"
"""Criteria of all parts, one per line, in part-list order within each part."""

CRITERION_COLUMNS = ("part", "id", "title", "status", "statement")
"""Columns of ``CRITERIA_FILE``; the id reads ``<PART>-<FAMILY>-<NAME>``."""

CRITERION_STANDARDS_FILE = "config/criterion_standards.tsv"
"""The rOpenSci standards each criterion cites, one link per line, in citation order."""

CRITERION_STANDARD_COLUMNS = ("criterion", "standard")
"""Columns of ``CRITERION_STANDARDS_FILE``: a criterion id and a code of ``STANDARDS_FILE``."""

STANDARDS_FILE = "config/standards.tsv"
"""The standards, one per line: rOpenSci's and QPDA's own, each with its source and short label."""

STANDARD_COLUMNS = ("code", "source", "label")
"""Columns of ``STANDARDS_FILE``."""

STANDARD_SOURCES = ("rOpenSci", "QPDA")
"""Where a standard comes from: the rOpenSci statistical software standards, or QPDA's own."""

FEATURES_FILE = "config/features.tsv"
"""Feature rows of all parts, one per line, in part-list order within each part."""

FEATURE_COLUMNS = (
    "part",
    "id",
    "label",
    "description",
    "class",
    "caution",
    "references",
    "prepaired_row",
)
"""Columns of ``FEATURES_FILE``; ``references`` holds DOIs separated by semicolons."""

FEATURE_TERMS_FILE = "config/feature_terms.tsv"
"""Links from feature rows to PSI terms, one per line."""

FEATURE_TERM_COLUMNS = ("feature", "snapshot", "term_id", "relation")
"""Columns of ``FEATURE_TERMS_FILE``; ``feature`` is a feature id."""

TABLES = (
    (PARTS_FILE, PART_COLUMNS),
    (CRITERIA_FILE, CRITERION_COLUMNS),
    (CRITERION_STANDARDS_FILE, CRITERION_STANDARD_COLUMNS),
    (STANDARDS_FILE, STANDARD_COLUMNS),
    (FEATURES_FILE, FEATURE_COLUMNS),
    (FEATURE_TERMS_FILE, FEATURE_TERM_COLUMNS),
)
"""The part-list tables with their columns, in the order the viewer shows them."""

STATUSES = ("agreed", "candidate")
"""Statuses of an active criterion."""

RETIRED = "retired"
"""Status of a former criterion: reports may still hold verdicts for it, which are dropped."""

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

    id: str
    label: str
    description: str | None
    prepaired_row: str | None
    feature_class: str
    """One of ``FEATURE_CLASSES``; ``class`` in the features table."""
    caution: str | None
    """Why the method is disputed or unsafe; required exactly for those classes."""
    references: tuple[str, ...]
    """DOIs behind the caution."""
    psi_terms: tuple[TermReference, ...]


@dataclass(frozen=True)
class Part:
    """One part of a QPDA tool, reviewed on its own."""

    id: str
    title: str
    covers: str
    criteria: tuple[Criterion, ...]
    features: tuple[Feature, ...]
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
    """Read and validate the manifest and the part-list tables.

    Args:
        root: Repository root.

    Returns:
        The part list.

    Raises:
        QpdaError: If a file is missing or invalid, or a row refers to an unknown part,
            criterion or standard.
    """
    where = PARTLIST_FILE
    manifest = root / PARTLIST_FILE
    data = mapping(read_yaml(manifest), where)
    if integer(data, "schema", where) != PARTLIST_SCHEMA:
        raise QpdaError(
            f"{where}: unsupported schema {data['schema']!r}; expected {PARTLIST_SCHEMA}"
        )
    source = mapping(data.get("standards_source"), f"{where}.standards_source")
    labels = _standard_labels(root)
    standards_source = StandardsSource(
        repository=text(source, "repository", f"{where}.standards_source"),
        commit=text(source, "commit", f"{where}.standards_source"),
        licence=text(source, "licence", f"{where}.standards_source"),
        files=texts(source, "files", f"{where}.standards_source"),
        labels=labels,
    )
    part_rows = read_tsv(root / PARTS_FILE, PART_COLUMNS)
    unique([row["id"] for row, _ in part_rows], "part id", PARTS_FILE)
    part_ids = {row["id"] for row, _ in part_rows}
    criteria, retired = _criteria(root, part_ids, labels)
    vocabularies = load_vocabularies(data, manifest)
    features = _features(root, vocabularies)
    unknown = set(features).difference(part_ids)
    if unknown:
        raise QpdaError(f"{FEATURES_FILE}: unknown part {', '.join(sorted(unknown))}")
    parts = tuple(
        _part(
            row,
            where,
            criteria.get(row["id"], ()),
            features.get(row["id"], ()),
            retired.get(row["id"], ()),
        )
        for row, where in part_rows
    )
    return Partlist(
        standards_source=standards_source,
        parts=parts,
        vocabularies=tuple(vocabularies.values()),
    )


def _part(
    row: dict[str, str],
    where: str,
    criteria: tuple[Criterion, ...],
    features: tuple[Feature, ...],
    retired: tuple[str, ...],
) -> Part:
    if not row["id"] or not row["title"] or not row["covers"]:
        raise QpdaError(f"{where}: a part needs an id, a title and what it covers")
    return Part(
        id=row["id"],
        title=row["title"],
        covers=row["covers"],
        criteria=criteria,
        features=features,
        short_title=row["short_title"] or None,
        retired_criteria=retired,
    )


def _standard_labels(root: Path) -> dict[str, str]:
    """Return the short label of each standard by its code."""
    rows = read_tsv(root / STANDARDS_FILE, STANDARD_COLUMNS)
    unique([row["code"] for row, _ in rows], "standard code", STANDARDS_FILE)
    for row, where in rows:
        if not row["code"] or not row["label"]:
            raise QpdaError(f"{where}: a standard needs a code and a label")
        one_of(row["source"], STANDARD_SOURCES, f"{where}: source")
    return {row["code"]: row["label"] for row, _ in rows}


def _criteria(
    root: Path, parts: set[str], standards: dict[str, str]
) -> tuple[dict[str, tuple[Criterion, ...]], dict[str, tuple[str, ...]]]:
    """Return the active criteria and the retired criterion ids, each by part id."""
    rows = read_tsv(root / CRITERIA_FILE, CRITERION_COLUMNS)
    unique([row["id"] for row, _ in rows], "criterion id", CRITERIA_FILE)
    status: dict[str, str] = {}
    for row, where in rows:
        if row["part"] not in parts:
            raise QpdaError(f"{where}: unknown part {row['part']!r}; see {PARTS_FILE}")
        if not row["statement"]:
            raise QpdaError(f"{where}: a criterion needs a statement")
        status[row["id"]] = one_of(row["status"], (*STATUSES, RETIRED), f"{where}: status")
    cited = _citations(root, status, standards)
    active: dict[str, list[Criterion]] = {}
    retired: dict[str, list[str]] = {}
    for row, where in rows:
        if status[row["id"]] == RETIRED:
            retired.setdefault(row["part"], []).append(row["id"])
            continue
        criterion = Criterion(
            id=row["id"],
            family=_family(row["id"], where),
            status=status[row["id"]],
            statement=row["statement"],
            standards=tuple(cited.get(row["id"], ())),
            title=row["title"] or None,
        )
        active.setdefault(row["part"], []).append(criterion)
    return (
        {part: tuple(items) for part, items in active.items()},
        {part: tuple(items) for part, items in retired.items()},
    )


def _citations(
    root: Path, status: dict[str, str], standards: dict[str, str]
) -> dict[str, tuple[str, ...]]:
    """Return the standard codes each active criterion cites, in citation order."""
    cited: dict[str, list[str]] = {}
    for link, where in read_tsv(root / CRITERION_STANDARDS_FILE, CRITERION_STANDARD_COLUMNS):
        criterion = link["criterion"]
        if criterion not in status:
            raise QpdaError(f"{where}: unknown criterion {criterion!r}; see {CRITERIA_FILE}")
        if status[criterion] == RETIRED:
            raise QpdaError(f"{where}: {criterion} is retired and cites no standard")
        if link["standard"] not in standards:
            raise QpdaError(f"{where}: unknown standard {link['standard']!r}; see {STANDARDS_FILE}")
        cited.setdefault(criterion, []).append(link["standard"])
    for criterion, codes in cited.items():
        unique(codes, "standard", f"{CRITERION_STANDARDS_FILE}: {criterion}")
    return {criterion: tuple(codes) for criterion, codes in cited.items()}


def _family(criterion: str, where: str) -> str:
    """Return the family of a criterion, the middle of its id ``<PART>-<FAMILY>-<NAME>``."""
    segments = criterion.split("-")
    if len(segments) != 3 or not all(segments):
        raise QpdaError(f"{where}: criterion id {criterion!r} is not <PART>-<FAMILY>-<NAME>")
    return segments[1]


def _features(root: Path, vocabularies: dict[str, Vocabulary]) -> dict[str, tuple[Feature, ...]]:
    """Return the feature rows by part id, each with its PSI term links."""
    rows = read_tsv(root / FEATURES_FILE, FEATURE_COLUMNS)
    unique([row["id"] for row, _ in rows], "feature id", FEATURES_FILE)
    links: dict[str, list[TermReference]] = {}
    for link, where in read_tsv(root / FEATURE_TERMS_FILE, FEATURE_TERM_COLUMNS):
        links.setdefault(link["feature"], []).append(term_reference(link, where, vocabularies))
    unknown = set(links).difference(row["id"] for row, _ in rows)
    if unknown:
        raise QpdaError(f"{FEATURE_TERMS_FILE}: unknown feature {', '.join(sorted(unknown))}")
    for feature, references in links.items():
        unique(
            [f"{ref.snapshot}/{ref.term.id}" for ref in references],
            "PSI term reference",
            f"{FEATURE_TERMS_FILE}: {feature}",
        )
    features: dict[str, list[Feature]] = {}
    for row, where in rows:
        terms = tuple(links.get(row["id"], ()))
        features.setdefault(row["part"], []).append(_feature(row, where, terms))
    for part, items in features.items():
        unique([feature.label for feature in items], "feature label", f"{FEATURES_FILE}: {part}")
    return {part: tuple(items) for part, items in features.items()}


def _feature(row: dict[str, str], where: str, psi_terms: tuple[TermReference, ...]) -> Feature:
    if not row["id"] or not row["label"]:
        raise QpdaError(f"{where}: a feature row needs an id and a label")
    feature_class = one_of(row["class"], FEATURE_CLASSES, f"{where}: class")
    if (row["caution"] == "") != (feature_class == "standard"):
        raise QpdaError(f"{where}: a caution is required exactly for disputed and unsafe rows")
    return Feature(
        id=row["id"],
        label=row["label"],
        description=row["description"] or None,
        prepaired_row=row["prepaired_row"] or None,
        feature_class=feature_class,
        caution=row["caution"] or None,
        references=tuple(doi.strip() for doi in row["references"].split(";") if doi.strip()),
        psi_terms=psi_terms,
    )
