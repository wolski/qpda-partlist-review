"""Render the standards guide pages and each skill's Markdown reference from the part list."""

from __future__ import annotations

import re
from pathlib import Path

from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.partlist import (
    Family,
    Part,
    Partlist,
    Standard,
    StandardsSource,
    load_partlist,
)

SKILLS = ("qpda-review", "qpda-adversary-review")
"""Skill folders under ``skills/`` that receive the references."""

STANDARDS_DIR = "standards"
"""Folder of the vendored standards text, at the root and in each skill's references."""

STANDARD_ENTRY = re.compile(r"^\s*- \[\*\*([A-Z]+\d+\.\d+[a-z]*)\*\*\]\{#[^}]+\}")
"""Start of a standard or sub-standard in the vendored rOpenSci Markdown."""

STANDARDS_URL = "https://stats-devguide.ropensci.org/standards.html"
"""Published rOpenSci standards chapter."""

STANDARDS_CITATION = (
    "by Mark Padgham, Noam Ross et al. "
    "([doi:10.5281/zenodo.5556755](https://doi.org/10.5281/zenodo.5556755))"
)
"""Authors and Zenodo DOI of the rOpenSci Statistical Software Peer Review book."""

STANDARD_ANCHOR = re.compile(r"\[\*\*([A-Z]+\d+\.\d+[a-z]*)\*\*\]\{#([^}]+)\}")
"""A standard's code with its anchor, as the vendored rOpenSci Markdown writes it."""

HEADING_ID = re.compile(r"^(#+ .*?)\s*\{#[^}]+\}[ \t]*$", re.MULTILINE)
"""A bookdown heading id, which the guides' site would show as text."""

CHAPTER_LINKS = {
    "#general-standards": "ropensci-general.md",
    "#pkgdev": "https://stats-devguide.ropensci.org/pkgdev.html",
}
"""Links from the vendored chapters to other chapters of the rOpenSci book."""

COMMENT = (
    "<!-- Rendered from config/parts.tsv, config/part_standards.tsv, config/standards.tsv, "
    "config/families.tsv, config/features.tsv and config/feature_terms.tsv by `qpda sync`. -->"
)
"""Maintainer note for generated Markdown."""


def standards_page_name(file_name: str) -> str:
    """Return the guide page of a vendored chapter, e.g. ``general.md`` → ``ropensci-general.md``."""
    return f"ropensci-{Path(file_name).stem}.md"


def standard_anchors(standards: dict[str, bytes]) -> dict[str, str]:
    """Return each standard's guide page and anchor, e.g. ``G2.0`` → ``ropensci-general.md#G2_0``."""
    return {
        match[1]: f"{standards_page_name(name)}#{match[2]}"
        for name, content in standards.items()
        for match in STANDARD_ANCHOR.finditer(content.decode("utf-8"))
    }


def read_standards(root: Path) -> dict[str, bytes]:
    """Return the vendored rOpenSci chapters by file name."""
    return {path.name: path.read_bytes() for path in sorted((root / STANDARDS_DIR).glob("*.md"))}


def standards_page(name: str, content: bytes, source: StandardsSource) -> str:
    """Return a vendored rOpenSci chapter as a guide page.

    The page names the pinned commit and links the published chapter. Each standard gets an
    anchor, bookdown heading ids are dropped, and links to other chapters
    of the rOpenSci book lead to the copy or to the published book.
    """
    text = content.decode("utf-8").removeprefix("<!-- Edit the .Rmd not the .md file -->\n")
    text = STANDARD_ANCHOR.sub(r'<a id="\2"></a>**\1**', text)
    text = HEADING_ID.sub(r"\1", text).lstrip("\n").replace("## ", "# ", 1)
    for target, link in CHAPTER_LINKS.items():
        text = text.replace(f"]({target})", f"]({link})")
    stem = Path(name).stem
    note = (
        f"Copy of the [rOpenSci Statistical Software Standards]({STANDARDS_URL}) "
        f"{STANDARDS_CITATION}, at commit "
        f"[`{source.commit[:7]}`]({source.repository}/blob/{source.commit}/standards/{stem}.Rmd)"
        f" ({source.licence}). QPDA reviewers read this text; the published chapter may have "
        "changed since."
    )
    title, _, body = text.partition("\n")
    return "\n".join(
        [
            f"<!-- Rendered from {STANDARDS_DIR}/{name} by `qpda sync`. -->",
            "",
            title,
            "",
            note,
            body,
        ]
    )


