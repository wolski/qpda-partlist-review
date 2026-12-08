"""Tests for assembling comparison.qmd from the fixture reviews."""

from __future__ import annotations

import shutil
from pathlib import Path

import pytest

from qpda_partlist_review.assemble import assemble, render, render_command, short_name
from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.profile import GitHistory, profile_tool
from support import ALPHA_RUN, BETA_RUN, CODEX_RUN, make_executable, replace_in


def _profile_alpha(repo: Path) -> None:
    history = GitHistory("2019-03-01", "2026-11-30", 812, 9, 41)
    profile_tool(repo, "alpha", fetch=lambda url: {"cited_by_count": 42}, git=lambda r, v: history)


ALPHA_EVIDENCE = (
    "https://example.org/alpha/alphalib/blob/a1b2c3d4e5f60718293a4b5c6d7e8f9012345678/R/normalise.R"
)
BETA_EVIDENCE = "https://example.org/beta/betapy/blob/b2c3d4e5f60718293a4b5c6d7e8f901234567890/betapy/normalize.py"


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
    assert "## UI\n\nNo feature rows." in text
    assert "## UI\n\nNo reviews yet." in text
    assert (
        f"1. alpha, Normalisation: [claude-code-claude-opus-4-1]({ALPHA_RUN.as_posix()}/report.qmd)"
        in text
    )
    assert "prompt check passed, verdicts disputed 1 of 3, false feature claims 1" in text
    assert "pi 1.8.0 / anthropic/claude-sonnet-4-5. Adversary reviews: none." in text
    assert "claude-code 2.1.309 / claude-opus-4-1. Adversary reviews: [pi-" in text
    assert "codex 0.174.0 / gpt-6.2-sol. Adversary reviews: none." in text


def test_feature_cells_list_each_run_with_a_link_to_the_code(repo: Path) -> None:
    text = assemble(repo).read_text(encoding="utf-8")
    assert "| Feature | alpha | beta |" in text
    assert "| choice among several normalisation methods | [normalise](" in text
    assert "#L1-L50); ?; — |" in text
    assert (
        f"| median centring | [normalise]({ALPHA_EVIDENCE}#L10-L20); no; — "
        f"| —; —; [normalize]({BETA_EVIDENCE}#L12-L18) |"
    ) in text
    assert (
        f"| robust z-score (new) | [normalise]({ALPHA_EVIDENCE}#L30-L40)†; —; — | —; —; — |" in text
    )


def test_verdicts_have_one_column_per_tool_and_runs_in_a_fixed_order(repo: Path) -> None:
    text = assemble(repo).read_text(encoding="utf-8")
    table = (
        "| Criterion | alpha | beta |\n"
        "| --- | --- | --- |\n"
        "| NRM-STD-DOC | ✓ ✓ — | — — ✗ |\n"
        "| NRM-PRV-RAW | ✗† ✓ — | — — ✓ |\n"
        "| NRM-UNC-REPORT (candidate) | n/c n/c — | — — — |\n"
        "\n"
        "Order: claude-code-claude-opus-4-1, codex-gpt-6-2-sol, pi-anthropic-claude-sonnet-4-5.\n"
    )
    assert table in text


def test_reasons_follow_each_part_table(repo: Path) -> None:
    text = assemble(repo).read_text(encoding="utf-8")
    reasons = text.split("Reasons:\n\n", 1)[1].split("\n\n", 1)[0].splitlines()
    claude = f"[claude-code/claude-opus-4-1]({ALPHA_RUN.as_posix()}/report.qmd)"
    codex = f"[codex/gpt-6.2-sol]({CODEX_RUN.as_posix()}/report.qmd)"
    beta = f"[pi/anthropic/claude-sonnet-4-5]({BETA_RUN.as_posix()}/report.qmd)"
    assert reasons[:4] == [
        f"- NRM-STD-DOC, alpha: ✓ {claude} — Each method cites a primary reference. See 1.",
        f"- NRM-STD-DOC, alpha: ✓ {codex} — The vignette cites a reference per method. See 1.",
        f"- NRM-STD-DOC, beta: ✗ {beta} — No reference for the median method | other. See 1.",
        f"- NRM-PRV-RAW, alpha: ✗† {claude} — Raw values are overwritten. See 2.",
    ]
    assert reasons[-1] == (
        f"- NRM-UNC-REPORT, alpha: not claimed {codex} — "
        "No uncertainty is reported for normalisation. See 3."
    )
    assert len(reasons) == 8


