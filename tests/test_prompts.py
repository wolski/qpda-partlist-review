"""Tests for rendering the prompt templates."""

from __future__ import annotations

from pathlib import Path

import pytest

from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.prompts import PROMPT_FILES, PromptKind, prompt_kind, render_prompt
from support import REPO_ROOT, replace_in

ALPHA_REVIEW_PROMPT = """\
Use the qpda-review skill to review one part of one tool.

Tool: alpha
Part: normalisation
Components, each to be cloned at the given version:
- alphalib: https://example.org/alpha/alphalib at v1.2.0
- alphaapp: https://example.org/alpha/alphaapp at 0123456789abcdef0123456789abcdef01234567

Write the report to ./report.md in the current directory.
"""


def test_review_prompt_is_rendered_exactly(repo: Path) -> None:
    assert render_prompt(repo, "review", "alpha", "normalisation") == ALPHA_REVIEW_PROMPT


def test_adversary_prompt_lists_every_component_of_the_tool(repo: Path) -> None:
    prompt = render_prompt(repo, "adversary", "alpha", "ui")
    assert prompt.startswith("Use the qpda-adversary-review skill")
    assert (
        "version:\n"
        "- alphalib: https://example.org/alpha/alphalib at v1.2.0\n"
        "- alphaapp: https://example.org/alpha/alphaapp at "
        "0123456789abcdef0123456789abcdef01234567\n\nInputs"
    ) in prompt


@pytest.mark.parametrize("kind", ["review", "adversary"])
def test_prompt_only_includes_components_configured_for_the_part(
    repo: Path, kind: PromptKind
) -> None:
    replace_in(repo / "tools/alpha.yaml", "papers:", "    parts: [ui]\npapers:")
    assert "- alphalib:" in render_prompt(repo, kind, "alpha", "normalisation")
    assert "- alphaapp:" not in render_prompt(repo, kind, "alpha", "normalisation")
    assert "- alphaapp:" in render_prompt(repo, kind, "alpha", "ui")


def test_unknown_part_is_rejected(repo: Path) -> None:
    with pytest.raises(QpdaError, match="unknown part 'io'"):
        render_prompt(repo, "review", "alpha", "io")


def test_missing_template_is_reported(repo: Path) -> None:
    (repo / "prompts" / "review.md").unlink()
    with pytest.raises(QpdaError, match=r"review\.md: file not found"):
        render_prompt(repo, "review", "alpha", "normalisation")


def test_real_templates_have_every_placeholder() -> None:
    for name in PROMPT_FILES.values():
        template = (REPO_ROOT / "prompts" / name).read_text(encoding="utf-8")
        for placeholder in ("{tool}", "{part}", "{components}"):
            assert placeholder in template, f"{placeholder} missing in prompts/{name}"


def test_prompt_kind() -> None:
    assert prompt_kind("review") == "review"
    assert prompt_kind("adversary") == "adversary"
    with pytest.raises(QpdaError, match="unknown kind 'audit'"):
        prompt_kind("audit")
