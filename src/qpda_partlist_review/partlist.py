"""The part list: the tables in ``config/``, declared in ``config/schema.sql``, and the manifest
naming the pinned rOpenSci standards and the PSI vocabularies.

Every table is loaded into an in-memory SQLite database built from the schema, so its keys,
foreign keys and allowed values are checked where they are declared.
"""

from __future__ import annotations

import sqlite3
from dataclasses import dataclass
from pathlib import Path

from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.fields import integer, mapping, read_tsv, read_yaml, text, texts
from qpda_partlist_review.vocabulary import (
    TermReference,
    Vocabulary,
    load_vocabularies,
    term_reference,
)

PARTLIST_FILE = "config/partlist.yaml"
"""Part-list manifest, relative to the repository root."""

PARTLIST_SCHEMA = 3
"""Manifest schema: the part list is in the tables of ``SCHEMA_FILE``."""

SCHEMA_FILE = "config/schema.sql"
"""Declaration of the part-list tables: one ``CREATE TABLE`` per file ``config/<table>.tsv``."""

CONFIG_DIR = "config"
"""Folder of the part-list tables, relative to the repository root."""

ROPENSCI = "rOpenSci"
"""Source of a standard from the rOpenSci statistical software standards."""


@dataclass(frozen=True)
class Table:
    """One part-list table as its file holds it: ``rows[n]`` is line n + 2 of ``path``."""

    name: str
    path: str
    columns: tuple[str, ...]
    rows: tuple[tuple[str, ...], ...]


@dataclass(frozen=True)
class Family:
    """A family of QPDA's own standards, e.g. provenance."""

    code: str
    title: str
    description: str
    status: str
    """``agreed`` or ``candidate``: still under discussion."""
    references: tuple[str, ...]


@dataclass(frozen=True)
class Standard:
    """One standard a review judges with Y, N or NA.

    An rOpenSci standard's text is in our pinned copy of the book, at ``location``, e.g.
    ``standards/general.md#L60``; a QPDA standard's text is its ``statement``, ``why``,
    ``typical_fail`` and ``references``.
    """

    code: str
    source: str
    label: str
    location: str | None
    family: str | None
    statement: str | None
    why: str | None
    typical_fail: str | None
    references: tuple[str, ...]

    def is_ropensci(self) -> bool:
        """Return whether the standard comes from the rOpenSci statistical software standards."""
        return self.source == ROPENSCI


@dataclass(frozen=True)
class Feature:
    """One feature row of a part; ``prepaired_row`` names the matching PrePAIReD table row."""

    id: str
    label: str
    description: str | None
    prepaired_row: str | None
    feature_class: str
    """``standard``, ``disputed`` or ``unsafe``; ``class`` in the features table."""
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
    standards: tuple[Standard, ...]
    """The standards the part is judged on, in review order."""
    features: tuple[Feature, ...]
    short_title: str | None = None

    def label(self) -> str:
        """Return the short title for narrow places such as table headers, else the title."""
        return self.short_title or self.title

    def standard_codes(self) -> tuple[str, ...]:
        """Return the codes of the part's standards in review order."""
        return tuple(standard.code for standard in self.standards)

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


