"""Tool entries read from ``tools/<tool>.yaml`` (schema in ``docs/tool-entry.md``)."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.fields import (
    integer,
    mapping,
    mappings,
    one_of,
    read_yaml,
    text,
    texts,
    unique,
)
from qpda_partlist_review.partlist import load_partlist

TOOLS_DIR = "tools"
"""Folder of the tool entries, relative to the repository root."""

ARCHIVED_TOOLS_DIR = f"{TOOLS_DIR}/archived"
"""Tool entries kept for provenance after removal from the review grid."""


@dataclass(frozen=True)
class Component:
    """One repository that is part of a tool, pinned at a version."""

    name: str
    repository: str
    version: str
    licence: str
    language: str
    parts: tuple[str, ...] | None = None


@dataclass(frozen=True)
class ToolEntry:
    """The configured repositories, comparison scope and papers for a tool."""

    tool: str
    title: str
    components: tuple[Component, ...]
    papers: tuple[str, ...]
    excluded_parts: tuple[str, ...] = ()

    def includes_in_comparison(self, part: str) -> bool:
        """Return whether the comparison includes this part for the tool."""
        return part not in self.excluded_parts

    def components_for(self, part: str) -> tuple[Component, ...]:
        """Return the repositories configured for a review of this part."""
        return tuple(c for c in self.components if c.parts is None or part in c.parts)


def tool_path(root: Path, tool_id: str) -> Path:
    """Return the path of the tool entry ``tool_id``."""
    return root / TOOLS_DIR / f"{tool_id}.yaml"


def tool_ids(root: Path) -> list[str]:
    """Return the ids of all tool entries under ``root``, sorted."""
    return sorted(path.stem for path in (root / TOOLS_DIR).glob("*.yaml"))


def load_tool(root: Path, tool_id: str) -> ToolEntry:
    """Read and validate a tool entry.

    Args:
        root: Repository root.
        tool_id: Tool id, the file name of ``tools/<tool_id>.yaml`` without extension.

    Returns:
        The validated tool entry.

    Raises:
        QpdaError: If the entry is missing or malformed, its tool id disagrees with the file
            name, component names repeat, scope lists refer to unknown parts, or a part
            has no component.
    """
    path = tool_path(root, tool_id)
    where = f"{TOOLS_DIR}/{path.name}"
    data = mapping(read_yaml(path), where)
    if integer(data, "schema", where) != 1:
        raise QpdaError(f"{where}: unsupported schema {data['schema']!r}; expected 1")
    entry = ToolEntry(
        tool=text(data, "tool", where),
        title=text(data, "title", where),
        components=tuple(
            _component(item, label) for item, label in mappings(data, "components", where)
        ),
        papers=tuple(
            text(item, "doi", label)
            for item, label in mappings(data, "papers", where, optional=True)
        ),
        excluded_parts=texts(data, "excluded_parts", where, optional=True),
    )
    if entry.tool != tool_id:
        raise QpdaError(f"{where}: tool is {entry.tool!r}, but the file name says {tool_id!r}")
    if not entry.components:
        raise QpdaError(f"{where}.components: expected at least one repository")
    unique([component.name for component in entry.components], "component", where)
    if entry.excluded_parts or any(component.parts is not None for component in entry.components):
        part_ids = load_partlist(root).part_ids()
        unique(list(entry.excluded_parts), "part id", f"{where}.excluded_parts")
        for part in entry.excluded_parts:
            one_of(part, part_ids, f"{where}.excluded_parts")
        for component in entry.components:
            for part in component.parts or ():
                one_of(part, part_ids, f"{where}: component {component.name!r} parts")
        uncovered = [part for part in part_ids if not entry.components_for(part)]
        if uncovered:
            raise QpdaError(f"{where}: no component configured for {', '.join(uncovered)}")
    return entry


def _component(data: dict[str, object], where: str) -> Component:
    parts = None
    if "parts" in data:
        parts = texts(data, "parts", where)
        if not parts:
            raise QpdaError(f"{where}.parts: expected at least one part id")
        unique(list(parts), "part id", f"{where}.parts")
    return Component(
        name=text(data, "name", where),
        repository=text(data, "repository", where),
        version=text(data, "version", where),
        licence=text(data, "licence", where),
        language=text(data, "language", where),
        parts=parts,
    )
