"""Tests for rendering a run's self-contained prompt."""

from __future__ import annotations

import json
import shutil
from pathlib import Path

import pytest

from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.prompts import (
    PROMPT_FILES,
    prompt_kind,
    render_prompt,
    write_prompts,
)
from support import ALPHA_RUN, BETA_RUN, REPO_ROOT, replace_in

ALPHA_TASK = """\
Review one part of one tool with the qpda-review skill, which follows.

Tool: alpha
Part: normalisation
Components, each a read-only copy at the given commit:
- alphalib: https://example.org/alpha/alphalib at v1.2.0, \
commit a1b2c3d4e5f60718293a4b5c6d7e8f9012345678, in ./src/alphalib
- alphaapp: https://example.org/alpha/alphaapp at 0123456789abcdef0123456789abcdef01234567, \
commit 0123456789abcdef0123456789abcdef01234567, in ./src/alphaapp

Write the report to ./report.md in the current directory.

"""


def test_review_prompt_holds_the_task_and_the_skill_for_the_part(repo: Path) -> None:
    prompt = render_prompt(repo, "review", "alpha", "normalisation")
    assert prompt.startswith(ALPHA_TASK)
    assert '<file path="SKILL.md">\nFixture.\n</file>' in prompt
    assert '<file path="references/partlist.md" part="normalisation">\n## Normalisation\n' in prompt
    assert "- median centring\n</file>" in prompt
    assert "## UI" not in prompt
    assert (
        '<standard cited="G1.0" source="standards/general.md#L3">\n- [**G1.0**]{#G1_0}'
    ) in prompt
    assert (
        '<standard cited="NRM-PRV-RAW" source="config/qpda-standards.md#L9">\n'
        "- [**NRM-PRV-RAW**]{#NRM-PRV-RAW} *Unnormalised values are kept alongside normalised ones.*\n"
        "  - Why: Checking a normalisation needs the values before it.\n"
        "  - Typical N: The input matrix overwritten.\n"
        "</standard>"
    ) in prompt
    assert prompt.endswith(
        '<file path="references/report-template.md">\nFixture report-template.\n</file>\n'
    )


def test_cited_sub_items_come_with_their_top_level_item(repo: Path) -> None:
    replace_in(
        repo / "standards/general.md",
        "- [**G1.3**]{#G1_3}",
        "- [**G1.2**]{#G1_2} Parent item:\n  - [**G1.2a**]{#G1_2a} first\n"
        "  - [**G1.2b**]{#G1_2b} second\n- [**G1.3**]{#G1_3}",
    )
    replace_in(
        repo / "config/part_standards.tsv",
        "normalisation\tG1.0\nnormalisation\tG1.3",
        "normalisation\tG1.2a\nnormalisation\tG1.2b",
    )
    with (repo / "config/standards.tsv").open("a", encoding="utf-8") as table:
        table.write("G1.2a\trOpenSci\tFirst\tstandards/general.md#L5\n")
        table.write("G1.2b\trOpenSci\tSecond\tstandards/general.md#L6\n")
    prompt = render_prompt(repo, "review", "alpha", "normalisation")
    assert (
        '<standard cited="G1.2a, G1.2b" source="standards/general.md#L4">\n'
        "- [**G1.2**]{#G1_2} Parent item:\n"
        "  - [**G1.2a**]{#G1_2a} first\n"
        "  - [**G1.2b**]{#G1_2b} second\n"
        "</standard>"
    ) in prompt
    assert "{#G1_3}" not in prompt


