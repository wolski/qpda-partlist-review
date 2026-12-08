"""Tool entries read from ``tools/<tool>.yaml`` (schema in ``docs/tool-entry.md``)."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.fields import integer, mapping, mappings, read_yaml, text, unique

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
class ToolEntry:
    """The basic information on one tool: what to review, and the papers to count citations of.

    What the tool offers is not declared here; the reviews find it.
    """

    tool: str
    title: str
    components: tuple[Component, ...]
    papers: tuple[str, ...]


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
            name, or two components share a name.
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
    )
    if entry.tool != tool_id:
        raise QpdaError(f"{where}: tool is {entry.tool!r}, but the file name says {tool_id!r}")
    unique([component.name for component in entry.components], "component", where)
    return entry


def _component(data: dict[str, object], where: str) -> Component:
    return Component(
        name=text(data, "name", where),
        repository=text(data, "repository", where),
        version=text(data, "version", where),
        licence=text(data, "licence", where),
        language=text(data, "language", where),
    )
