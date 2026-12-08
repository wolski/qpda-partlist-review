"""Rendering of ``partlist.yaml`` for two readers: pages in ``docs/`` and skill references.

The pages in ``docs/`` are written for people and published on the site. The references in
each skill are compact lists for the reviewing agent. Each skill gets its own copy because
skills must not read each other's files.
"""

from __future__ import annotations

from pathlib import Path, PurePosixPath

from qpda_partlist_review.partlist import PARTLIST_FILE, Part, Partlist, load_partlist

SKILLS = ("qpda-review", "qpda-adversary-review")
"""Skill folders under ``skills/`` that receive the references."""

STANDARDS_DIR = "standards"
"""Folder of the vendored standards text, at the root and in each skill's references."""

NOTE = "Rendered from `partlist.yaml` by `qpda sync`; edit `partlist.yaml`, not this file."
"""First paragraph of every rendered document."""


COMMENT = "<!-- Rendered from partlist.yaml by `qpda sync`; edit partlist.yaml, not this file. -->"
"""Maintainer note of every rendered page; not shown on the site."""

FAMILIES = {
    "STD": "rOpenSci statistical software standards",
    "UNB": "Unbiasedness: whether group labels are used before testing, and how the tool "
    "accounts for it",
    "PRV": "Provenance: what the output records about each value and each processing step",
    "REP": "Reproducibility: whether a run can be repeated from what the tool records",
    "UNC": "Uncertainty reporting: whether estimates come with their uncertainty",
}
"""What each criterion family judges, by the family's code in the criterion ids."""


def render_references(partlist: Partlist) -> dict[str, str]:
    """Return the skill references by file name: partlist.md, criteria.md, features.md."""
    return {
        "partlist.md": _partlist_doc(partlist),
        "criteria.md": _criteria_doc(partlist),
        "features.md": _features_doc(partlist),
    }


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
    docs = {name: text.encode("utf-8") for name, text in render_references(partlist).items()}
    standards = {
        path.name: path.read_bytes() for path in sorted((root / STANDARDS_DIR).glob("*.md"))
    }
    files = {
        root / "docs" / name: text.encode("utf-8") for name, text in render_pages(partlist).items()
    }
    for skill in SKILLS:
        references = root / "skills" / skill / "references"
        files[references / PARTLIST_FILE] = (root / PARTLIST_FILE).read_bytes()
        files.update({references / name: content for name, content in docs.items()})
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


def _partlist_doc(partlist: Partlist) -> str:
    source = partlist.standards_source
    lines = [
        "# Parts",
        "",
        NOTE,
        "",
        "- criteria per part: criteria.md",
        "- feature rows per part: features.md",
        f"- standards: rOpenSci statistical standards, {source.repository} at `{source.commit}`, "
        f"{source.licence}",
        "",
    ]
    for part in partlist.parts:
        lines += [
            f"## {part.title}",
            "",
            f"- id: `{part.id}`",
            f"- covers: {part.covers}",
            f"- criteria: {', '.join(part.criterion_ids())}",
            f"- features: {len(part.features)}",
        ]
        if part.prepaired_rows:
            lines.append(f"- PrePAIReD rows: {'; '.join(part.prepaired_rows)}")
        lines.append("")
    return "\n".join(lines)


def _criteria_doc(partlist: Partlist) -> str:
    standards = ", ".join(
        f"{STANDARDS_DIR}/{PurePosixPath(name).stem}.md" for name in partlist.standards_source.files
    )
    lines = [
        "# Criteria",
        "",
        NOTE,
        "",
        '- verdict per criterion: "✓", "✗" or "not claimed"',
        "- status: agreed, or candidate (family not yet confirmed)",
        f"- standards: rOpenSci codes, defined in {standards}",
        "",
    ]
    for part in partlist.parts:
        lines += [f"## {part.title}", "", *_criteria_bullets(part), ""]
    return "\n".join(lines)


def _criteria_bullets(part: Part) -> list[str]:
    return [
        f"- {criterion.id} ({criterion.family}, {criterion.status}): {criterion.statement} "
        f"Standards: {', '.join(criterion.standards) or 'none'}."
        for criterion in part.criteria
    ]


def _features_doc(partlist: Partlist) -> str:
    lines = [
        "# Features",
        "",
        NOTE,
        "",
        "- the form each review fills for its part: found, with the implementation and a pinned "
        'link, or "not found"; features carry no verdict',
        "- a feature found without a row is proposed as a new row; once merged, it joins the form "
        "for every tool",
        "- PrePAIReD row: the matching row of the PrePAIReD comparison table",
        "",
    ]
    for part in partlist.parts:
        lines += [f"## {part.title}", ""]
        for feature in part.features:
            row = f"; PrePAIReD row: {feature.prepaired_row}" if feature.prepaired_row else ""
            lines.append(f"- {feature.label}{row}")
        if not part.features:
            lines.append("- none")
        lines.append("")
    return "\n".join(lines)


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
        "A tool is reviewed one part at a time. Each part has its own criteria and feature rows, "
        "so a library that only normalises is judged on normalisation, and a part it does not "
        'offer comes back as "not claimed".',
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
        "# Criteria",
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
        "Standards codes such as G2.13 are defined in the "
        "[rOpenSci statistical software standards](https://stats-devguide.ropensci.org/standards.html); "
        f"the reviewers read the copy in `{STANDARDS_DIR}/` of the repository. Candidate families "
        "are still under discussion.",
        "",
    ]
    for part in partlist.parts:
        rows = [
            [
                criterion.id + (" (candidate)" if criterion.status == "candidate" else ""),
                criterion.statement,
                ", ".join(criterion.standards),
            ]
            for criterion in part.criteria
        ]
        lines += [
            f"## {part.title}",
            "",
            *_page_table(["Criterion", "Met when", "Standards"], rows),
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
