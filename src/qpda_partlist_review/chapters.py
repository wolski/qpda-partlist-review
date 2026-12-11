"""Reading a chapter document: its heading and intro, its sections and their standards.

A chapter document is laid out as rOpenSci's standards chapters are: one ``##`` heading with
the chapter's intro, then one ``###`` heading per section, each with the section's intro, any
``####`` subsections and its standards. Lines inside code fences are text, never headings.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

from qpda_partlist_review.errors import QpdaError

STANDARD_ENTRY = re.compile(r"^\s*- \[\*\*([A-Z][A-Z0-9.-]*[a-z]*)\*\*\]\{#[^}]+\}")
"""Start of a standard or sub-standard, e.g. ``- [**G2.3a**]{#G2_3a}``."""

HEADING = re.compile(r"^(#{2,3}) (.*?)[ \t]*(?:\{#[^}]*\})?[ \t]*$")
"""A chapter (``##``) or section (``###``) heading, with an optional bookdown id."""

READER_ONLY_LINE = re.compile(r"^\s*(?:- )?References:")
"""A line for human readers only, such as a standard's references; prompts leave it out."""

ORIGINAL_LINK = re.compile(r" \(\[original\]\([^)]*\)\)")
"""The link from a reworded standard to its original wording; prompts leave it out."""


@dataclass(frozen=True)
class SectionText:
    """One section of a chapter document; lines ``line`` to ``end - 1``, counted from 1."""

    title: str
    line: int
    end: int


@dataclass(frozen=True)
class EntryText:
    """One standard's entry: its code, its line and the index of its section."""

    code: str
    line: int
    section: int


@dataclass(frozen=True)
class ChapterText:
    """A chapter document, split into its intro and its sections."""

    path: str
    lines: tuple[str, ...]
    title: str
    line: int
    sections: tuple[SectionText, ...]
    entries: tuple[EntryText, ...]

    def intro(self) -> str:
        """Return the chapter heading and intro, without reader-only lines."""
        end = self.sections[0].line if self.sections else len(self.lines) + 1
        return _prompt_text(self.lines[self.line - 1 : end - 1])

    def section(self, index: int) -> str:
        """Return section ``index``, heading included, without reader-only lines."""
        section = self.sections[index]
        return _prompt_text(self.lines[section.line - 1 : section.end - 1])


def read_chapter(root: Path, path: str) -> ChapterText:
    """Read the chapter document ``path``, relative to ``root``.

    Raises:
        QpdaError: If the file is missing, has no or several ``##`` headings, or has a
            standard outside any section.
    """
    file = root / path
    if not file.is_file():
        raise QpdaError(f"{file}: file not found")
    lines = tuple(file.read_text(encoding="utf-8").splitlines())
    chapter: tuple[str, int] | None = None
    starts: list[tuple[str, int]] = []
    entries: list[EntryText] = []
    for number, line in _outside_fences(lines):
        if heading := HEADING.match(line):
            if heading[1] == "###":
                starts.append((heading[2], number))
            elif chapter is not None:
                raise QpdaError(f"{path}:{number}: a second chapter heading")
            else:
                chapter = (heading[2], number)
        elif entry := STANDARD_ENTRY.match(line):
            if not starts:
                raise QpdaError(f"{path}:{number}: standard {entry[1]} outside any section")
            entries.append(EntryText(entry[1], number, len(starts) - 1))
    if chapter is None:
        raise QpdaError(f"{path}: no chapter heading (##)")
    ends = [line for _, line in starts[1:]] + [len(lines) + 1]
    sections = tuple(
        SectionText(title, line, end) for (title, line), end in zip(starts, ends, strict=True)
    )
    return ChapterText(path, lines, chapter[0], chapter[1], sections, tuple(entries))


def _outside_fences(lines: tuple[str, ...]) -> list[tuple[int, str]]:
    """Return the numbered lines that are not in a code fence or a fence marker."""
    kept: list[tuple[int, str]] = []
    fence = False
    for number, line in enumerate(lines, start=1):
        if line.startswith("```"):
            fence = not fence
        elif not fence:
            kept.append((number, line))
    return kept


def _prompt_text(lines: tuple[str, ...]) -> str:
    kept = [ORIGINAL_LINK.sub("", line) for line in lines if not READER_ONLY_LINE.match(line)]
    return "\n".join(kept).strip("\n")
