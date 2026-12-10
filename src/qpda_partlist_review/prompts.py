"""Rendering of a run's self-contained prompt: the task, then the skill inlined for one part.

The prompt holds everything the agent reads besides the code: the task from ``prompts/``, the
skill's ``SKILL.md``, the part's section of the part list, the text of only the standards the
part's criteria cite, and the report template. An adversary prompt adds the reviewed report,
its prompt check, the scope to check and a digest of the reviewed session.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Literal

from qpda_partlist_review.check import SESSION_FILE, check_prompt
from qpda_partlist_review.clones import SOURCE_DIR, Clone, load_clones
from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.partlist import Part, load_partlist
from qpda_partlist_review.reports import REPORT_FILE, load_review
from qpda_partlist_review.sessions import tool_calls
from qpda_partlist_review.sync import (
    STANDARDS_DIR,
    part_reference,
    read_standards,
    standard_locations,
)
from qpda_partlist_review.tools import load_tool, tool_ids

type PromptKind = Literal["review", "adversary"]
"""The two kinds of run: a part review, or an adversary review of a part review."""

PROMPTS_DIR = "prompts"
"""Folder of the task templates, relative to the repository root."""

PROMPT_FILES: dict[PromptKind, str] = {"review": "review.md", "adversary": "adversary_review.md"}
"""Task template per kind of run."""

SKILLS_DIR = "skills"
"""Folder of the skills, relative to the repository root."""

SKILL_NAMES: dict[PromptKind, str] = {"review": "qpda-review", "adversary": "qpda-adversary-review"}
"""Skill folder per kind of run."""

TEMPLATE_FILES: dict[PromptKind, str] = {
    "review": "references/report-template.md",
    "adversary": "references/adversary-template.md",
}
"""Report template per kind of run, relative to the skill folder."""

PARTLIST_REFERENCE = "references/partlist.md"
"""The skill's part list, of which the prompt holds the run's part."""


def prompt_kind(value: str) -> PromptKind:
    """Return ``value`` as a prompt kind.

    Raises:
        QpdaError: If ``value`` is neither "review" nor "adversary".
    """
    if value == "review":
        return "review"
    if value == "adversary":
        return "adversary"
    raise QpdaError(f'unknown kind {value!r}; expected "review" or "adversary"')


def components_block(clones: tuple[Clone, ...]) -> str:
    """Render the clones as the ``{components}`` placeholder, one line each.

    Returns:
        Lines ``- <name>: <repository> at <version>, commit <SHA>, in ./src/<name>`` joined by
        newlines, no trailing newline.
    """
    return "\n".join(
        f"- {clone.name}: {clone.repository} at {clone.version}, commit {clone.commit}, "
        f"in ./{SOURCE_DIR}/{clone.name}"
        for clone in clones
    )


def render_prompt(
    root: Path, kind: PromptKind, tool: str, part: str, reviewed: Path | None = None
) -> str:
    """Render the whole prompt of one run.

    The prompt depends only on the repository, the tool's clones and, for an adversary run, the
    reviewed run, so every model reviewing a tool and part gets the same text.

    Args:
        root: Repository root.
        kind: "review" or "adversary".
        tool: Tool id.
        part: Part id.
        reviewed: Adversary runs: the reviewed run's folder, with ``report.md``, ``prompt.md``
            and ``session.jsonl``; None for a review.

    Returns:
        The task, then the skill's files as ``<file>`` elements and the cited standards; for an
        adversary run also the reviewed report, its prompt check, the scope and the session digest.

    Raises:
        QpdaError: If a template, the tool entry, a clone or the reviewed run is missing or
            invalid, or the part is unknown.
    """
    if (kind == "adversary") != (reviewed is not None):
        raise QpdaError("an adversary prompt needs the reviewed run, and a review prompt none")
    template_path = root / PROMPTS_DIR / PROMPT_FILES[kind]
    if not template_path.is_file():
        raise QpdaError(f"{template_path}: file not found")
    part_spec = load_partlist(root).part(part)
    clones = load_clones(root, tool, load_tool(root, tool).components_for(part))
    task = (
        template_path.read_text(encoding="utf-8")
        .replace("{tool}", tool)
        .replace("{part}", part)
        .replace("{components}", components_block(clones))
    )
    skill = root / SKILLS_DIR / SKILL_NAMES[kind]
    standards = read_standards(root)
    locations = standard_locations(standards)
    blocks = [
        task.strip(),
        _file("SKILL.md", _without_front_matter(_read(skill / "SKILL.md"))),
        _file(PARTLIST_REFERENCE, part_reference(part_spec, locations), f' part="{part}"'),
        *_standards(part_spec, standards, locations),
        _file(TEMPLATE_FILES[kind], _read(skill / TEMPLATE_FILES[kind])),
    ]
    if reviewed is not None:
        blocks += _reviewed_run(root, tool, part, reviewed)
    return "\n\n".join(blocks) + "\n"


def write_prompts(root: Path, folder: Path) -> list[Path]:
    """Write the review prompt of every tool and part in the comparison to ``<folder>/<tool>/<part>.md``.

    Parts a tool entry excludes are left out. The prompts can be read before a review grid; the
    runner renders the same text at the start of each run.

    Returns:
        The files written.

    Raises:
        QpdaError: As :func:`render_prompt`, for example if a tool has no clones yet.
    """
    written: list[Path] = []
    parts = load_partlist(root).part_ids()
    for tool in tool_ids(root):
        entry = load_tool(root, tool)
        for part in (part for part in parts if entry.includes_in_comparison(part)):
            path = folder / tool / f"{part}.md"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(render_prompt(root, "review", tool, part), encoding="utf-8")
            written.append(path)
    return written


def _read(path: Path) -> str:
    if not path.is_file():
        raise QpdaError(f"{path}: file not found")
    return path.read_text(encoding="utf-8")


def _file(path: str, content: str, attributes: str = "") -> str:
    return f'<file path="{path}"{attributes}>\n{content.strip()}\n</file>'


def _without_front_matter(content: str) -> str:
    if not content.startswith("---\n"):
        return content
    end = content.index("\n---\n", 4)
    return content[end + len("\n---\n") :]


def _standards(part: Part, standards: dict[str, bytes], locations: dict[str, str]) -> list[str]:
    """Return one ``<standard>`` element per cited item, each top-level item once.

    A cited sub-item, such as G2.14a, comes with its whole top-level item, so that its
    context is kept; further codes cited from the same item are named in ``cited``.
    """
    cited = list(dict.fromkeys(code for criterion in part.criteria for code in criterion.standards))
    items: dict[tuple[str, int], list[str]] = {}
    for code in cited:
        name, line = locations[code].removeprefix(f"{STANDARDS_DIR}/").split("#L")
        lines = standards[name].decode("utf-8").splitlines()
        start = _top_level_item(lines, int(line) - 1)
        items.setdefault((name, start), []).append(code)
    blocks: list[str] = []
    for (name, start), codes in items.items():
        lines = standards[name].decode("utf-8").splitlines()
        source = f"{STANDARDS_DIR}/{name}#L{start + 1}"
        text = "\n".join(_item(lines, start))
        blocks.append(
            f'<standard cited="{", ".join(codes)}" source="{source}">\n{text}\n</standard>'
        )
    return blocks


def _indent(line: str) -> int:
    return len(line) - len(line.lstrip())


def _top_level_item(lines: list[str], index: int) -> int:
    while not lines[index].startswith("- "):
        index -= 1
    return index


def _item(lines: list[str], start: int) -> list[str]:
    """Return a list item with its continuation lines and sub-items."""
    indent = _indent(lines[start])
    end = start + 1
    while end < len(lines):
        if lines[end].strip():
            if _indent(lines[end]) <= indent:
                break
        else:
            following = next((line for line in lines[end + 1 :] if line.strip()), "")
            if _indent(following) <= indent:
                break
        end += 1
    return lines[start:end]


def _reviewed_run(root: Path, tool: str, part: str, reviewed: Path) -> list[str]:
    report = reviewed / REPORT_FILE
    review = load_review(report, load_partlist(root))
    if (review.tool, review.part) != (tool, part):
        raise QpdaError(f"{report}: reviews {review.tool}/{review.part}, not {tool}/{part}")
    scope = {
        "reviewed_report": {"harness": review.harness, "model": review.model},
        "criterion_ids": [verdict.criterion for verdict in review.verdicts],
        "feature_labels": sorted(review.feature_labels_to_check()),
    }
    calls = tool_calls(reviewed / SESSION_FILE)
    return [
        f"<reviewed-report>\n{report.read_text(encoding='utf-8').strip()}\n</reviewed-report>",
        f"<prompt-check>\n{check_prompt(reviewed).summary().strip()}\n</prompt-check>",
        f"<scope>\n{json.dumps(scope, ensure_ascii=False, indent=2)}\n</scope>",
        f'<session-digest calls="{len(calls)}">\n' + "\n".join(calls) + "\n</session-digest>",
    ]
