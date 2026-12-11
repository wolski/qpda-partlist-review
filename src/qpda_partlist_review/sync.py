"""Render the public pages and each skill's Markdown reference from the part list."""

from __future__ import annotations

import re
from pathlib import Path

from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.partlist import Feature, Part, Partlist, StandardsSource, load_partlist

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
    "<!-- Rendered from config/partlist.yaml, config/parts/ and config/features.tsv "
    "by `qpda sync`. -->"
)
"""Maintainer note for generated Markdown."""

FAMILIES = {
    "STD": "rOpenSci statistical software standards",
    "UNB": "Unbiasedness: whether group labels are used before testing, and how the tool "
    "accounts for it",
    "PRV": "Provenance: what the output records about each value and each processing step",
    "REP": "Reproducibility: whether a run can be repeated from what the tool records",
    "UNC": "Uncertainty reporting: whether estimates come with their uncertainty",
}
"""What each criterion family judges, by the family's code in the criterion ids."""


def render_pages(partlist: Partlist, anchors: dict[str, str]) -> dict[str, str]:
    """Return the pages of ``docs/`` by file name: partlist.md, criteria.md, features.md.

    Args:
        partlist: The part list.
        anchors: Each standard's page and anchor in the guides, see :func:`standard_anchors`.
    """
    return {
        "partlist.md": _parts_page(partlist),
        "criteria.md": _criteria_page(partlist, anchors),
        "features.md": _features_page(partlist),
    }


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
    anchor the criteria link to, bookdown heading ids are dropped, and links to other chapters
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
    cited_codes = {
        code
        for part in partlist.parts
        for criterion in part.criteria
        for code in criterion.standards
    }
    missing = sorted(cited_codes - locations.keys())
    if missing:
        raise QpdaError(f"rOpenSci standards missing from {STANDARDS_DIR}/: {', '.join(missing)}")
    reference = _partlist_reference(partlist, locations).encode("utf-8")
    pages = render_pages(partlist, standard_anchors(standards))
    files = {root / "docs" / name: text.encode("utf-8") for name, text in pages.items()}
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


def _partlist_reference(partlist: Partlist, locations: dict[str, str]) -> str:
    lines = ["# Part list", "", COMMENT, ""]
    for part in partlist.parts:
        lines += [part_reference(part, locations), ""]
    return "\n".join(lines)


