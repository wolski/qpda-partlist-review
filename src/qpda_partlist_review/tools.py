"""Tool entries read from ``tools/<tool>.yaml`` (schema in ``docs/tool-entry.md``)."""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from pathlib import Path

from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.fields import (
    field,
    flag,
    integer,
    mapping,
    mappings,
    read_yaml,
    text,
    texts,
    unique,
)
from qpda_partlist_review.partlist import Partlist, load_partlist

TOOLS_DIR = "tools"
"""Folder of the tool entries, relative to the repository root."""


@dataclass(frozen=True)
class Component:
    """One repository that is part of a tool, pinned at a version."""

    name: str
    repository: str
    version: str
    licence: str
    language: str


@dataclass(frozen=True)
class DeclaredFeature:
    """A feature the tool entry declares for a part; declared, not judged."""

    label: str
    implementation: str
    evidence: str


@dataclass(frozen=True)
class PartClaim:
    """What a tool entry declares for one part."""

    part: str
    claimed: bool
    components: tuple[str, ...]
    documentation: tuple[str, ...]
    features: tuple[DeclaredFeature, ...]


@dataclass(frozen=True)
class ToolEntry:
    """A submitter's declaration of one tool."""

    tool: str
    title: str
    declared_by: str
    date: str
    components: tuple[Component, ...]
    papers: tuple[str, ...]
    parts: tuple[PartClaim, ...]

    def claim(self, part_id: str) -> PartClaim:
        """Return the declaration for part ``part_id``.

        Raises:
            QpdaError: If the entry has no such part.
        """
        for claim in self.parts:
            if claim.part == part_id:
                return claim
        raise QpdaError(f"tool {self.tool!r} has no part {part_id!r}")

    def part_components(self, part_id: str) -> tuple[Component, ...]:
        """Return the components to review for a part.

        These are the components the part lists, or every component of the tool when the part
        lists none (typically an unclaimed part, where the reviewer must confirm the absence).
        """
        names = self.claim(part_id).components
        if not names:
            return self.components
        return tuple(component for component in self.components if component.name in names)


def tool_path(root: Path, tool_id: str) -> Path:
    """Return the path of the tool entry ``tool_id``."""
    return root / TOOLS_DIR / f"{tool_id}.yaml"


def tool_ids(root: Path) -> list[str]:
    """Return the ids of all tool entries under ``root``, sorted."""
    return sorted(path.stem for path in (root / TOOLS_DIR).glob("*.yaml"))


def load_tool(root: Path, tool_id: str) -> ToolEntry:
    """Read a tool entry and validate it against the part list.

    Args:
        root: Repository root.
        tool_id: Tool id, the file name of ``tools/<tool_id>.yaml`` without extension.

    Returns:
        The validated tool entry.

    Raises:
        QpdaError: If the entry is missing, malformed, or does not cover every part of the
            part list.
    """
    path = tool_path(root, tool_id)
    where = f"{TOOLS_DIR}/{path.name}"
    data = mapping(read_yaml(path), where)
    if integer(data, "schema", where) != 1:
        raise QpdaError(f"{where}: unsupported schema {data['schema']!r}; expected 1")
    entry = ToolEntry(
        tool=text(data, "tool", where),
        title=text(data, "title", where),
        declared_by=text(data, "declared_by", where),
        date=_date(field(data, "date", where), f"{where}.date"),
        components=tuple(
            _component(item, label) for item, label in mappings(data, "components", where)
        ),
        papers=tuple(
            text(item, "doi", label)
            for item, label in mappings(data, "papers", where, optional=True)
        ),
        parts=_claims(mapping(field(data, "parts", where), f"{where}.parts"), f"{where}.parts"),
    )
    if entry.tool != tool_id:
        raise QpdaError(f"{where}: tool is {entry.tool!r}, but the file name says {tool_id!r}")
    validate_tool(entry, load_partlist(root), where)
    return entry


def validate_tool(entry: ToolEntry, partlist: Partlist, where: str) -> None:
    """Check a tool entry against the part list and against itself.

    Raises:
        QpdaError: If a part of the part list is missing, a part is unknown, a part names an
            unknown component, or an unclaimed part declares features.
    """
    unique([component.name for component in entry.components], "component", where)
    declared = [claim.part for claim in entry.parts]
    missing = [part_id for part_id in partlist.part_ids() if part_id not in declared]
    if missing:
        raise QpdaError(
            f"{where}: parts {', '.join(missing)} are missing; every part in partlist.yaml must "
            "appear, with claimed: false when the tool does not offer it"
        )
    unknown = [part_id for part_id in declared if part_id not in partlist.part_ids()]
    if unknown:
        raise QpdaError(f"{where}: parts {', '.join(unknown)} are not in partlist.yaml")
    names = {component.name for component in entry.components}
    for claim in entry.parts:
        for name in claim.components:
            if name not in names:
                raise QpdaError(f"{where}.parts.{claim.part}: unknown component {name!r}")
        if not claim.claimed and claim.features:
            raise QpdaError(
                f"{where}.parts.{claim.part}: claimed is false but features are declared"
            )


def _date(value: object, where: str) -> str:
    if isinstance(value, dt.date):
        return value.isoformat()
    if isinstance(value, str):
        return value
    raise QpdaError(f"{where}: expected a date YYYY-MM-DD, got {value!r}")


def _component(data: dict[str, object], where: str) -> Component:
    return Component(
        name=text(data, "name", where),
        repository=text(data, "repository", where),
        version=text(data, "version", where),
        licence=text(data, "licence", where),
        language=text(data, "language", where),
    )


def _claims(data: dict[str, object], where: str) -> tuple[PartClaim, ...]:
    claims: list[PartClaim] = []
    for part_id, value in data.items():
        label = f"{where}.{part_id}"
        claim = mapping(value, label)
        claims.append(
            PartClaim(
                part=part_id,
                claimed=flag(claim, "claimed", label),
                components=texts(claim, "components", label, optional=True),
                documentation=texts(claim, "documentation", label, optional=True),
                features=tuple(
                    DeclaredFeature(
                        label=text(item, "label", item_label),
                        implementation=text(item, "implementation", item_label),
                        evidence=text(item, "evidence", item_label),
                    )
                    for item, item_label in mappings(claim, "features", label, optional=True)
                ),
            )
        )
    return tuple(claims)
