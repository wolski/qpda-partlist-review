"""Resolve comparison sets to active tools and their ordered runs."""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.partlist import Partlist, Run, load_partlist
from qpda_partlist_review.tools import ChapterScope, ToolEntry, load_tool, tool_ids

if TYPE_CHECKING:
    from pathlib import Path


@dataclass(frozen=True)
class Member:
    """The scope of one tool within a comparison."""

    tool: str
    role: str
    review_url: str | None
    scopes: tuple[ChapterScope, ...]
    runs: tuple[str, ...]

    @property
    def chapters(self) -> tuple[str, ...]:
        """Return the member's chapter IDs in set order."""
        return tuple(c.id for c in self.scopes)


@dataclass(frozen=True)
class ComparisonSet:
    """One question, with its members and ordered chapters."""

    id: str
    title: str
    question: str
    is_default: bool
    chapters: tuple[str, ...]
    members: tuple[Member, ...]

    def pairs(self) -> set[tuple[str, str]]:
        """Return the tool and run keys included in this comparison."""
        return {(m.tool, run) for m in self.members for run in m.runs}


@dataclass(frozen=True)
class Registry:
    """The complete registry before any host or job filters."""

    partlist: Partlist
    entries: tuple[ToolEntry, ...]
    sets: tuple[ComparisonSet, ...]

    def select(self, name: str | None = None) -> tuple[tuple[ToolEntry, Run], ...]:
        """Select the default, a named set or the union, in tool and run order."""
        selected = [
            s for s in self.sets if name in ("all", s.id) or (name is None and s.is_default)
        ]
        if not selected:
            msg = f"unknown comparison set {name!r}"
            raise QpdaError(msg)
        keys = {pair for s in selected for pair in s.pairs()}
        return tuple(
            (entry, run)
            for entry in self.entries
            for run in self.partlist.runs
            if (entry.tool, run.id) in keys
        )


def load_registry(root: Path) -> Registry:
    """Resolve memberships from active tools and check every tool-specific feature assignment."""
    book = load_partlist(root)
    entries = tuple(load_tool(root, tool, book=book) for tool in tool_ids(root))
    tables = {t.name: t.rows for t in book.tables}
    roster: dict[str, list[Member]] = {}
    for entry in entries:
        for membership in entry.sets:
            chosen = {c.id for c in membership.chapters}
            runs = tuple(r.id for r in book.runs if r.chapter.id in chosen)
            roster.setdefault(membership.id, []).append(
                Member(
                    entry.tool, membership.role, membership.review_url, membership.chapters, runs
                )
            )
    for line, (sid, tool, _) in enumerate(tables["set_features"], start=2):
        if tool and not any(m.tool == tool for m in roster.get(sid, [])):
            msg = f"config/set_features.tsv:{line}: {tool!r} is not a member of {sid!r}"
            raise QpdaError(msg)
    groups: list[ComparisonSet] = []
    for key, title, question, flag, _ in tables["sets"]:
        chapters = tuple(c for s, c in tables["set_chapters"] if s == key)
        members = tuple(sorted(roster.get(key, []), key=lambda m: m.role))
        if not members:
            msg = f"config/sets.tsv: empty comparison set {key!r}"
            raise QpdaError(msg)
        groups.append(ComparisonSet(key, title, question, flag == "1", chapters, members))
    if not any(s.is_default for s in groups):
        msg = "config/sets.tsv: exactly one default set is required"
        raise QpdaError(msg)
    return Registry(book, entries, tuple(groups))
