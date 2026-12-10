"""Tests for reading the part-list manifest and its part files."""

from __future__ import annotations

import shutil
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
    for part in partlist.parts:
        for criterion in part.criteria:
            assert criterion.title, criterion.id
            assert set(criterion.standards) <= partlist.standards_source.labels.keys()


def test_feature_metadata_resolves_to_the_pinned_catalog() -> None:
    partlist = load_partlist(REPO_ROOT)
    feature = next(f for f in partlist.part("summarisation").features if f.id == "maxlfq")
    assert (
        feature.description
        == "Summarises peptide intensities into protein abundances using MaxLFQ."
    )
    (ref,) = feature.psi_terms
    assert ref.relation == "exact"
    assert ref.term.label == "MaxLFQ"
    assert ref.term.parents == "UserAppliedAggregation"
    assert ref.term.psi_ms_relation == "related"


def test_feature_rows_carry_a_class_caution_and_references(repo: Path) -> None:
    replace_in(
        repo / "config/parts/normalisation.yaml",
        "  - label: median centring",
        "  - label: median centring\n    class: disputed\n    caution: Assumes few changes.\n"
        "    references: [10.1/x]",
    )
    choice, median = load_partlist(repo).part("normalisation").features
    assert (choice.feature_class, choice.caution, choice.references) == ("standard", None, ())
    assert (median.feature_class, median.caution) == ("disputed", "Assumes few changes.")
    assert median.references == ("10.1/x",)


@pytest.mark.parametrize(
    ("addition", "message"),
    [
        ("\n    class: risky", "is not one of"),
        ("\n    class: unsafe", "caution is required exactly for disputed and unsafe rows"),
        ("\n    caution: Use with care.", "caution is required exactly for disputed and unsafe"),
    ],
)
def test_invalid_feature_class_is_rejected(repo: Path, addition: str, message: str) -> None:
    replace_in(
        repo / "config/parts/normalisation.yaml",
        "  - label: median centring",
        f"  - label: median centring{addition}",
    )
    with pytest.raises(QpdaError, match=message):
        load_partlist(repo)


def test_a_retired_criterion_cannot_stay_a_criterion(repo: Path) -> None:
    replace_in(
        repo / "config/parts/normalisation.yaml",
        "criteria:\n",
        "retired_criteria: [NRM-PRV-RAW]\ncriteria:\n",
    )
    with pytest.raises(QpdaError, match="NRM-PRV-RAW still a criterion"):
        load_partlist(repo)


def test_a_feature_cannot_link_to_an_unknown_snapshot(repo: Path) -> None:
    part = repo / "config/parts/normalisation.yaml"
    replace_in(
        part,
        "  - label: median centring",
        """  - label: median centring
    psi_terms:
      - snapshot: missing-snapshot
        term_id: missing-term
        relation: exact""",
    )
    with pytest.raises(QpdaError, match="unknown vocabulary snapshot 'missing-snapshot'"):
        load_partlist(repo)


def test_a_feature_cannot_link_to_an_unknown_term(tmp_path: Path) -> None:
    shutil.copytree(REPO_ROOT / "config", tmp_path / "config")
    replace_in(
        tmp_path / "config/parts/summarisation.yaml",
        "term_id: R8Y2pCA0SWM8tL7WuES2vzl",
        "term_id: missing-term",
    )
    with pytest.raises(QpdaError, match="unknown term 'missing-term' in 'psi-quant-overlap'"):
        load_partlist(tmp_path)


def test_unknown_part_names_the_known_parts(repo: Path) -> None:
    with pytest.raises(QpdaError, match=r"unknown part 'io'.*normalisation, ui"):
        load_partlist(repo).part("io")


def test_find_root_walks_up_to_partlist(repo: Path) -> None:
    for nested in (repo / "reviews" / "alpha", repo / "config" / "parts"):
        assert find_root(nested) == repo.resolve()


def test_find_root_fails_without_partlist(tmp_path: Path) -> None:
    with pytest.raises(QpdaError, match="pass --root"):
        find_root(tmp_path)


def test_criterion_status_is_validated(repo: Path) -> None:
    replace_in(repo / "config/parts/normalisation.yaml", "status: agreed", "status: proposed")
    with pytest.raises(QpdaError, match='"proposed" is not one of "agreed", "candidate"'):
        load_partlist(repo)


@pytest.mark.parametrize(
    ("file", "old", "new", "message"),
    [
        ("partlist.yaml", "schema: 1", "schema: 2", "unsupported schema 2"),
        ("parts/ui.yaml", "id: ui", "id: normalisation", "duplicate part id 'normalisation'"),
        (
            "parts/normalisation.yaml",
            "id: NRM-PRV-RAW",
            "id: NRM-STD-DOC",
            "duplicate criterion id 'NRM-STD-DOC'",
        ),
        (
            "parts/normalisation.yaml",
            "label: median centring",
            "label: choice among several normalisation methods",
            "duplicate feature",
        ),
        ("parts/ui.yaml", "title: UI\n", "", "missing key 'title'"),
        (
            "parts/ui.yaml",
            "covers: Interactive use, graphical or web.",
            "covers: [",
            "invalid YAML",
        ),
        (
            "parts/normalisation.yaml",
            "standards: [G1.0, G1.3]",
            "standards: G1.0",
            "expected a list",
        ),
        (
            "parts/normalisation.yaml",
            "standards: [G1.0, G1.3]",
            "standards: [1.0]",
            r"standards\[0\]: expected a string",
        ),
        ("partlist.yaml", "schema: 1", "schema: one", "expected an integer"),
    ],
)
def test_invalid_partlist_is_rejected(
    repo: Path, file: str, old: str, new: str, message: str
) -> None:
    replace_in(repo / "config" / file, old, new)
    with pytest.raises(QpdaError, match=message):
        load_partlist(repo)


def test_missing_partlist_is_reported(tmp_path: Path) -> None:
    with pytest.raises(QpdaError, match="file not found"):
        load_partlist(tmp_path)


def test_partlist_must_be_a_mapping(repo: Path) -> None:
    (repo / "config/partlist.yaml").write_text("- a list\n", encoding="utf-8")
    with pytest.raises(QpdaError, match="expected a mapping"):
        load_partlist(repo)


def test_manifest_controls_part_order_and_names_missing_parts(repo: Path) -> None:
    manifest = repo / "config/partlist.yaml"
    replace_in(
        manifest,
        "- parts/normalisation.yaml\n  - parts/ui.yaml",
        "- parts/ui.yaml\n  - parts/normalisation.yaml",
    )
    assert load_partlist(repo).part_ids() == ("ui", "normalisation")
    replace_in(manifest, "parts/ui.yaml", "parts/missing.yaml")
    with pytest.raises(QpdaError, match=r"parts/missing\.yaml: file not found"):
        load_partlist(repo)