def test_runs_without_verdicts_have_no_reasons(repo: Path) -> None:
    for run in (ALPHA_RUN, CODEX_RUN, BETA_RUN):
        report = repo / run / "report.qmd"
        content = report.read_text(encoding="utf-8")
        head, tail = content.split("  verdicts:\n", 1)
        report.write_text(head + "  verdicts: []\n  dropped:\n" + tail, encoding="utf-8")
    text = assemble(repo).read_text(encoding="utf-8")
    assert "| NRM-STD-DOC | — — — | — — — |" in text
    assert "Reasons:" not in text


def test_defects_are_listed_in_a_final_section(repo: Path) -> None:
    text = assemble(repo).read_text(encoding="utf-8")
    section = text.split("# Defects noticed\n", 1)[1]
    codex = f"[codex/gpt-6.2-sol]({CODEX_RUN.as_posix()}/report.qmd)"
    assert section.split("## ", 1)[1].splitlines() == [
        "alpha",
        "",
        f'- Normalisation, {codex}: normalise(method = "median") drops samples that are all NA '
        "without a warning ([evidence](https://example.org/alpha/alphalib/blob/"
        "a1b2c3d4e5f60718293a4b5c6d7e8f9012345678/R/normalise.R#L12-L14))",
        f"- Normalisation, {codex}: The documented default method differs from the one in the "
        "code (evidence: Rscript -e 'formals(alphalib::normalise)$method' prints \"mean\")",
    ]
    assert "defect" not in text.split("# Defects noticed", 1)[0].lower()


def test_pipes_in_cells_are_escaped(repo: Path) -> None:
    replace_in(repo / BETA_RUN / "report.qmd", 'normalize(method="median")', '"median | mean"')
    assert rf"; [median \| mean]({BETA_EVIDENCE}#L12-L18) |" in assemble(repo).read_text(
        encoding="utf-8"
    )


def test_repository_without_reviews(repo: Path) -> None:
    shutil.rmtree(repo / "reviews")
    text = assemble(repo).read_text(encoding="utf-8")
    assert "# Details\n\nNo reviews yet." in text
    assert "# Defects noticed\n\nCode or output" in text
    assert text.endswith("verdict.\n\nNone noticed.\n")


@pytest.mark.parametrize(
    ("implementation", "name"),
    [
        ("impute_from_model() with group means", "impute_from_model()"),
        ("DataSet.preprocess(imputation = 'knn') via Preprocess._imputation", "DataSet.preprocess"),
        ('impute.counts(method = "missForest" | "kNN")', "impute.counts"),
        ("alphastats.loader.DIANNLoader (report.pg_matrix.tsv)", "alphastats.loader.DIANNLoader"),
        ('normalization = "quantile" (sklearn QuantileTransformer)', "normalization"),
        ("double imputation; randomize.missing.values(group.column)", "randomize.missing.values"),
        ("console script `alphastats gui` (alphastats.gui.gui.run)", "alphastats.gui.gui.run"),
        ("LFQData$remove_decoys() drops decoys", "LFQData$remove_decoys()"),
        (
            "Docker image ftwkoopmans/msdap installs msdap_1.2.3.tar.gz",
            "Docker image ftwkoopmans/msdap…",
        ),
        ("Streamlit Results page", "Streamlit Results page"),
        ('"quoted_name" then plain words', '"quoted_name" then plain words'),
        ("x == y and limma::lmFit", "limma::lmFit"),
    ],
)
def test_short_name(implementation: str, name: str) -> None:
    assert short_name(implementation) == name


def test_link_text_is_escaped(repo: Path) -> None:
    replace_in(repo / BETA_RUN / "report.qmd", 'normalize(method="median")', "'[a] $1 or $2 x'")
    text = assemble(repo).read_text(encoding="utf-8")
    assert rf"; [\[a\] \$1 or \$2 x]({BETA_EVIDENCE}#L12-L18) |" in text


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