@dataclass(frozen=True)
class Partlist:
    """The whole part list."""

    standards_source: StandardsSource
    parts: tuple[Part, ...]
    families: tuple[Family, ...]
    standards: tuple[Standard, ...]
    tables: tuple[Table, ...]
    """Every table as its file holds it, in the order of ``SCHEMA_FILE``."""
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
        raise QpdaError(f"unknown part {part_id!r}; {CONFIG_DIR}/parts.tsv has: {known}")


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
        QpdaError: If a file is missing or invalid, or a row breaks a key, a foreign key or an
            allowed value declared in ``SCHEMA_FILE``, or names an unknown PSI term.
    """
    where = PARTLIST_FILE
    manifest = root / PARTLIST_FILE
    data = mapping(read_yaml(manifest), where)
    if integer(data, "schema", where) != PARTLIST_SCHEMA:
        raise QpdaError(
            f"{where}: unsupported schema {data['schema']!r}; expected {PARTLIST_SCHEMA}"
        )
    source = mapping(data.get("standards_source"), f"{where}.standards_source")
    standards_source = StandardsSource(
        repository=text(source, "repository", f"{where}.standards_source"),
        commit=text(source, "commit", f"{where}.standards_source"),
        licence=text(source, "licence", f"{where}.standards_source"),
        files=texts(source, "files", f"{where}.standards_source"),
    )
    tables = load_tables(root)
    rows = {table.name: _records(table) for table in tables}
    standards = {row["code"]: _standard(row) for row, _ in rows["standards"]}
    by_part: dict[str, list[Standard]] = {}
    for row, _ in rows["part_standards"]:
        by_part.setdefault(row["part"], []).append(standards[row["standard"]])
    vocabularies = load_vocabularies(data, manifest)
    features = _features(rows, vocabularies)
    parts = tuple(
        Part(
            id=row["id"],
            title=row["title"],
            covers=row["covers"],
            standards=tuple(by_part.get(row["id"], ())),
            features=features.get(row["id"], ()),
            short_title=row["short_title"] or None,
        )
        for row, _ in rows["parts"]
    )
    families = tuple(
        Family(
            row["code"], row["title"], row["description"], row["status"], _list(row["references"])
        )
        for row, _ in rows["families"]
    )
    return Partlist(
        standards_source=standards_source,
        parts=parts,
        families=families,
        standards=tuple(standards.values()),
        tables=tables,
        vocabularies=tuple(vocabularies.values()),
    )


def load_tables(root: Path) -> tuple[Table, ...]:
    """Load every table of ``SCHEMA_FILE`` from its file and check it against the declaration.

    Args:
        root: Repository root.

    Returns:
        The tables in the order of the schema, each as its file holds it.

    Raises:
        QpdaError: If the schema or a file is missing, a header differs from the declared
            columns, or a row breaks a constraint; the message names the file and line.
    """
    schema = root / SCHEMA_FILE
    if not schema.is_file():
        raise QpdaError(f"{schema}: file not found")
    database = sqlite3.connect(":memory:")
    try:
        database.executescript(schema.read_text(encoding="utf-8"))
        tables = tuple(_load_table(root, database, name) for name in _table_names(database))
        _check_foreign_keys(root, database)
    finally:
        database.close()
    return tables


def _table_names(database: sqlite3.Connection) -> list[str]:
    query = "SELECT name FROM sqlite_master WHERE type = 'table' ORDER BY rowid"
    return [str(name) for (name,) in database.execute(query)]


def _load_table(root: Path, database: sqlite3.Connection, name: str) -> Table:
    columns = tuple(str(row[1]) for row in database.execute(f'PRAGMA table_info("{name}")'))
    path = f"{CONFIG_DIR}/{name}.tsv"
    rows = read_tsv(root / path, columns)
    insert = f'INSERT INTO "{name}" VALUES ({", ".join("?" * len(columns))})'
    for row, where in rows:
        try:
            database.execute(insert, [row[column] or None for column in columns])
        except sqlite3.IntegrityError as error:
            raise QpdaError(f"{where}: {error}") from None
    return Table(name, path, columns, tuple(tuple(row[c] for c in columns) for row, _ in rows))


def _check_foreign_keys(root: Path, database: sqlite3.Connection) -> None:
    violation = database.execute("PRAGMA foreign_key_check").fetchone()
    if violation is None:
        return
    table, rowid, parent, key = violation
    column = next(
        str(row[3])
        for row in database.execute(f'PRAGMA foreign_key_list("{table}")')
        if row[0] == key
    )
    (value,) = database.execute(
        f'SELECT "{column}" FROM "{table}" WHERE rowid = ?', (rowid,)
    ).fetchone()
    path = root / CONFIG_DIR / f"{table}.tsv"
    raise QpdaError(f"{path}:{rowid + 1}: {column} {value!r} is not in {parent}")


def _records(table: Table) -> list[tuple[dict[str, str], str]]:
    """Return each row as a mapping from column to cell, with its ``path:line`` label."""
    return [
        (dict(zip(table.columns, cells, strict=True)), f"{table.path}:{number}")
        for number, cells in enumerate(table.rows, start=2)
    ]


def _list(cell: str) -> tuple[str, ...]:
    """Return the items of a cell that lists several, separated by semicolons."""
    return tuple(item.strip() for item in cell.split(";") if item.strip())


def _standard(row: dict[str, str]) -> Standard:
    return Standard(
        code=row["code"],
        source=row["source"],
        label=row["label"],
        location=row["location"] or None,
        family=row["family"] or None,
        statement=row["statement"] or None,
        why=row["why"] or None,
        typical_fail=row["typical_fail"] or None,
        references=_list(row["references"]),
    )


def _features(
    rows: dict[str, list[tuple[dict[str, str], str]]], vocabularies: dict[str, Vocabulary]
) -> dict[str, tuple[Feature, ...]]:
    """Return the feature rows by part id, each with its PSI term links."""
    links: dict[str, list[TermReference]] = {}
    for link, where in rows["feature_terms"]:
        links.setdefault(link["feature"], []).append(term_reference(link, where, vocabularies))
    features: dict[str, list[Feature]] = {}
    for row, _ in rows["features"]:
        feature = Feature(
            id=row["id"],
            label=row["label"],
            description=row["description"] or None,
            prepaired_row=row["prepaired_row"] or None,
            feature_class=row["class"],
            caution=row["caution"] or None,
            references=_list(row["references"]),
            psi_terms=tuple(links.get(row["id"], ())),
        )
        features.setdefault(row["part"], []).append(feature)
    return {part: tuple(items) for part, items in features.items()}
