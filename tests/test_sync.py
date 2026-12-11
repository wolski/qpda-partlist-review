"""Tests for rendering docs/ and the skill references from the part list."""

from __future__ import annotations

import shutil
from pathlib import Path

import pytest

from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.sync import SKILLS, sync
from support import MEDIAN_ROW, REPO_ROOT, median_row, replace_in


def test_sync_writes_docs_and_skill_references(repo: Path) -> None:
    written = sync(repo)
    for skill in SKILLS:
        references = repo / "skills" / skill / "references"
        assert (references / "standards" / "general.md").is_file()
        assert (references / "partlist.md").is_file()
    assert len(written) == 3 + 1 + 2 * 2  # three pages, one chapter page, two files per skill
    assert sync(repo, check=True) == []


def test_both_skills_get_the_same_partlist_reference(repo: Path) -> None:
    sync(repo)
    reviewer, adversary = [
        repo / "skills" / skill / "references" / "partlist.md" for skill in SKILLS
    ]
    parts = reviewer.read_text(encoding="utf-8")
    assert adversary.read_text(encoding="utf-8") == parts
    assert "## Normalisation\n\n- id: `normalisation`\n" in parts
    assert (
        "- **Normalisation method documentation** (`NRM-STD-DOC`) (STD, agreed): Each method is documented with a primary reference. "
        "Standards: [G1.0](standards/general.md#L3), [G1.3](standards/general.md#L4).\n"
    ) in parts
    assert "- **Reuse of interface settings** (`UI-REP-EXPORT`) (REP, candidate): " in parts
    assert "Standards: none." in parts
    assert (
        "### Feature rows\n\n- choice among several normalisation methods\n- median centring\n"
    ) in parts
    assert parts.endswith("### Feature rows\n\nNo feature rows.\n")


def test_docs_pages_are_tables_for_readers(repo: Path) -> None:
    sync(repo)
    parts = (repo / "docs" / "partlist.md").read_text(encoding="utf-8")
    assert parts.startswith("# Parts\n\n<!-- Rendered from config/partlist.yaml")
    assert (
        "| Normalisation (`normalisation`) | Making intensities comparable across samples. "
        "| [3](criteria.md#normalisation) | [2](features.md#normalisation) |"
    ) in parts
    assert "| Normalisation | Normalisation method choice |" in parts
    assert "at commit `abcdef0` (CC0-1.0)" in parts
    criteria = (repo / "docs" / "criteria.md").read_text(encoding="utf-8")
    assert criteria.startswith("# QPDA review criteria\n")
    assert "| QPDA review criterion | Met when | Standard |" in criteria
    assert "| STD | rOpenSci statistical software standards |" in criteria
    assert "| REP | Reproducibility: " in criteria
    assert "| UNB |" not in criteria
    assert (
        "| **Normalisation method documentation** (`NRM-STD-DOC`) | Each method is documented with a primary reference. | "
        "[G1.0 · Primary reference](ropensci-general.md#G1_0), "
        "[G1.3 · Statistical terminology](ropensci-general.md#G1_3) |"
    ) in criteria
    assert (
        "| **Retention of unnormalised values** (`NRM-PRV-RAW`) | Unnormalised values are kept alongside normalised ones. "
        "| [QPDA standard](qpda-standards.md#nrm-prv-raw) |" in criteria
    )
    assert "| **Reuse of interface settings** (`UI-REP-EXPORT`) (candidate) | " in criteria
    features = (repo / "docs" / "features.md").read_text(encoding="utf-8")
    assert (
        "| choice among several normalisation methods | Normalisation method choice |" in features
    )
    assert "| median centring |  |" in features
    assert "## UI\n\nNo feature rows yet.\n" in features


def test_features_page_marks_disputed_and_unsafe_rows(repo: Path) -> None:
    replace_in(
        repo / "config/features.tsv",
        MEDIAN_ROW,
        median_row("disputed", "Assumes few changes.", "10.1/x"),
    )
    sync(repo)
    features = (repo / "docs" / "features.md").read_text(encoding="utf-8")
    assert "| Feature | Class | Caution | Row in the PrePAIReD table |" in features
    assert "| choice among several normalisation methods |  |  | Normalisation method choice |" in (
        features
    )
    assert (
        "| median centring | disputed | Assumes few changes. [10.1/x](https://doi.org/10.1/x) |  |"
        in features
    )


def test_sync_requires_a_local_entry_for_each_cited_standard(repo: Path) -> None:
    replace_in(repo / "standards/general.md", "[**G1.3**]{#G1_3}", "G1.3")
    with pytest.raises(QpdaError, match=r"standards missing from standards/: G1\.3"):
        sync(repo)


def test_check_reports_drift_without_writing(repo: Path) -> None:
    sync(repo)
    replace_in(repo / "config/features.tsv", "median centring", "mean centring")
    drift = sync(repo, check=True)
    assert set(drift) == {
        repo / "docs" / "features.md",
        *(repo / "skills" / skill / "references" / "partlist.md" for skill in SKILLS),
    }
    assert all("median centring" in path.read_text(encoding="utf-8") for path in drift)
    sync(repo)
    assert sync(repo, check=True) == []


def test_stale_standards_copies_are_removed(repo: Path) -> None:
    sync(repo)
    stale = repo / "skills" / "qpda-review" / "references" / "standards" / "bayesian.md"
    stale.write_text("old", encoding="utf-8")
    assert sync(repo, check=True) == [stale]
    assert sync(repo) == [stale]
    assert not stale.exists()


def test_real_partlist_renders_without_drift_in_a_copy(tmp_path: Path) -> None:
    copy = tmp_path / "repo"
    copy.mkdir()
    shutil.copytree(REPO_ROOT / "config", copy / "config")
    shutil.copytree(REPO_ROOT / "standards", copy / "standards")
    sync(copy)
    assert sync(copy, check=True) == []


def test_repository_has_no_drift() -> None:
    """Fails when the part list or standards changed without running ``qpda sync``."""
    assert sync(REPO_ROOT, check=True) == []


def test_vendored_chapters_become_guide_pages_with_anchors(repo: Path) -> None:
    sync(repo)
    page = (repo / "docs" / "ropensci-general.md").read_text(encoding="utf-8")
    assert page.startswith("<!-- Rendered from standards/general.md by `qpda sync`. -->\n\n# ")
    assert "at commit [`abcdef0`](" in page
    assert '<a id="G1_0"></a>**G1.0**' in page
    assert "]{#" not in page


def test_pages_naming_the_standards_cite_the_book(repo: Path) -> None:
    sync(repo)
    for name in ("partlist.md", "criteria.md", "ropensci-general.md"):
        page = (repo / "docs" / name).read_text(encoding="utf-8")
        assert "by Mark Padgham, Noam Ross et al." in page, name
        assert "(https://doi.org/10.5281/zenodo.5556755)" in page, name
