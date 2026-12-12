"""Rendering of a review's self-contained prompt: the task, then the skill inlined for one run.

The prompt holds everything the agent reads besides the code: the task from ``prompts/``, the
skill's ``SKILL.md``, the run's block of the runs reference, the chapter's intro and the full
text of each of the run's sections, and the report template. An adversary prompt adds the
reviewed report, its prompt check, the scope to check and a digest of the reviewed session.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Literal

from qpda_partlist_review.chapters import read_chapter
from qpda_partlist_review.check import SESSION_FILE, check_prompt
from qpda_partlist_review.clones import SOURCE_DIR, Clone, load_clones
from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.partlist import Run, load_partlist
from qpda_partlist_review.reports import REPORT_FILE, load_review
from qpda_partlist_review.sessions import tool_calls
from qpda_partlist_review.sync import RUNS_REFERENCE, run_reference
from qpda_partlist_review.tools import load_tool, tool_ids

type PromptKind = Literal["review", "adversary"]
"""The two kinds of review: a review of a run, or an adversary review of such a review."""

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

RUNS_REFERENCE_PATH = f"references/{RUNS_REFERENCE}"
"""The skill's list of runs, of which the prompt holds the reviewed run's block."""

SKILL_BLOCK = '<file path="SKILL.md">'
"""Start of the block after the task: the skill, then the run's references and standards."""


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


def split_prompt(text: str) -> tuple[str, str]:
    """Split a rendered prompt into its task and the rest, so that ``f"{task}\n\n{rest}"`` is it.

    The task names the tool and its components; the rest, from the skill's ``SKILL.md`` on,
    depends only on the run and on the repository's skill and standards.

    Raises:
        QpdaError: If the prompt has no ``SKILL.md`` block after its task.
    """
    task, separator, rest = text.partition(f"\n\n{SKILL_BLOCK}")
    if not separator:
        raise QpdaError(f"the prompt has no {SKILL_BLOCK} block after its task")
    return task, SKILL_BLOCK + rest


def render_prompt(
    root: Path, kind: PromptKind, tool: str, run: str, reviewed: Path | None = None
) -> str:
    """Render the whole prompt of one review.

    The prompt depends only on the repository, the tool's clones and, for an adversary review,
    the reviewed one, so every model reviewing a tool and run gets the same text.

    Args:
        root: Repository root.
        kind: "review" or "adversary".
        tool: Tool id.
        run: Run id.
        reviewed: Adversary reviews: the reviewed review's folder, with ``report.md``,
            ``prompt.md`` and ``session.jsonl``; None for a review.

    Returns:
        The task, the skill's files as ``<file>`` elements, the chapter's intro as a
        ``<chapter>`` element and each of the run's sections as a ``<section>`` element; for an
        adversary review also the reviewed report, its prompt check, the scope and the session
        digest.

    Raises:
        QpdaError: If a template, the tool entry, a clone or the reviewed review is missing or
            invalid, or the run is unknown.
    """
    if (kind == "adversary") != (reviewed is not None):
        raise QpdaError("an adversary prompt needs the reviewed run, and a review prompt none")
    template_path = root / PROMPTS_DIR / PROMPT_FILES[kind]
    if not template_path.is_file():
        raise QpdaError(f"{template_path}: file not found")
    run_spec = load_partlist(root).run(run)
    clones = load_clones(root, tool, load_tool(root, tool).components_for(run_spec))
    task = (
        template_path.read_text(encoding="utf-8")
        .replace("{tool}", tool)
        .replace("{run}", run)
        .replace("{components}", components_block(clones))
    )
    skill = root / SKILLS_DIR / SKILL_NAMES[kind]
    blocks = [
        task.strip(),
        _file("SKILL.md", _without_front_matter(_read(skill / "SKILL.md"))),
        _file(RUNS_REFERENCE_PATH, run_reference(run_spec), f' run="{run}"'),
        *_chapter_blocks(root, run_spec),
        _file(TEMPLATE_FILES[kind], _read(skill / TEMPLATE_FILES[kind])),
    ]
    if reviewed is not None:
        blocks += _reviewed_run(root, tool, run, reviewed)
    return "\n\n".join(blocks) + "\n"


def write_prompts(root: Path, folder: Path) -> list[Path]:
    """Write the review prompt of every tool and run to ``<folder>/<tool>/<run>.md``.

    Each tool gets the runs of its chapters. The prompts can be read before a review grid; the
    runner renders the same text at the start of each review.

    Returns:
        The files written.

    Raises:
        QpdaError: As :func:`render_prompt`, for example if a tool has no clones yet.
    """
    written: list[Path] = []
    partlist = load_partlist(root)
    for tool in tool_ids(root):
        for run in load_tool(root, tool).runs(partlist):
            path = folder / tool / f"{run.id}.md"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(render_prompt(root, "review", tool, run.id), encoding="utf-8")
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


def _chapter_blocks(root: Path, run: Run) -> list[str]:
    """Return the chapter's intro and the full text of each of the run's sections."""
    text = read_chapter(root, run.chapter.path())
    blocks = [
        f'<chapter id="{run.chapter.id}" source="{run.chapter.location}">\n'
        f"{text.intro()}\n</chapter>"
    ]
    for section in run.sections:
        index = next(i for i, found in enumerate(text.sections) if found.line == section.line())
        blocks.append(
            f'<section id="{section.id}" source="{section.location}">\n'
            f"{text.section(index)}\n</section>"
        )
    return blocks


def _reviewed_run(root: Path, tool: str, run: str, reviewed: Path) -> list[str]:
    report = reviewed / REPORT_FILE
    review = load_review(report, load_partlist(root))
    if (review.tool, review.run) != (tool, run):
        raise QpdaError(f"{report}: reviews {review.tool}/{review.run}, not {tool}/{run}")
    scope = {
        "reviewed_report": {"harness": review.harness, "model": review.model},
        "standard_codes": [verdict.standard for verdict in review.verdicts],
        "feature_labels": sorted(review.feature_labels_to_check()),
    }
    calls = tool_calls(reviewed / SESSION_FILE)
    return [
        f"<reviewed-report>\n{report.read_text(encoding='utf-8').strip()}\n</reviewed-report>",
        f"<prompt-check>\n{check_prompt(reviewed).summary().strip()}\n</prompt-check>",
        f"<scope>\n{json.dumps(scope, ensure_ascii=False, indent=2)}\n</scope>",
        f'<session-digest calls="{len(calls)}">\n' + "\n".join(calls) + "\n</session-digest>",
    ]
