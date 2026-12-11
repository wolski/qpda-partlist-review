"""Tests for rendering docs/ and the skill references from the part list."""

from __future__ import annotations

import shutil
from pathlib import Path

import pytest

from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.sync import SKILLS, sync
from support import REPO_ROOT, replace_in


def test_sync_writes_standards_pages_and_skill_references(repo: Path) -> None:
    written = sync(repo)
    for skill in SKILLS:
        references = repo / "skills" / skill / "references"
        assert (references / "standards" / "general.md").is_file()
        assert (references / "config" / "qpda-standards.md").is_file()
        assert (references / "partlist.md").is_file()
    assert len(written) == 1 + 2 * 3  # one chapter page, three files per skill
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
        "### Standards\n\n"
        "- `G1.0` Primary reference: rOpenSci, [standards/general.md#L3](standards/general.md#L3).\n"
        "- `G1.3` Statistical terminology: rOpenSci, [standards/general.md#L4](standards/general.md#L4).\n"
        "- `NRM-PRV-RAW` Retention of unnormalised values: QPDA, "
        "[config/qpda-standards.md#L9](config/qpda-standards.md#L9).\n"
    ) in parts
    assert (
        "### Feature rows\n\n- choice among several normalisation methods\n- median centring\n"
    ) in parts
    assert parts.endswith("### Feature rows\n\nNo feature rows.\n")


def test_sync_requires_each_location_to_hold_its_standard(repo: Path) -> None:
    replace_in(repo / "standards/general.md", "[**G1.3**]{#G1_3}", "G1.3")
    with pytest.raises(QpdaError, match=r"G1\.3 at standards/general\.md#L4 \(found at None\)"):
        sync(repo)
    replace_in(repo / "standards/general.md", "G1.3", "[**G1.3**]{#G1_3}")
    replace_in(repo / "config/standards.tsv", "general.md#L4", "general.md#L9")
    with pytest.raises(
        QpdaError, match=r"G1\.3 at standards/general\.md#L9 \(found at standards/general\.md#L4\)"
    ):
        sync(repo)
    replace_in(repo / "config/standards.tsv", "general.md#L9", "general.md#L4")
    replace_in(repo / "config/standards.tsv", "qpda-standards.md#L9", "qpda-standards.md#L10")
    with pytest.raises(
        QpdaError,
        match=r"NRM-PRV-RAW at config/qpda-standards\.md#L10 \(found at config/qpda-standards\.md#L9\)",
    ):
        sync(repo)


def test_check_reports_drift_without_writing(repo: Path) -> None:
    sync(repo)
    replace_in(repo / "config/features.tsv", "median centring", "mean centring")
    drift = sync(repo, check=True)
    assert set(drift) == {
        repo / "skills" / skill / "references" / "partlist.md" for skill in SKILLS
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


def test_standards_pages_cite_the_book(repo: Path) -> None:
    sync(repo)
    page = (repo / "docs" / "ropensci-general.md").read_text(encoding="utf-8")
    assert "by Mark Padgham, Noam Ross et al." in page
    assert "(https://doi.org/10.5281/zenodo.5556755)" in page
