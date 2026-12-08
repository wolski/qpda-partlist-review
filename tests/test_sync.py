"""Tests for rendering docs/ and the skill references from partlist.yaml."""

from __future__ import annotations

import shutil
from pathlib import Path

from qpda_partlist_review.sync import SKILLS, sync
from support import REPO_ROOT, replace_in


def test_sync_writes_docs_and_skill_references(repo: Path) -> None:
    written = sync(repo)
    for skill in SKILLS:
        references = repo / "skills" / skill / "references"
        assert (references / "partlist.yaml").read_bytes() == (repo / "partlist.yaml").read_bytes()
        assert (references / "standards" / "general.md").is_file()
        assert (references / "criteria.md").is_file()
    assert len(written) == 3 + 2 * 5
    assert sync(repo, check=True) == []


def test_skill_references_are_compact_lists(repo: Path) -> None:
    sync(repo)
    references = repo / "skills" / "qpda-review" / "references"
    parts = (references / "partlist.md").read_text(encoding="utf-8")
    assert "## Normalisation\n\n- id: `normalisation`\n" in parts
    assert "- criteria: NRM-STD-DOC, NRM-PRV-RAW, NRM-UNC-REPORT\n" in parts
    assert "- PrePAIReD rows: Normalisation method choice\n" in parts
    criteria = (references / "criteria.md").read_text(encoding="utf-8")
    assert (
        "- NRM-STD-DOC (STD, agreed): Each method is documented with a primary reference. "
        "Standards: G1.0, G1.3.\n"
    ) in criteria
    assert "- UI-REP-EXPORT (REP, candidate): " in criteria
    assert "Standards: none." in criteria
    features = (references / "features.md").read_text(encoding="utf-8")
    assert (
        "- choice among several normalisation methods; PrePAIReD row: Normalisation method choice\n"
        in features
    )
    assert "## UI\n\n- none\n" in features


def test_docs_pages_are_tables_for_readers(repo: Path) -> None:
    sync(repo)
    parts = (repo / "docs" / "partlist.md").read_text(encoding="utf-8")
    assert parts.startswith("# Parts\n\n<!-- Rendered from partlist.yaml")
    assert (
        "| Normalisation (`normalisation`) | Making intensities comparable across samples. "
        "| [3](criteria.md#normalisation) | [2](features.md#normalisation) |"
    ) in parts
    assert "| Normalisation | Normalisation method choice |" in parts
    assert "at commit `abcdef0` (CC0-1.0)" in parts
    criteria = (repo / "docs" / "criteria.md").read_text(encoding="utf-8")
    assert "| STD | rOpenSci statistical software standards |" in criteria
    assert "| REP | Reproducibility: " in criteria
    assert "| UNB |" not in criteria
    assert (
        "| NRM-STD-DOC | Each method is documented with a primary reference. | G1.0, G1.3 |"
        in criteria
    )
    assert "| UI-REP-EXPORT (candidate) | " in criteria
    features = (repo / "docs" / "features.md").read_text(encoding="utf-8")
    assert (
        "| choice among several normalisation methods | Normalisation method choice |" in features
    )
    assert "| median centring |  |" in features
    assert "## UI\n\nNo feature rows yet.\n" in features


def test_check_reports_drift_without_writing(repo: Path) -> None:
    sync(repo)
    replace_in(repo / "partlist.yaml", "title: UI", "title: User interface")
    drift = sync(repo, check=True)
    assert repo / "docs" / "partlist.md" in drift
    assert repo / "skills" / "qpda-review" / "references" / "partlist.yaml" in drift
    assert "title: UI" in (
        repo / "skills" / "qpda-review" / "references" / "partlist.yaml"
    ).read_text(encoding="utf-8")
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
    shutil.copyfile(REPO_ROOT / "partlist.yaml", copy / "partlist.yaml")
    shutil.copytree(REPO_ROOT / "standards", copy / "standards")
    sync(copy)
    assert sync(copy, check=True) == []


def test_repository_has_no_drift() -> None:
    """Fails when partlist.yaml or standards/ changed without running ``qpda sync``."""
    assert sync(REPO_ROOT, check=True) == []
