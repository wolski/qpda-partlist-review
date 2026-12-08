"""Tests for reading partlist.yaml."""

from __future__ import annotations

from pathlib import Path

import pytest

from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.partlist import find_root, load_partlist
from support import REPO_ROOT, replace_in


def test_load_partlist_reads_parts_criteria_and_features(repo: Path) -> None:
    partlist = load_partlist(repo)
    assert partlist.part_ids() == ("normalisation", "ui")
    normalisation = partlist.part("normalisation")
    assert normalisation.criterion_ids() == ("NRM-STD-DOC", "NRM-PRV-RAW", "NRM-UNC-REPORT")
    assert normalisation.criteria[0].standards == ("G1.0", "G1.3")
    assert normalisation.criteria[2].status == "candidate"
    assert normalisation.features[0].prepaired_row == "Normalisation method choice"
    assert normalisation.features[1].prepaired_row is None
    assert normalisation.prepaired_rows == ("Normalisation method choice",)
    assert partlist.part("ui").features == ()
    assert partlist.standards_source.files == ("standards/general.Rmd",)


def test_real_partlist_is_valid() -> None:
    partlist = load_partlist(REPO_ROOT)
    assert partlist.parts
    assert all(part.criteria for part in partlist.parts)


def test_unknown_part_names_the_known_parts(repo: Path) -> None:
    with pytest.raises(QpdaError, match=r"unknown part 'io'.*normalisation, ui"):
        load_partlist(repo).part("io")


def test_find_root_walks_up_to_partlist(repo: Path) -> None:
    nested = repo / "reviews" / "alpha"
    assert find_root(nested) == repo.resolve()


def test_find_root_fails_without_partlist(tmp_path: Path) -> None:
    with pytest.raises(QpdaError, match="pass --root"):
        find_root(tmp_path)


def test_criterion_status_is_validated(repo: Path) -> None:
    replace_in(repo / "partlist.yaml", "status: agreed", "status: proposed")
    with pytest.raises(QpdaError, match='"proposed" is not one of "agreed", "candidate"'):
        load_partlist(repo)


@pytest.mark.parametrize(
    ("old", "new", "message"),
    [
        ("schema: 1", "schema: 2", "unsupported schema 2"),
        ("  - id: ui", "  - id: normalisation", "duplicate part id 'normalisation'"),
        ("id: NRM-PRV-RAW", "id: NRM-STD-DOC", "duplicate criterion id 'NRM-STD-DOC'"),
        (
            "label: median centring",
            "label: choice among several normalisation methods",
            "duplicate feature",
        ),
        ("    title: UI\n", "", "missing key 'title'"),
        ("covers: Interactive use, graphical or web.", "covers: [", "invalid YAML"),
        ("standards: [G1.0, G1.3]", "standards: G1.0", "expected a list"),
        ("standards: [G1.0, G1.3]", "standards: [1.0]", r"standards\[0\]: expected a string"),
        ("schema: 1", "schema: one", "expected an integer"),
    ],
)
def test_invalid_partlist_is_rejected(repo: Path, old: str, new: str, message: str) -> None:
    replace_in(repo / "partlist.yaml", old, new)
    with pytest.raises(QpdaError, match=message):
        load_partlist(repo)


def test_missing_partlist_is_reported(tmp_path: Path) -> None:
    with pytest.raises(QpdaError, match="file not found"):
        load_partlist(tmp_path)


def test_partlist_must_be_a_mapping(repo: Path) -> None:
    (repo / "partlist.yaml").write_text("- a list\n", encoding="utf-8")
    with pytest.raises(QpdaError, match="expected a mapping"):
        load_partlist(repo)
