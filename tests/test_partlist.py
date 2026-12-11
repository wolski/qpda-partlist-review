"""Tests for reading the part-list manifest and its tables."""

from __future__ import annotations

import shutil
from pathlib import Path

import pytest

from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.partlist import find_root, load_partlist
from support import MEDIAN_ROW, REPO_ROOT, median_row, replace_in


def test_load_partlist_reads_parts_criteria_and_features(repo: Path) -> None:
    partlist = load_partlist(repo)
    assert partlist.part_ids() == ("normalisation", "ui")
    normalisation = partlist.part("normalisation")
    assert normalisation.criterion_ids() == ("NRM-STD-DOC", "NRM-PRV-RAW", "NRM-UNC-REPORT")
    assert normalisation.criteria[0].standards == ("G1.0", "G1.3")
    assert normalisation.criteria[2].status == "candidate"
    assert [c.family for c in normalisation.criteria] == ["STD", "PRV", "UNC"]
    assert normalisation.retired_criteria == ()
    assert normalisation.features[0].prepaired_row == "Normalisation method choice"
    assert normalisation.features[1].prepaired_row is None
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
        repo / "config/features.tsv",
        MEDIAN_ROW,
        median_row("disputed", "Assumes few changes.", "10.1/x; 10.1/y"),
    )
    choice, median = load_partlist(repo).part("normalisation").features
    assert (choice.id, choice.feature_class, choice.caution) == (
        "normalisation_choice",
        "standard",
        None,
    )
    assert choice.references == ()
    assert (median.feature_class, median.caution) == ("disputed", "Assumes few changes.")
    assert median.references == ("10.1/x", "10.1/y")


@pytest.mark.parametrize(
    ("feature_class", "caution", "message"),
    [
        ("risky", "", 'class: "risky" is not one of'),
        ("unsafe", "", "caution is required exactly for disputed and unsafe rows"),
        ("standard", "Use with care.", "caution is required exactly for disputed and unsafe"),
    ],
)
def test_invalid_feature_class_is_rejected(
    repo: Path, feature_class: str, caution: str, message: str
) -> None:
    replace_in(repo / "config/features.tsv", MEDIAN_ROW, median_row(feature_class, caution, ""))
    with pytest.raises(QpdaError, match=message):
        load_partlist(repo)


@pytest.mark.parametrize(
    ("old", "new", "message"),
    [
        (
            "\tmedian centring\t",
            "\tchoice among several normalisation methods\t",
            "duplicate feature label",
        ),
        (
            "median_centring\t",
            "normalisation_choice\t",
            "duplicate feature id 'normalisation_choice'",
        ),
        ("normalisation\tmedian_centring", "nowhere\tmedian_centring", "unknown part nowhere"),
        ("normalisation\tmedian_centring", "normalisation\t", "needs an id and a label"),
        ("part\tid\t", "part\tkey\t", "expected the tab-separated columns part, id"),
        (
            MEDIAN_ROW,
            "\tmedian centring\t\tstandard",
            r"features\.tsv:3: expected 8 cells, found 5",
        ),
    ],
)
def test_invalid_features_table_is_rejected(repo: Path, old: str, new: str, message: str) -> None:
    replace_in(repo / "config/features.tsv", old, new)
    with pytest.raises(QpdaError, match=message):
        load_partlist(repo)


def test_retired_criteria_leave_the_criteria_of_their_part(repo: Path) -> None:
    replace_in(
        repo / "config/criteria.tsv",
        "NRM-PRV-RAW\tRetention of unnormalised values\tagreed",
        "NRM-PRV-RAW\tRetention of unnormalised values\tretired",
    )
    normalisation = load_partlist(repo).part("normalisation")
    assert normalisation.criterion_ids() == ("NRM-STD-DOC", "NRM-UNC-REPORT")
    assert normalisation.retired_criteria == ("NRM-PRV-RAW",)


def test_a_feature_cannot_link_to_an_unknown_snapshot(repo: Path) -> None:
    with (repo / "config/feature_terms.tsv").open("a", encoding="utf-8") as stream:
        stream.write("median_centring\tmissing-snapshot\tmissing-term\texact\n")
    with pytest.raises(QpdaError, match="unknown vocabulary snapshot 'missing-snapshot'"):
        load_partlist(repo)


@pytest.mark.parametrize(
    ("old", "new", "message"),
    [
        (
            "R8Y2pCA0SWM8tL7WuES2vzl",
            "missing-term",
            "unknown term 'missing-term' in 'psi-quant-overlap'",
        ),
        ("maxlfq\t", "nowhere\t", "feature_terms.tsv: unknown feature nowhere"),
        (
            "R8Y2pCA0SWM8tL7WuES2vzl\texact",
            "R8Y2pCA0SWM8tL7WuES2vzl\tsame",
            'relation: "same" is not one of',
        ),
    ],
)
def test_invalid_feature_term_link_is_rejected(
    tmp_path: Path, old: str, new: str, message: str
) -> None:
    shutil.copytree(REPO_ROOT / "config", tmp_path / "config")
    replace_in(tmp_path / "config/feature_terms.tsv", old, new)
    with pytest.raises(QpdaError, match=message):
        load_partlist(tmp_path)


