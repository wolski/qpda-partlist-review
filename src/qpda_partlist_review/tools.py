"""Tool entries read from ``tools/<tool>.yaml`` (schema in ``docs/tool-entry.md``)."""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import TYPE_CHECKING, override

import yaml

from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.fields import (
    field,
    integer,
    mapping,
    mappings,
    one_of,
    text,
    texts,
    unique,
)
from qpda_partlist_review.partlist import Partlist, Run, load_partlist

if TYPE_CHECKING:
    from collections.abc import Hashable
    from pathlib import Path
    from typing import Any

TOOLS_DIR = "tools"
"""Folder of the tool entries, relative to the repository root."""

ARCHIVED_TOOLS_DIR = f"{TOOLS_DIR}/archived"
"""Tool entries kept for provenance after removal from the review grid."""

TOOL_SCHEMA = 3
"""Tool entry schema: chapters, excluded sections and component sections."""

REQUIRED_CHAPTER = "general"
"""The chapter every tool is reviewed in."""


@dataclass(frozen=True)
class Component:
    """One repository that is part of a tool, pinned at a version."""

    name: str
    repository: str
    version: str
    licence: str
    language: str
    sections: tuple[str, ...] | None = None
    """The sections the component is read for; None: every run."""


@dataclass(frozen=True)
class ChapterScope:
    """The sections omitted from scoring within one chapter of one set."""

    id: str
    excluded_sections: tuple[str, ...]


@dataclass(frozen=True)
class Membership:
    """A tool's choice of chapters in one set, using stable evidence identifiers."""

    id: str
    role: str
    review_url: str | None
    chapters: tuple[ChapterScope, ...]


@dataclass(frozen=True)
class ToolEntry:
    """The configured repositories, chapters, excluded sections and papers for a tool."""

    tool: str
    title: str
    components: tuple[Component, ...]
    papers: tuple[str, ...]
    sets: tuple[Membership, ...]

    @property
    def chapters(self) -> tuple[str, ...]:
        """Union used only for component checks and tool-wide run selection."""
        return tuple(dict.fromkeys(c.id for group in self.sets for c in group.chapters))

    def runs(self, partlist: Partlist) -> tuple[Run, ...]:
        """Return the runs of the tool's chapters, in table order."""
        return tuple(run for run in partlist.runs if run.chapter.id in self.chapters)

    def components_for(self, run: Run) -> tuple[Component, ...]:
        """Return the repositories read in a review of ``run``."""
        sections = set(run.section_ids())
        return tuple(
            c for c in self.components if c.sections is None or sections.intersection(c.sections)
        )


def tool_path(root: Path, tool_id: str) -> Path:
    """Return the path of the tool entry ``tool_id``."""
    return root / TOOLS_DIR / f"{tool_id}.yaml"


def tool_ids(root: Path) -> list[str]:
    """Return the ids of all tool entries under ``root``, sorted."""
    return sorted(path.stem for path in (root / TOOLS_DIR).glob("*.yaml"))


class _ToolLoader(yaml.SafeLoader):
    """Reject duplicate keys before a membership or pin can be overwritten."""

    @override
    def construct_mapping(self, node: yaml.MappingNode, deep: bool = False) -> dict[Hashable, Any]:
        result = super().construct_mapping(node, deep)
        if len(result) != len(node.value):
            msg = f"duplicate key in mapping at {node.start_mark}"
            raise yaml.YAMLError(msg)
        return result


def _read(path: Path, where: str) -> dict[str, object]:
    try:
        loader = _ToolLoader(path.read_text(encoding="utf-8"))
        try:
            data = loader.get_single_data()
        finally:
            loader.dispose()
    except FileNotFoundError as error:
        msg = f"{where}: file not found"
        raise QpdaError(msg) from error
    except yaml.YAMLError as error:
        msg = f"{where}: invalid YAML: {error}"
        raise QpdaError(msg) from error
    return mapping(data, where)


def _check_keys(data: dict[str, object], where: str, *allowed: str) -> None:
    for key, value in data.items():
        if key not in allowed:
            msg = f"{where}.{key}: unknown field, expected one of {', '.join(allowed)}"
            raise QpdaError(msg)
        if value is None or (isinstance(value, str) and not value.strip()):
            msg = f"{where}.{key}: value must not be blank"
            raise QpdaError(msg)


def _scope(book: Partlist, chapter: str, value: object, where: str) -> ChapterScope:
    settings = mapping(value, where)
    _check_keys(settings, where, "excluded_sections")
    path = f"{where}.excluded_sections"
    excluded = texts(settings, "excluded_sections", where, optional=True)
    if "excluded_sections" in settings and not excluded:
        msg = f"{path}: expected at least one section id"
        raise QpdaError(msg)
    unique(list(excluded), "section", path)
    parents = {s.id: s.chapter for s in book.sections()}
    for section in excluded:
        one_of(section, tuple(parents), path)
        if parents[section] != chapter:
            keys = {row[0]: row[-1] for t in book.tables if t.name == "chapters" for row in t.rows}
            msg = f"{path}: {section} belongs to {keys[parents[section]]}"
            raise QpdaError(msg)
    return ChapterScope(chapter, excluded)


