"""Rendering of ``docs/`` from ``partlist.yaml``, and copies into each skill's references.

Each skill gets its own copy because skills must not read each other's files.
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


def render_docs(partlist: Partlist) -> dict[str, str]:
    """Return the rendered documents by file name: partlist.md, criteria.md, features.md."""
    return {
        "partlist.md": _partlist_doc(partlist),
        "criteria.md": _criteria_doc(partlist),
        "features.md": _features_doc(partlist),
    }


def expected_files(root: Path) -> dict[Path, bytes]:
    """Return every file ``sync`` maintains under ``root``, with its expected content."""
    docs = {name: text.encode("utf-8") for name, text in render_docs(load_partlist(root)).items()}
    standards = {
        path.name: path.read_bytes() for path in sorted((root / STANDARDS_DIR).glob("*.md"))
    }
    files = {root / "docs" / name: content for name, content in docs.items()}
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