def test_a_feature_links_each_term_once(tmp_path: Path) -> None:
    shutil.copytree(REPO_ROOT / "config", tmp_path / "config")
    terms = tmp_path / "config/feature_terms.tsv"
    content = terms.read_text(encoding="utf-8")
    maxlfq = next(line for line in content.splitlines() if line.startswith("maxlfq\t"))
    terms.write_text(f"{content}{maxlfq}\n", encoding="utf-8")
    with pytest.raises(QpdaError, match="duplicate PSI term reference"):
        load_partlist(tmp_path)


def test_unknown_part_names_the_known_parts(repo: Path) -> None:
    with pytest.raises(QpdaError, match=r"unknown part 'io'.*normalisation, ui"):
        load_partlist(repo).part("io")


def test_find_root_walks_up_to_partlist(repo: Path) -> None:
    for nested in (repo / "reviews" / "alpha", repo / "config"):
        assert find_root(nested) == repo.resolve()


def test_find_root_fails_without_partlist(tmp_path: Path) -> None:
    with pytest.raises(QpdaError, match="pass --root"):
        find_root(tmp_path)


def test_criterion_status_is_validated(repo: Path) -> None:
    replace_in(repo / "config/criteria.tsv", "\tagreed\t", "\tproposed\t")
    with pytest.raises(
        QpdaError, match='"proposed" is not one of "agreed", "candidate", "retired"'
    ):
        load_partlist(repo)


@pytest.mark.parametrize(
    ("file", "old", "new", "message"),
    [
        ("partlist.yaml", "schema: 2", "schema: 3", "unsupported schema 3"),
        ("partlist.yaml", "schema: 2", "schema: one", "expected an integer"),
        ("parts.tsv", "ui\tUI", "normalisation\tUI", "duplicate part id 'normalisation'"),
        ("parts.tsv", "ui\tUI\t", "ui\t\t", "needs an id, a title and what it covers"),
        ("criteria.tsv", "NRM-PRV-RAW", "NRM-STD-DOC", "duplicate criterion id 'NRM-STD-DOC'"),
        (
            "criteria.tsv",
            "ui\tUI-REP-EXPORT",
            "nowhere\tUI-REP-EXPORT",
            r"criteria\.tsv:5: unknown part 'nowhere'",
        ),
        ("criteria.tsv", "UI-REP-EXPORT", "UI-EXPORT", "is not <PART>-<FAMILY>-<NAME>"),
        (
            "criteria.tsv",
            "\tReported uncertainty is calibrated and documented.",
            "\t",
            "needs a statement",
        ),
        (
            "criteria.tsv",
            "documentation\tagreed",
            "documentation\tretired",
            "NRM-STD-DOC is retired and cites no standard",
        ),
        (
            "criterion_standards.tsv",
            "NRM-STD-DOC\tG1.3",
            "NRM-GONE\tG1.3",
            r"criterion_standards\.tsv:3: unknown criterion 'NRM-GONE'",
        ),
        (
            "criterion_standards.tsv",
            "NRM-STD-DOC\tG1.3",
            "NRM-STD-DOC\tG9.9",
            "unknown standard 'G9.9'",
        ),
        (
            "criterion_standards.tsv",
            "NRM-STD-DOC\tG1.3",
            "NRM-STD-DOC\tG1.0",
            "duplicate standard 'G1.0'",
        ),
        (
            "standards.tsv",
            "G1.3\trOpenSci",
            "G1.0\trOpenSci",
            "duplicate standard code 'G1.0'",
        ),
        (
            "standards.tsv",
            "G1.3\trOpenSci",
            "G1.3\tCRAN",
            'source: "CRAN" is not one of "rOpenSci", "QPDA"',
        ),
        (
            "standards.tsv",
            "code\tsource\tlabel",
            "code\tsource\tname",
            "expected the tab-separated columns code, source, label",
        ),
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


def test_parts_table_controls_part_order(repo: Path) -> None:
    parts = repo / "config/parts.tsv"
    header, normalisation, ui = parts.read_text(encoding="utf-8").splitlines()
    parts.write_text(f"{header}\n{ui}\n{normalisation}\n", encoding="utf-8")
    assert load_partlist(repo).part_ids() == ("ui", "normalisation")


def test_missing_table_is_reported(repo: Path) -> None:
    (repo / "config/criteria.tsv").unlink()
    with pytest.raises(QpdaError, match=r"criteria\.tsv: file not found"):
        load_partlist(repo)
