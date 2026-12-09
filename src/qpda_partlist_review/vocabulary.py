"""Read and validate the pinned PSI term snapshots used by feature rows."""

from __future__ import annotations

import csv
from dataclasses import dataclass
from hashlib import sha256
from io import StringIO
from pathlib import Path
from urllib.parse import urlsplit

from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.fields import mappings, one_of, text, unique

TERM_FIELDS = (
    "PSI-Quant local ID",
    "PSI-Quant label",
    "Root branch",
    "PSI-Quant parent(s)",
    "PSI-Quant synonyms",
    "PSI-Quant definition",
    "Relation",
    "PSI-MS anchor ID",
    "PSI-MS anchor label",
)
RELATIONS = ("exact", "narrower", "broader", "related")
"""The scope of the vocabulary term relative to the feature row."""


@dataclass(frozen=True)
class Term:
    """One row from the PSI overlap snapshot."""

    id: str
    label: str
    branch: str
    parents: str
    synonyms: str
    definition: str
    psi_ms_relation: str
    psi_ms_anchor_id: str
    psi_ms_anchor_label: str


@dataclass(frozen=True)
class Vocabulary:
    """A checksum-pinned TSV relative to the manifest directory."""

    id: str
    title: str
    path: Path
    source_url: str
    checksum: str
    terms: dict[str, Term]


@dataclass(frozen=True)
class TermReference:
    """The resolved PSI term for a feature and its relation to that feature."""

    snapshot: str
    term: Term
    relation: str


def load_vocabularies(data: dict[str, object], manifest: Path) -> dict[str, Vocabulary]:
    """Load each optional vocabulary declaration and verify the bytes it pins."""
    vocabularies = [
        _vocabulary(item, where, manifest.parent)
        for item, where in mappings(data, "vocabularies", str(manifest), optional=True)
    ]
    unique([v.id for v in vocabularies], "vocabulary id", str(manifest))
    return {v.id: v for v in vocabularies}


def term_references(
    data: dict[str, object], where: str, vocabularies: dict[str, Vocabulary]
) -> tuple[TermReference, ...]:
    """Resolve each feature reference against its declared vocabulary snapshot."""
    references: list[TermReference] = []
    for item, location in mappings(data, "psi_terms", where, optional=True):
        snapshot = text(item, "snapshot", location)
        term_id = text(item, "term_id", location)
        vocabulary = vocabularies.get(snapshot)
        if vocabulary is None:
            raise QpdaError(f"{location}: unknown vocabulary snapshot {snapshot!r}")
        if term_id not in vocabulary.terms:
            raise QpdaError(f"{location}: unknown term {term_id!r} in {snapshot!r}")
        relation = one_of(text(item, "relation", location), RELATIONS, f"{location}.relation")
        references.append(TermReference(snapshot, vocabulary.terms[term_id], relation))
    unique([f"{ref.snapshot}/{ref.term.id}" for ref in references], "PSI term reference", where)
    return tuple(references)


def _vocabulary(data: dict[str, object], where: str, directory: Path) -> Vocabulary:
    path = (directory / text(data, "path", where)).resolve()
    if not path.is_relative_to(directory.resolve()) or path.suffix != ".tsv":
        raise QpdaError(f"{where}.path: expected a TSV under the manifest directory")
    if not path.is_file():
        raise QpdaError(f"{path}: file not found")
    raw = path.read_bytes()
    checksum = text(data, "sha256", where)
    if sha256(raw).hexdigest() != checksum:
        raise QpdaError(f"{path}: vocabulary SHA-256 does not match the manifest")
    url = text(data, "source_url", where)
    parsed_url = urlsplit(url)
    if parsed_url.scheme != "https" or not parsed_url.netloc:
        raise QpdaError(f"{where}.source_url: expected an HTTPS URL")
    return Vocabulary(
        text(data, "id", where),
        text(data, "title", where),
        path.relative_to(directory.resolve()),
        url,
        checksum,
        _terms(raw.decode("utf-8"), path),
    )


def _terms(source: str, path: Path) -> dict[str, Term]:
    rows = csv.DictReader(StringIO(source), delimiter="\t")
    if missing := set(TERM_FIELDS).difference(rows.fieldnames or ()):
        raise QpdaError(f"{path}: missing vocabulary columns: {', '.join(sorted(missing))}")
    terms: dict[str, Term] = {}
    for row in rows:
        term = Term(*(row.get(field) or "" for field in TERM_FIELDS))
        if not term.id or not term.label or term.id in terms:
            raise QpdaError(f"{path}:{rows.line_num}: missing label or missing/duplicate term ID")
        terms[term.id] = term
    return terms
