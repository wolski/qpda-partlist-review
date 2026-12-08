"""Rendering of the fixed prompt templates in ``prompts/``."""

from __future__ import annotations

from pathlib import Path
from typing import Literal

from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.partlist import load_partlist
from qpda_partlist_review.tools import Component, load_tool

type PromptKind = Literal["review", "adversary"]
"""The two kinds of run: a part review, or an adversary review of a part review."""

PROMPTS_DIR = "prompts"
"""Folder of the prompt templates, relative to the repository root."""

PROMPT_FILES: dict[PromptKind, str] = {"review": "review.md", "adversary": "adversary_review.md"}
"""Template file per kind of run."""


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


def components_block(components: tuple[Component, ...]) -> str:
    """Render components as the ``{components}`` placeholder, one line each.

    Args:
        components: Components in tool-entry order.

    Returns:
        Lines ``- <name>: <repository> at <version>`` joined by newlines, no trailing newline.
    """
    return "\n".join(
        f"- {component.name}: {component.repository} at {component.version}"
        for component in components
    )


def render_prompt(root: Path, kind: PromptKind, tool: str, part: str) -> str:
    """Render the prompt for one run.

    The text is compared byte for byte (up to leading and trailing whitespace) with the first
    user message of the run's session, so it depends only on the template and the tool entry.
    Every part gets all components of the tool: the review itself finds which implement it.

    Args:
        root: Repository root.
        kind: "review" or "adversary".
        tool: Tool id.
        part: Part id.

    Returns:
        The template with ``{tool}``, ``{part}`` and ``{components}`` replaced.

    Raises:
        QpdaError: If the template or tool entry is missing or invalid, or the part is unknown.
    """
    template_path = root / PROMPTS_DIR / PROMPT_FILES[kind]
    if not template_path.is_file():
        raise QpdaError(f"{template_path}: file not found")
    load_partlist(root).part(part)
    components = load_tool(root, tool).components
    template = template_path.read_text(encoding="utf-8")
    return (
        template.replace("{tool}", tool)
        .replace("{part}", part)
        .replace("{components}", components_block(components))
    )