def test_adversary_prompt_adds_the_reviewed_run(repo: Path) -> None:
    prompt = render_prompt(repo, "adversary", "alpha", "normalisation", repo / ALPHA_RUN)
    assert prompt.startswith("Check one review report with the qpda-adversary-review skill")
    assert '<file path="references/adversary-template.md">' in prompt
    report = (repo / ALPHA_RUN / "report.md").read_text(encoding="utf-8").strip()
    assert f"<reviewed-report>\n{report}\n</reviewed-report>" in prompt
    assert "<prompt-check>\npassed: the session's first user message equals prompt.md\n" in prompt
    scope = json.loads(prompt.split("<scope>\n")[1].split("\n</scope>")[0])
    assert scope == {
        "reviewed_report": {"harness": "claude-code 2.1.309", "model": "claude-opus-4-1"},
        "standard_codes": ["G1.0", "G1.3", "NRM-PRV-RAW", "NRM-UNC-REPORT"],
        "feature_labels": [
            "choice among several normalisation methods",
            "median centring",
            "robust z-score",
        ],
    }
    assert prompt.endswith(
        '<session-digest calls="1">\nBash {"command": "git clone --depth 1 --branch v1.2.0 '
        'https://example.org/alpha/alphalib src/alphalib"}\n</session-digest>\n'
    )


def test_adversary_prompt_needs_a_matching_reviewed_run(repo: Path) -> None:
    with pytest.raises(QpdaError, match="adversary prompt needs the reviewed run"):
        render_prompt(repo, "adversary", "alpha", "normalisation")
    with pytest.raises(QpdaError, match="adversary prompt needs the reviewed run"):
        render_prompt(repo, "review", "alpha", "normalisation", repo / ALPHA_RUN)
    with pytest.raises(QpdaError, match="reviews beta/normalisation, not alpha/normalisation"):
        render_prompt(repo, "adversary", "alpha", "normalisation", repo / BETA_RUN)


def test_prompt_only_includes_components_configured_for_the_part(repo: Path) -> None:
    replace_in(repo / "tools/alpha.yaml", "papers:", "    parts: [ui]\npapers:")
    assert "- alphalib:" in render_prompt(repo, "review", "alpha", "normalisation")
    assert "- alphaapp:" not in render_prompt(repo, "review", "alpha", "normalisation")
    assert "- alphaapp:" in render_prompt(repo, "review", "alpha", "ui")


def test_prompt_needs_current_clones(repo: Path) -> None:
    replace_in(repo / "tools/alpha.yaml", "version: v1.2.0", "version: v1.3.0")
    with pytest.raises(
        QpdaError, match=r"no clone of alphalib at v1\.3\.0; run `qpda clone alpha`"
    ):
        render_prompt(repo, "review", "alpha", "normalisation")
    shutil.rmtree(repo / "clones" / "alpha")
    with pytest.raises(QpdaError, match=r"clones\.json: not found; run `qpda clone alpha`"):
        render_prompt(repo, "review", "alpha", "normalisation")


def test_unknown_part_is_rejected(repo: Path) -> None:
    with pytest.raises(QpdaError, match="unknown part 'io'"):
        render_prompt(repo, "review", "alpha", "io")


def test_missing_template_is_reported(repo: Path) -> None:
    (repo / "prompts" / "review.md").unlink()
    with pytest.raises(QpdaError, match=r"review\.md: file not found"):
        render_prompt(repo, "review", "alpha", "normalisation")
    (repo / "skills/qpda-adversary-review/references/adversary-template.md").unlink()
    with pytest.raises(QpdaError, match=r"adversary-template\.md: file not found"):
        render_prompt(repo, "adversary", "alpha", "normalisation", repo / ALPHA_RUN)


def test_write_prompts_covers_every_tool_and_part_in_the_comparison(
    repo: Path, tmp_path: Path
) -> None:
    replace_in(repo / "tools/beta.yaml", "tool: beta\n", "tool: beta\nexcluded_parts: [ui]\n")
    written = write_prompts(repo, tmp_path / "prompts")
    assert [path.relative_to(tmp_path / "prompts").as_posix() for path in written] == [
        "alpha/normalisation.md",
        "alpha/ui.md",
        "beta/normalisation.md",
    ]
    assert written[0].read_text(encoding="utf-8") == render_prompt(
        repo, "review", "alpha", "normalisation"
    )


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
