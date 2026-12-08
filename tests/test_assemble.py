"""Tests for assembling comparison.md from the fixture reviews."""

from __future__ import annotations

import shutil
from pathlib import Path

import pytest

from qpda_partlist_review.assemble import assemble, short_name
from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.profile import GitHistory, profile_tool
from support import ALPHA_RUN, BETA_RUN, CODEX_RUN, replace_in


def _profile_alpha(repo: Path) -> None:
    history = GitHistory("2019-03-01", "2026-11-30", 812, 9, 41)
    profile_tool(repo, "alpha", fetch=lambda url: {"cited_by_count": 42}, git=lambda r, v: history)


ALPHA_EVIDENCE = (
    "https://example.org/alpha/alphalib/blob/a1b2c3d4e5f60718293a4b5c6d7e8f9012345678/R/normalise.R"
)
BETA_EVIDENCE = "https://example.org/beta/betapy/blob/b2c3d4e5f60718293a4b5c6d7e8f901234567890/betapy/normalize.py"


def test_comparison_starts_with_the_tables_and_ends_with_the_profiles(repo: Path) -> None:
    _profile_alpha(repo)
    text = assemble(repo).read_text(encoding="utf-8")
    assert text.startswith('---\ntitle: "QPDA tools compared part by part"\nhide:\n  - navigation')
    assert (
        "Each cell gives one answer per model, in this order: 1. claude-opus-4-1, "
        "2. gpt-6.2-sol, 3. claude-sonnet-4-5."
    ) in text
    assert '??? note "How to read the tables"' in text
    assert text.index("## Normalisation") < text.index("## Reasons") < text.index("## Reports")
    assert text.index("## Reports") < text.index("## Tool profiles")
    assert (
        "| alpha | alphalib | v1.2.0 | MIT | R | 2019-03-01 | 2026-11-30 | 812 | 9 | 41 |" in text
    )
    assert "| beta | betapy | 2.0 | BSD-3-Clause | Python | — | — | — | — | — |" in text
    assert "| alpha | 10.1234/alpha.2024.1 | 42 |" in text
    assert "beta not profiled" in text
    assert (
        "| [UI-REP-EXPORT](docs/criteria.md#ui) (candidate) | — | — |\n\nNo feature rows." in text
    )


def test_reports_are_listed_with_their_adversary_reviews(repo: Path) -> None:
    text = assemble(repo).read_text(encoding="utf-8")
    assert "| Tool | Part | Review by | Harness | Checked by |" in text
    assert (
        f"| alpha | Normalisation | [claude-opus-4-1]({ALPHA_RUN.as_posix()}/report.md) "
        f"| claude-code 2.1.309 | [claude-sonnet-4-5]({ALPHA_RUN.as_posix()}/adversary/"
        "pi-anthropic-claude-sonnet-4-5/adversary.md): 1 of 3 verdicts disputed, "
        "1 false feature claim |"
    ) in text
    assert f"| [gpt-6.2-sol]({CODEX_RUN.as_posix()}/report.md) | codex 0.174.0 | none yet |" in text


def test_feature_cells_list_each_run_with_a_link_to_the_code(repo: Path) -> None:
    text = assemble(repo).read_text(encoding="utf-8")
    codex = f"{CODEX_RUN.as_posix()}/report.md"
    assert "| Feature | alpha | beta |" in text
    assert (
        f"| choice among several normalisation methods | [normalise]({ALPHA_EVIDENCE}#L1-L50); "
        f"[?]({codex}); — |"
    ) in text
    assert (
        f"| median centring | [normalise]({ALPHA_EVIDENCE}#L10-L20); [no]({codex}); — "
        f"| —; —; [normalize]({BETA_EVIDENCE}#L12-L18) |"
    ) in text


def test_proposed_feature_rows_are_folded_below_the_table(repo: Path) -> None:
    text = assemble(repo).read_text(encoding="utf-8")
    assert (
        '??? note "Feature rows proposed by the reviews: 1"\n\n'
        "    | Proposed feature (new) | alpha | beta |\n"
        "    | --- | --- | --- |\n"
        f"    | robust z-score | [normalise]({ALPHA_EVIDENCE}#L30-L40)†; —; — | — |"
    ) in text


def test_verdicts_link_to_their_reports_in_a_fixed_order(repo: Path) -> None:
    text = assemble(repo).read_text(encoding="utf-8")
    claude, codex, beta = (
        f"{run.as_posix()}/report.md" for run in (ALPHA_RUN, CODEX_RUN, BETA_RUN)
    )
    table = (
        "| Criterion | alpha | beta |\n"
        "| --- | --- | --- |\n"
        f"| [NRM-STD-DOC](docs/criteria.md#normalisation) | [✓]({claude}) [✓]({codex}) — "
        f"| — — [✗]({beta}) |\n"
        f"| [NRM-PRV-RAW](docs/criteria.md#normalisation) | [✗]({claude})† [✓]({codex}) — "
        f"| — — [✓]({beta}) |\n"
        f"| [NRM-UNC-REPORT](docs/criteria.md#normalisation) (candidate) | [n/c]({claude}) "
        f"[n/c]({codex}) — | — |\n"
    )
    assert table in text


