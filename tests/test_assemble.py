"""Tests for assembling comparison.qmd from the fixture reviews."""

from __future__ import annotations

import shutil
from pathlib import Path

import pytest

from qpda_partlist_review.assemble import assemble, render, render_command
from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.profile import GitHistory, profile_tool
from support import ALPHA_RUN, make_executable, replace_in


def _profile_alpha(repo: Path) -> None:
    history = GitHistory("2019-03-01", "2026-11-30", 812, 9, 41)
    profile_tool(repo, "alpha", fetch=lambda url: {"cited_by_count": 42}, git=lambda r, v: history)


def test_comparison_has_profiles_features_verdicts_and_details(repo: Path) -> None:
    _profile_alpha(repo)
    text = assemble(repo).read_text(encoding="utf-8")
    assert text.startswith('---\ntitle: "QPDA tools compared part by part"')
    assert (
        "| alpha | alphalib | v1.2.0 | MIT | R | 2019-03-01 | 2026-11-30 | 812 | 9 | 41 |" in text
    )
    assert "| beta | betapy | 2.0 | BSD-3-Clause | Python | — | — | — | — | — |" in text
    assert "| alpha | 10.1234/alpha.2024.1 | 42 |" in text
    assert "beta not profiled" in text
    assert '| median centring | normalise(method = "median") | normalize(method="median") |' in text
    assert '| robust z-score (new label) | normalise(method = "robscale")† |  |' in text
    assert "## UI\n\nNo feature rows." in text
    header = "| Criterion | alpha, claude-code-claude-opus-4-1 (1) | alpha, codex-gpt-6-2-sol (2) |"
    assert header in text
    assert "| NRM-STD-DOC | ✓ | ✓ | ✗ |" in text
    assert "| NRM-PRV-RAW | ✗† | ✓ | ✓ |" in text
    assert "| NRM-UNC-REPORT (candidate) | not claimed | not claimed | — |" in text
    assert "## UI\n\nNo reviews yet." in text
    assert (
        f"1. alpha, Normalisation: [claude-code-claude-opus-4-1]({ALPHA_RUN.as_posix()}/report.qmd)"
        in text
    )
    assert "prompt check passed, verdicts disputed 1 of 3, false feature claims 1" in text
    assert "pi 1.8.0 / anthropic/claude-sonnet-4-5. Adversary reviews: none." in text
    assert "claude-code 2.1.309 / claude-opus-4-1. Adversary reviews: [pi-" in text
    assert "codex 0.174.0 / gpt-6.2-sol. Adversary reviews: none." in text


def test_pipes_in_cells_are_escaped(repo: Path) -> None:
    replace_in(repo / "tools" / "beta.yaml", 'normalize(method="median")', "median | mean")
    assert r"| median \| mean |" in assemble(repo).read_text(encoding="utf-8")


def test_repository_without_reviews(repo: Path) -> None:
    shutil.rmtree(repo / "reviews")
    text = assemble(repo).read_text(encoding="utf-8")
    assert "# Details\n\nNo reviews yet." in text


def test_misfiled_report_is_rejected(repo: Path) -> None:
    misfiled = repo / "reviews" / "beta" / "normalisation" / "claude-code-x"
    shutil.copytree(repo / ALPHA_RUN, misfiled)
    with pytest.raises(QpdaError, match="reports on alpha/normalisation but is filed under beta"):
        assemble(repo)


def test_render_command() -> None:
    assert render_command() == ["quarto", "render", "comparison.qmd", "--to", "html,docx"]
    assert render_command(("html",))[-1] == "html"


def test_render_runs_quarto_in_the_root(
    repo: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    bin_dir = tmp_path / "bin"
    make_executable(bin_dir, "quarto", 'echo "$@" > quarto-arguments.txt')
    monkeypatch.setenv("PATH", str(bin_dir))
    with pytest.raises(QpdaError, match="run qpda assemble first"):
        render(repo)
    assemble(repo)
    render(repo)
    arguments = (repo / "quarto-arguments.txt").read_text(encoding="utf-8")
    assert arguments == "render comparison.qmd --to html,docx\n"
    make_executable(bin_dir, "quarto", "exit 1")
    with pytest.raises(QpdaError, match="exited with status 1"):
        render(repo)
    (bin_dir / "quarto").unlink()
    with pytest.raises(QpdaError, match="quarto: not found on PATH"):
        render(repo)


def test_reviews_need_a_tool_entry(repo: Path) -> None:
    (repo / "tools" / "beta.yaml").unlink()
    with pytest.raises(QpdaError, match="reviews of beta have no tool entry"):
        assemble(repo)