def part_reference(part: Part, locations: dict[str, str]) -> str:
    """Return one part's section of the skills' part list: scope, criteria and feature rows.

    Args:
        part: The part.
        locations: Each standard's file and line, see :func:`standard_locations`.
    """
    lines = [
        f"## {part.title}",
        "",
        f"- id: `{part.id}`",
        f"- covers: {part.covers}",
        "",
        "### Criteria",
        "",
        *_criteria_bullets(part, locations),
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


def _criteria_bullets(part: Part, locations: dict[str, str]) -> list[str]:
    return [
        f"- {criterion.markdown_label()} ({criterion.family}, {criterion.status}): "
        f"{criterion.statement} "
        f"Standards: {', '.join(f'[{code}]({locations[code]})' for code in criterion.standards) or 'none'}."
        for criterion in part.criteria
    ]


def anchor(title: str) -> str:
    """Return the anchor of a heading, e.g. "Missing values" -> "missing-values"."""
    return "".join(c if c.isalnum() else "-" for c in title.lower()).strip("-")


def _row(cells: list[str]) -> str:
    return "| " + " | ".join(cell.replace("|", "\\|") for cell in cells) + " |"


def _page_table(header: list[str], rows: list[list[str]]) -> list[str]:
    return [_row(header), _row(["---"] * len(header)), *(_row(row) for row in rows), ""]


def _parts_page(partlist: Partlist) -> str:
    source = partlist.standards_source
    rows = [
        [
            f"{part.title} (`{part.id}`)",
            part.covers,
            f"[{len(part.criteria)}](criteria.md#{anchor(part.title)})",
            f"[{len(part.features)}](features.md#{anchor(part.title)})",
        ]
        for part in partlist.parts
    ]
    lines = [
        "# Parts",
        "",
        COMMENT,
        "",
        "A tool is reviewed one part at a time. Each part has its own criteria and feature rows. "
        "A [tool entry](tool-entry.md) can exclude an entire part from the comparison. "
        'Within a reviewed part, a criterion can receive a "not claimed" verdict.',
        "",
        *_page_table(["Part", "What it covers", "Criteria", "Feature rows"], rows),
        f"The criteria cite the rOpenSci statistical software standards {STANDARDS_CITATION}, "
        "copied from "
        f"[{source.repository.removeprefix('https://github.com/')}]({source.repository}) at commit "
        f"`{source.commit[:7]}` ({source.licence}).",
        "",
    ]
    mapped = [part for part in partlist.parts if part.prepaired_rows]
    if mapped:
        lines += [
            "## Rows of the PrePAIReD table",
            "",
            "Where the rows of the hand-ticked table discussed in the "
            "[negative example](negative_example.md) fall in this part list.",
            "",
            *_page_table(
                ["Part", "PrePAIReD rows"],
                [[part.title, "; ".join(part.prepaired_rows)] for part in mapped],
            ),
        ]
    return "\n".join(lines)


QPDA_STANDARDS_PAGE = "qpda-standards.md"
"""Guide page with the rationale of each criterion that cites no rOpenSci standard."""


def _standard_link(code: str, labels: dict[str, str], anchors: dict[str, str]) -> str:
    label = f"{code} · {labels[code]}" if code in labels else code
    return f"[{label}]({anchors[code]})"


def _criteria_page(partlist: Partlist, anchors: dict[str, str]) -> str:
    used = {criterion.family for part in partlist.parts for criterion in part.criteria}
    candidates = {
        criterion.family
        for part in partlist.parts
        for criterion in part.criteria
        if criterion.status == "candidate"
    }
    families = [
        [code, text + (" (candidate)" if code in candidates else "")]
        for code, text in FAMILIES.items()
        if code in used
    ]
    lines = [
        "# QPDA review criteria",
        "",
        COMMENT,
        "",
        'A review gives each criterion one verdict: ✓ met, ✗ not met, or "not claimed" when the '
        "tool does not offer what the criterion is about. A criterion that is half met gets ✗, "
        "and the reason says which half.",
        "",
        "The middle of a criterion id names its family:",
        "",
        *_page_table(["Family", "What it judges"], families),
        "QPDA defines the criteria reviewers score. Where a criterion draws on the "
        f"[rOpenSci Statistical Software Standards]({STANDARDS_URL}) {STANDARDS_CITATION}, "
        "the last column links "
        "to each cited standard in the pinned copy the reviewers read: "
        "[general](ropensci-general.md) (`G`), "
        "[exploratory data analysis and summary statistics](ropensci-eda.md) (`EA`) and "
        "[regression and supervised learning](ropensci-regression.md) (`RE`). The other "
        "criteria are QPDA's own; the last column links to their rationale in "
        f"[QPDA standards]({QPDA_STANDARDS_PAGE}). Candidate families are still under "
        "discussion.",
        "",
    ]
    for part in partlist.parts:
        rows = [
            [
                criterion.markdown_label()
                + (" (candidate)" if criterion.status == "candidate" else ""),
                criterion.statement,
                ", ".join(
                    _standard_link(code, partlist.standards_source.labels, anchors)
                    for code in criterion.standards
                )
                or f"[QPDA standard]({QPDA_STANDARDS_PAGE}#{criterion.id.lower()})",
            ]
            for criterion in part.criteria
        ]
        lines += [
            f"## {part.title}",
            "",
            *_page_table(
                ["QPDA review criterion", "Met when", "Standard"],
                rows,
            ),
        ]
    return "\n".join(lines)


def _features_page(partlist: Partlist) -> str:
    lines = [
        "# Features",
        "",
        COMMENT,
        "",
        "Feature rows record what a tool offers. They carry no verdict: a tool is not marked "
        "down for lacking a method. A review answers each row of its part:",
        "",
        "- found, with the function or option, a link to the code and a link to the tool's own "
        "documentation of it",
        "- not found",
        "- unclear, with the reason, for example code that no documentation describes",
        "",
        "A method without a row is proposed by the review as a new row. Once it is merged into "
        "the part list, it is part of the form for every tool.",
        "",
        "Many common methods are disputed or unsafe for the test that follows. A row's class "
        "marks the method, not the tool, and its caution says why:",
        "",
        "- standard (no mark): established, valid under its usual assumptions",
        "- disputed: widely used, but valid only under assumptions that often fail or are debated",
        "- unsafe: breaks the test's error control unless the tool accounts for it",
        "",
    ]
    for part in partlist.parts:
        lines += [f"## {part.title}", ""]
        if not part.features:
            lines += ["No feature rows yet.", ""]
            continue
        header = ["Feature"]
        cells = [[feature.label] for feature in part.features]
        if any(feature.feature_class != "standard" for feature in part.features):
            header += ["Class", "Caution"]
            for row, feature in zip(cells, part.features, strict=True):
                row += [_feature_class(feature), _caution(feature)]
        if any(feature.prepaired_row for feature in part.features):
            header.append("Row in the PrePAIReD table")
            for row, feature in zip(cells, part.features, strict=True):
                row.append(feature.prepaired_row or "")
        if len(header) == 1:
            lines += [*(f"- {feature.label}" for feature in part.features), ""]
        else:
            lines += _page_table(header, cells)
    return "\n".join(lines)


def _feature_class(feature: Feature) -> str:
    return "" if feature.feature_class == "standard" else feature.feature_class


def _caution(feature: Feature) -> str:
    references = [f"[{doi}](https://doi.org/{doi})" for doi in feature.references]
    return " ".join([feature.caution or "", *references]).strip()