def test_reasons_are_listed_per_part(repo: Path) -> None:
    text = assemble(repo).read_text(encoding="utf-8")
    reasons = text.split("### Normalisation\n\n", 1)[1].split("\n\n", 1)[0].splitlines()
    claude = f"[claude-opus-4-1]({ALPHA_RUN.as_posix()}/report.md)"
    codex = f"[gpt-6.2-sol]({CODEX_RUN.as_posix()}/report.md)"
    beta = f"[claude-sonnet-4-5]({BETA_RUN.as_posix()}/report.md)"
    assert reasons[:4] == [
        f"- NRM-STD-DOC, alpha, {claude}: ✓ Each method cites a primary reference. See 1.",
        f"- NRM-STD-DOC, alpha, {codex}: ✓ The vignette cites a reference per method. See 1.",
        f"- NRM-STD-DOC, beta, {beta}: ✗ No reference for the median method | other. See 1.",
        f"- NRM-PRV-RAW, alpha, {claude}: ✗† Raw values are overwritten. See 2.",
    ]
    assert reasons[-1] == (
        f"- NRM-UNC-REPORT, alpha, {codex}: not claimed "
        "No uncertainty is reported for normalisation. See 3."
    )
    assert len(reasons) == 8


def test_runs_without_verdicts_have_no_reasons(repo: Path) -> None:
    for run in (ALPHA_RUN, CODEX_RUN, BETA_RUN):
        report = repo / run / "report.md"
        content = report.read_text(encoding="utf-8")
        head, tail = content.split("  verdicts:\n", 1)
        report.write_text(head + "  verdicts: []\n  dropped:\n" + tail, encoding="utf-8")
    text = assemble(repo).read_text(encoding="utf-8")
    assert "| [NRM-STD-DOC](docs/criteria.md#normalisation) | — | — |" in text
    assert "### Normalisation" not in text


def test_defects_are_listed_in_a_final_section(repo: Path) -> None:
    text = assemble(repo).read_text(encoding="utf-8")
    section = text.split("## Defects noticed\n", 1)[1].split("## Tool profiles", 1)[0]
    codex = f"[codex/gpt-6.2-sol]({CODEX_RUN.as_posix()}/report.md)"
    assert section.split("### ", 1)[1].strip().splitlines() == [
        "alpha",
        "",
        f'- Normalisation, {codex}: normalise(method = "median") drops samples that are all NA '
        "without a warning ([evidence](https://example.org/alpha/alphalib/blob/"
        "a1b2c3d4e5f60718293a4b5c6d7e8f9012345678/R/normalise.R#L12-L14))",
        f"- Normalisation, {codex}: The documented default method differs from the one in the "
        "code (evidence: Rscript -e 'formals(alphalib::normalise)$method' prints \"mean\")",
    ]
    assert "defect" not in text.split("## Defects noticed", 1)[0].lower()


def test_pipes_in_cells_are_escaped(repo: Path) -> None:
    replace_in(repo / BETA_RUN / "report.md", 'normalize(method="median")', '"median | mean"')
    assert rf"; [median \| mean]({BETA_EVIDENCE}#L12-L18) |" in assemble(repo).read_text(
        encoding="utf-8"
    )


def test_repository_without_reviews(repo: Path) -> None:
    shutil.rmtree(repo / "reviews")
    text = assemble(repo).read_text(encoding="utf-8")
    assert "\n\nNo reviews yet.\n\n??? note" in text
    assert "| [NRM-STD-DOC](docs/criteria.md#normalisation) | — | — |" in text
    assert "| median centring | — | — |" in text
    assert "## Reports\n\nNo reviews yet." in text
    assert "\n\nNone noticed.\n\n## Tool profiles" in text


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
    replace_in(repo / BETA_RUN / "report.md", 'normalize(method="median")', "'[a] $1 or $2 x'")
    text = assemble(repo).read_text(encoding="utf-8")
    assert rf"; [\[a\] $1 or $2 x]({BETA_EVIDENCE}#L12-L18) |" in text


def test_misfiled_report_is_rejected(repo: Path) -> None:
    misfiled = repo / "reviews" / "beta" / "normalisation" / "claude-code-x"
    shutil.copytree(repo / ALPHA_RUN, misfiled)
    with pytest.raises(QpdaError, match="reports on alpha/normalisation but is filed under beta"):
        assemble(repo)


def test_reviews_need_a_tool_entry(repo: Path) -> None:
    (repo / "tools" / "beta.yaml").unlink()
    with pytest.raises(QpdaError, match="reviews of beta have no tool entry"):
        assemble(repo)
