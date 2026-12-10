"""Render the public pages and each skill's Markdown reference from the part list."""

from __future__ import annotations

import re
from pathlib import Path

from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.partlist import Part, Partlist, load_partlist

SKILLS = ("qpda-review", "qpda-adversary-review")
"""Skill folders under ``skills/`` that receive the references."""

STANDARDS_DIR = "standards"
"""Folder of the vendored standards text, at the root and in each skill's references."""

STANDARD_ENTRY = re.compile(r"^\s*- \[\*\*([A-Z]+\d+\.\d+[a-z]*)\*\*\]\{#[^}]+\}")
"""Start of a standard or sub-standard in the vendored rOpenSci Markdown."""

STANDARDS_URL = "https://stats-devguide.ropensci.org/standards.html"
"""Published rOpenSci standards chapter."""

COMMENT = "<!-- Rendered from config/partlist.yaml and config/parts/ by `qpda sync`. -->"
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


def render_pages(partlist: Partlist) -> dict[str, str]:
    """Return the pages of ``docs/`` by file name: partlist.md, criteria.md, features.md."""
    return {
        "partlist.md": _parts_page(partlist),
        "criteria.md": _criteria_page(partlist),
        "features.md": _features_page(partlist),
    }


def expected_files(root: Path) -> dict[Path, bytes]:
    """Return every file ``sync`` maintains under ``root``, with its expected content."""
    partlist = load_partlist(root)
    standards = {
        path.name: path.read_bytes() for path in sorted((root / STANDARDS_DIR).glob("*.md"))
    }
    locations = _standard_locations(standards)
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
    files = {
        root / "docs" / name: text.encode("utf-8") for name, text in render_pages(partlist).items()
    }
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


def _standard_locations(standards: dict[str, bytes]) -> dict[str, str]:
    locations: dict[str, str] = {}
    for name, content in standards.items():
        for number, line in enumerate(content.decode("utf-8").splitlines(), start=1):
            if match := STANDARD_ENTRY.match(line):
                locations[match[1]] = f"{STANDARDS_DIR}/{name}#L{number}"
    return locations


def _partlist_reference(partlist: Partlist, locations: dict[str, str]) -> str:
    lines = ["# Part list", "", COMMENT, ""]
    for part in partlist.parts:
        lines += [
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
        lines.append("")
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
        f"The criteria cite the rOpenSci statistical software standards, copied from "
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


def _standard_link(code: str, labels: dict[str, str]) -> str:
    label = f"{code} · {labels[code]}" if code in labels else code
    return f"[{label}]({STANDARDS_URL}#{code.replace('.', '_')})"


def _criteria_page(partlist: Partlist) -> str:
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
        f"[rOpenSci Statistical Software Standards]({STANDARDS_URL}), the last column links "
        "to each cited standard. The other criteria are QPDA's own; the last column links to "
        f"their rationale in [QPDA standards]({QPDA_STANDARDS_PAGE}). `G` covers general "
        "standards, `EA` covers exploratory data analysis and summary statistics, and `RE` "
        "covers regression and supervised learning. Reviewers use the copy in "
        f"`{STANDARDS_DIR}/` of this repository. Candidate families are still under discussion.",
        "",
    ]
    for part in partlist.parts:
        rows = [
            [
                criterion.markdown_label()
                + (" (candidate)" if criterion.status == "candidate" else ""),
                criterion.statement,
                ", ".join(
                    _standard_link(code, partlist.standards_source.labels)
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
    ]
    for part in partlist.parts:
        lines += [f"## {part.title}", ""]
        if not part.features:
            lines += ["No feature rows yet.", ""]
        elif any(feature.prepaired_row for feature in part.features):
            rows = [[feature.label, feature.prepaired_row or ""] for feature in part.features]
            lines += _page_table(["Feature", "Row in the PrePAIReD table"], rows)
        else:
            lines += [*(f"- {feature.label}" for feature in part.features), ""]
    return "\n".join(lines)
