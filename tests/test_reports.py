"""Tests for reading the qpda block of review and adversary reports."""

from __future__ import annotations

from pathlib import Path

import pytest

from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.partlist import load_partlist
from qpda_partlist_review.reports import Defect, front_matter, load_adversary, load_review
from support import ALPHA_ADVERSARY_RUN, ALPHA_RUN, BETA_RUN, CODEX_RUN, replace_in


def test_load_review(repo: Path) -> None:
    review = load_review(repo / ALPHA_RUN / "report.qmd", load_partlist(repo))
    assert (review.tool, review.part) == ("alpha", "normalisation")
    assert review.harness == "claude-code 2.1.309"
    assert review.model == "claude-opus-4-1"
    assert review.components[0].commit == "a1b2c3d4e5f60718293a4b5c6d7e8f9012345678"
    assert [v.verdict for v in review.verdicts] == ["✓", "✗", "not claimed"]
    assert review.verdict("NRM-PRV-RAW") is not None
    assert review.not_run == ("Tests: R dependencies not installable offline",)
    assert review.defects == ()


def test_review_without_a_verdict_for_a_criterion(repo: Path) -> None:
    review = load_review(repo / BETA_RUN / "report.qmd", load_partlist(repo))
    assert review.verdict("NRM-UNC-REPORT") is None
    assert review.not_run == ()


def test_review_with_defects(repo: Path) -> None:
    review = load_review(repo / CODEX_RUN / "report.qmd", load_partlist(repo))
    assert len(review.defects) == 2
    assert review.defects[0] == Defect(
        summary='normalise(method = "median") drops samples that are all NA without a warning',
        evidence="https://example.org/alpha/alphalib/blob/a1b2c3d4e5f60718293a4b5c6d7e8f9012345678"
        "/R/normalise.R#L12-L14",
    )
    replace_in(repo / CODEX_RUN / "report.qmd", "  defects:\n", "  defects: []\n  other:\n")
    assert load_review(repo / CODEX_RUN / "report.qmd", load_partlist(repo)).defects == ()


def test_load_adversary(repo: Path) -> None:
    adversary = load_adversary(repo / ALPHA_ADVERSARY_RUN / "adversary.qmd", load_partlist(repo))
    assert adversary.reviewed_report.harness == "claude-code 2.1.309"
    assert adversary.prompt_check == "passed"
    assert adversary.disputed() == frozenset({"NRM-PRV-RAW"})
    assert adversary.false_claims() == frozenset({"robust z-score"})
    assert adversary.not_run == ("none",)


@pytest.mark.parametrize(
    ("old", "new", "message"),
    [
        (
            'verdict: "✓"',
            'verdict: "partial"',
            r'verdict: "partial" is not one of "✓", "✗", "not claimed"',
        ),
        (
            "criterion: NRM-STD-DOC",
            "criterion: IO-STD-INPUT",
            "'IO-STD-INPUT' is not a criterion of part",
        ),
        ("criterion: NRM-PRV-RAW", "criterion: NRM-STD-DOC", "duplicate verdict for criterion"),
        (
            "  not_run:",
            "  defects:\n    - summary: x\n  not_run:",
            r"defects\[0\]: missing key 'evidence'",
        ),
        ("  kind: review", "  kind: adversary", 'expected "review", found "adversary"'),
        ("  schema: 1", "  schema: 2", "unsupported schema 2"),
        ("  part: normalisation", "  part: io", "unknown part 'io'"),
        ("qpda:", "other:", "missing key 'qpda'"),
        ("---\ntitle", "title", "no front matter"),
    ],
)
def test_invalid_review_is_rejected(repo: Path, old: str, new: str, message: str) -> None:
    path = repo / ALPHA_RUN / "report.qmd"
    replace_in(path, old, new)
    with pytest.raises(QpdaError, match=message):
        load_review(path, load_partlist(repo))


@pytest.mark.parametrize(
    ("old", "new", "message"),
    [
        (
            'outcome: "disputed"',
            'outcome: "refuted"',
            '"refuted" is not one of "confirmed", "disputed"',
        ),
        (
            'outcome: "false claim"',
            'outcome: "wrong"',
            '"wrong" is not one of "confirmed", "false claim"',
        ),
        (
            'prompt_check: "passed"',
            'prompt_check: "maybe"',
            '"maybe" is not one of "passed", "failed"',
        ),
        ("criterion: NRM-UNC-REPORT", "criterion: UI-REP-EXPORT", "not a criterion of part"),
        ("criterion: NRM-UNC-REPORT", "criterion: NRM-STD-DOC", "duplicate check for criterion"),
    ],
)
def test_invalid_adversary_is_rejected(repo: Path, old: str, new: str, message: str) -> None:
    path = repo / ALPHA_ADVERSARY_RUN / "adversary.qmd"
    replace_in(path, old, new)
    with pytest.raises(QpdaError, match=message):
        load_adversary(path, load_partlist(repo))


def test_front_matter_must_be_closed(tmp_path: Path) -> None:
    path = tmp_path / "report.qmd"
    path.write_text("---\ntitle: x\n", encoding="utf-8")
    with pytest.raises(QpdaError, match="not closed"):
        front_matter(path)


def test_front_matter_may_end_with_dots(tmp_path: Path) -> None:
    path = tmp_path / "report.qmd"
    path.write_text("---\ntitle: x\n...\nbody\n", encoding="utf-8")
    assert front_matter(path) == {"title": "x"}


def test_empty_and_missing_reports(tmp_path: Path) -> None:
    path = tmp_path / "report.qmd"
    with pytest.raises(QpdaError, match="file not found"):
        front_matter(path)
    path.write_text("", encoding="utf-8")
    with pytest.raises(QpdaError, match="no front matter"):
        front_matter(path)