def expected_files(root: Path) -> dict[Path, bytes]:
    """Return every file ``sync`` maintains under ``root``, with its expected content."""
    partlist = load_partlist(root)
    standards = read_standards(root)
    locations = standard_locations(standards)
    wrong = [
        f"{standard.code} at {standard.location} (found at {locations.get(standard.code)})"
        for standard in partlist.standards
        if standard.is_ropensci() and locations.get(standard.code) != standard.location
    ]
    if wrong:
        raise QpdaError(
            f"config/standards.tsv: location does not hold the standard in {STANDARDS_DIR}/: "
            + ", ".join(wrong)
        )
    reference = _partlist_reference(partlist).encode("utf-8")
    files: dict[Path, bytes] = {}
    for name, content in standards.items():
        page = standards_page(name, content, partlist.standards_source)
        files[root / "docs" / standards_page_name(name)] = page.encode("utf-8")
    for skill in SKILLS:
        references = root / "skills" / skill / "references"
        files[references / "partlist.md"] = reference
        files.update({references / STANDARDS_DIR / name: data for name, data in standards.items()})
    return files


def sync(root: Path, check: bool = False) -> list[Path]:
    """Bring the rendered documents and the skill references in line with their sources.

    Args:
        root: Repository root.
        check: If true, change nothing and only report the files that differ.

    Returns:
        The files that differ from their source (written, or to be written, or removed: a
        standards copy without a source), sorted.
    """
    expected = expected_files(root)
    stale = [
        path
        for skill in SKILLS
        for path in (root / "skills" / skill / "references" / STANDARDS_DIR).glob("*")
        if path.is_file() and path not in expected
    ]
    drift = [
        path
        for path, content in expected.items()
        if not path.is_file() or path.read_bytes() != content
    ]
    if not check:
        for path in drift:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(expected[path])
        for path in stale:
            path.unlink()
    return sorted(drift + stale)


def standard_locations(standards: dict[str, bytes]) -> dict[str, str]:
    """Return each standard's file and line, e.g. ``G2.0`` → ``standards/general.md#L180``."""
    locations: dict[str, str] = {}
    for name, content in standards.items():
        for number, line in enumerate(content.decode("utf-8").splitlines(), start=1):
            if match := STANDARD_ENTRY.match(line):
                locations[match[1]] = f"{STANDARDS_DIR}/{name}#L{number}"
    return locations


def _partlist_reference(partlist: Partlist) -> str:
    lines = ["# Part list", "", COMMENT, ""]
    for part in partlist.parts:
        lines += [part_reference(part, partlist.families), ""]
    return "\n".join(lines)


def part_reference(part: Part, families: tuple[Family, ...]) -> str:
    """Return one part's section of the skills' part list: scope, standards and feature rows.

    Args:
        part: The part.
        families: The families of QPDA's own standards, for their titles and status.
    """
    lines = [
        f"## {part.title}",
        "",
        f"- id: `{part.id}`",
        f"- covers: {part.covers}",
        "",
        "### Standards",
        "",
        *(_standard_line(standard, families) for standard in part.standards),
        "",
        "### Feature rows",
        "",
    ]
    for feature in part.features:
        lines.append(f"- {feature.label}")
        if feature.description:
            lines.append(f"    - Scope. {feature.description}")
        if feature.psi_terms:
            terms = ", ".join(
                f"{ref.term.label} ({ref.relation}, {ref.snapshot}/{ref.term.id})"
                for ref in feature.psi_terms
            )
            lines.append(f"    - PSI draft terms. {terms}")
    if not part.features:
        lines.append("No feature rows.")
    return "\n".join(lines)


def _standard_line(standard: Standard, families: tuple[Family, ...]) -> str:
    """Return one standard of a part: an rOpenSci one by its location, a QPDA one in full."""
    if standard.is_ropensci():
        return f"- `{standard.code}` {standard.label}: rOpenSci, [{standard.location}]({standard.location})."
    family = next(item for item in families if item.code == standard.family)
    status = ", candidate" if family.status == "candidate" else ""
    line = (
        f"- `{standard.code}` {standard.label}: QPDA, {family.title}{status}. "
        f"Met when: {standard.statement} Why: {standard.why} Typical N: {standard.typical_fail}"
    )
    if standard.references:
        line += f" References: {'; '.join(standard.references)}."
    return line
