"""Tests for the mechanical prompt check."""

from __future__ import annotations

import shutil
from pathlib import Path

import pytest

from qpda_partlist_review.check import check_prompt
from qpda_partlist_review.errors import QpdaError
from support import ALPHA_ADVERSARY_RUN, ALPHA_RUN, BETA_RUN, CODEX_RUN, replace_in


@pytest.mark.parametrize("run", [ALPHA_RUN, ALPHA_ADVERSARY_RUN, BETA_RUN, CODEX_RUN])
def test_fixture_runs_pass(repo: Path, run: Path) -> None:
    result = check_prompt(repo, repo / run)
    assert result.passed
    assert result.diff == ""
    assert result.expected == result.found
    assert result.summary().startswith("passed")


def test_changed_prompt_fails_with_a_diff(repo: Path) -> None:
    replace_in(repo / BETA_RUN / "session.jsonl", "Tool: beta", "Tool: beta (please be kind)")
    result = check_prompt(repo, repo / BETA_RUN)
    assert not result.passed
    assert "-Tool: beta\n+Tool: beta (please be kind)" in result.diff
    assert "--- expected (review.md)" in result.diff
    assert result.summary().startswith("failed")
    assert result.diff in result.summary()


def test_changed_template_fails(repo: Path) -> None:
    replace_in(repo / "prompts" / "review.md", "one part", "one single part")
    assert not check_prompt(repo, repo / ALPHA_RUN).passed


def test_run_dir_needs_exactly_one_report(repo: Path) -> None:
    run = repo / ALPHA_RUN
    shutil.copyfile(repo / ALPHA_ADVERSARY_RUN / "adversary.qmd", run / "adversary.qmd")
    with pytest.raises(QpdaError, match="expected exactly one of"):
        check_prompt(repo, run)
    with pytest.raises(QpdaError, match="expected exactly one of"):
        check_prompt(repo, repo / "reviews")