def _membership(book: Partlist, sid: str, value: object, where: str) -> Membership:
    data = mapping(value, where)
    _check_keys(data, where, "role", "review_url", "chapters")
    role = text(data, "role", where) if "role" in data else "member"
    one_of(role, ("member", "reference"), f"{where}.role")
    url = text(data, "review_url", where) if "review_url" in data else None
    if url and not re.fullmatch(r"https://[^/\s]+(?:/\S*)?", url):
        msg = f"{where}.review_url: expected an HTTPS link"
        raise QpdaError(msg)
    tables = {t.name: t.rows for t in book.tables}
    keys = {row[0]: row[-1] for row in tables["chapters"]}
    allowed = {keys[c]: c for group, c in tables["set_chapters"] if group == sid}
    chapters = mapping(field(data, "chapters", where), f"{where}.chapters")
    if not chapters:
        msg = f"{where}.chapters: choose at least one chapter"
        raise QpdaError(msg)
    _check_keys(chapters, f"{where}.chapters", *allowed)
    scopes = tuple(
        _scope(book, c, chapters[key], f"{where}.chapters.{key}")
        for key, c in allowed.items()
        if key in chapters
    )
    return Membership(sid, role, url, scopes)


def _memberships(book: Partlist, data: dict[str, object], where: str) -> tuple[Membership, ...]:
    groups = mapping(field(data, "sets", where), f"{where}.sets")
    allowed = {row[-1]: row[0] for t in book.tables if t.name == "sets" for row in t.rows}
    if not groups:
        msg = f"{where}.sets: choose at least one set"
        raise QpdaError(msg)
    _check_keys(groups, f"{where}.sets", *allowed)
    return tuple(
        _membership(book, allowed[key], value, f"{where}.sets.{key}")
        for key, value in groups.items()
    )


def _paper(item: dict[str, object], label: str) -> str:
    _check_keys(item, label, "doi")
    return text(item, "doi", label)


def load_tool(root: Path, tool_id: str, *, book: Partlist | None = None) -> ToolEntry:
    """Read and validate a tool entry.

    Args:
        root: Repository root.
        book: Already validated chapters and runs when reading the full registry.
        tool_id: Tool id, the file name of ``tools/<tool_id>.yaml`` without extension.

    Returns:
        The validated tool entry.

    Raises:
        QpdaError: If the entry is missing or malformed, its tool id disagrees with the file
            name, component names repeat, ``chapters`` lacks ``general`` or names an unknown
            chapter, a section list names an unknown section, or a run has no component.
    """
    path = tool_path(root, tool_id)
    where = f"{TOOLS_DIR}/{path.name}"
    data = _read(path, where)
    if integer(data, "schema", where) != TOOL_SCHEMA:
        msg = f"{where}: unsupported schema {data['schema']!r}; expected {TOOL_SCHEMA}"
        raise QpdaError(msg)
    _check_keys(data, where, "schema", "tool", "title", "components", "papers", "sets")
    partlist = book or load_partlist(root)
    entry = ToolEntry(
        tool=text(data, "tool", where),
        title=text(data, "title", where),
        components=tuple(
            _component(item, label) for item, label in mappings(data, "components", where)
        ),
        papers=tuple(
            _paper(item, label) for item, label in mappings(data, "papers", where, optional=True)
        ),
        sets=_memberships(partlist, data, where),
    )
    if not re.fullmatch("[a-z0-9_]+", entry.tool):
        msg = f"{where}.tool: expected a lowercase identifier"
        raise QpdaError(msg)
    if entry.tool != tool_id:
        msg = f"{where}: tool is {entry.tool!r}, but the file name says {tool_id!r}"
        raise QpdaError(msg)
    if not entry.components:
        msg = f"{where}.components: expected at least one repository"
        raise QpdaError(msg)
    unique([component.name for component in entry.components], "component", where)
    unique(list(entry.papers), "paper", where)
    if REQUIRED_CHAPTER not in entry.chapters:
        msg = f"{where}.sets: must include {REQUIRED_CHAPTER!r} in at least one set"
        raise QpdaError(msg)
    own_sections = tuple(
        section.id
        for chapter in partlist.chapters
        if chapter.id in entry.chapters
        for section in chapter.sections
    )
    for component in entry.components:
        for section in component.sections or ():
            one_of(section, own_sections, f"{where}: component {component.name!r} sections")
    uncovered = [run.id for run in entry.runs(partlist) if not entry.components_for(run)]
    if uncovered:
        msg = f"{where}: no component configured for {', '.join(uncovered)}"
        raise QpdaError(msg)
    return entry


def _component(data: dict[str, object], where: str) -> Component:
    _check_keys(data, where, "name", "repository", "version", "licence", "language", "sections")
    sections = None
    if "sections" in data:
        sections = texts(data, "sections", where)
        if not sections:
            msg = f"{where}.sections: expected at least one section id"
            raise QpdaError(msg)
        unique(list(sections), "section", f"{where}.sections")
    return Component(
        name=text(data, "name", where),
        repository=text(data, "repository", where),
        version=text(data, "version", where),
        licence=text(data, "licence", where),
        language=text(data, "language", where),
        sections=sections,
    )
