"""Tests for reading the part-list manifest and its tables, declared in config/schema.sql."""

from __future__ import annotations

import shutil
from pathlib import Path

import pytest

from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.partlist import find_root, load_partlist
from support import MEDIAN_ROW, REPO_ROOT, median_row, replace_in


def test_load_partlist_reads_parts_standards_and_features(repo: Path) -> None:
    partlist = load_partlist(repo)
    assert partlist.part_ids() == ("normalisation", "ui")
    normalisation = partlist.part("normalisation")
    assert normalisation.standard_codes() == ("G1.0", "G1.3", "NRM-PRV-RAW", "NRM-UNC-REPORT")
    g10, _, raw, _ = normalisation.standards
    assert (g10.source, g10.location, g10.statement) == (
        "rOpenSci",
        "standards/general.md#L3",
        None,
    )
    assert (raw.source, raw.family, raw.location) == ("QPDA", "PRV", None)
    assert raw.statement == "Unnormalised values are kept alongside normalised ones."
    assert [f.code for f in partlist.families if f.status == "candidate"] == ["REP", "UNC"]
    assert normalisation.features[0].prepaired_row == "Normalisation method choice"
    assert normalisation.features[1].prepaired_row is None
    assert partlist.part("ui").features == ()
    assert partlist.standards_source.files == ("standards/general.Rmd",)
    assert [table.name for table in partlist.tables] == [
        "parts",
        "families",
        "standards",
        "part_standards",
        "features",
        "feature_terms",
    ]


def test_real_partlist_is_valid() -> None:
    partlist = load_partlist(REPO_ROOT)
    assert all(part.standards for part in partlist.parts)
    sources = {standard.source for part in partlist.parts for standard in part.standards}
    assert sources == {"rOpenSci", "QPDA"}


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
        ("risky", "", r"features\.tsv:3: CHECK constraint failed: class IN"),
        ("unsafe", "", r"features\.tsv:3: CHECK constraint failed: \(class = 'standard'\)"),
        ("standard", "Use with care.", r"CHECK constraint failed: \(class = 'standard'\)"),
    ],
)
def test_invalid_feature_class_is_rejected(
    repo: Path, feature_class: str, caution: str, message: str
) -> None:
    replace_in(repo / "config/features.tsv", MEDIAN_ROW, median_row(feature_class, caution, ""))
    with pytest.raises(QpdaError, match=message):
        load_partlist(repo)


@pytest.mark.parametrize(
    ("file", "old", "new", "message"),
    [
        ("partlist.yaml", "schema: 3", "schema: 2", "unsupported schema 2"),
        ("partlist.yaml", "schema: 3", "schema: one", "expected an integer"),
        (
            "parts.tsv",
            "ui\tUI",
            "normalisation\tUI",
            r"parts\.tsv:3: UNIQUE constraint failed: parts\.id",
        ),
        (
            "parts.tsv",
            "ui\tUI\t",
            "ui\t\t",
            r"parts\.tsv:3: NOT NULL constraint failed: parts\.title",
        ),
        ("families.tsv", "\tcandidate\t", "\tproposed\t", "CHECK constraint failed: status IN"),
        (
            "standards.tsv",
            "G1.3\trOpenSci",
            "G1.0\trOpenSci",
            r"standards\.tsv:3: UNIQUE constraint failed: standards\.code",
        ),
        ("standards.tsv", "G1.3\trOpenSci", "G1.3\tCRAN", "CHECK constraint failed: source IN"),
        (
            "standards.tsv",
            "standards/general.md#L4",
            "",
            r"standards\.tsv:3: CHECK constraint failed",
        ),
        (
            "standards.tsv",
            "\tPRV\t",
            "\tXYZ\t",
            r"standards\.tsv:4: family 'XYZ' is not in families",
        ),
        (
            "part_standards.tsv",
            "ui\tUI-REP-EXPORT",
            "nowhere\tUI-REP-EXPORT",
            r"part_standards\.tsv:6: part 'nowhere' is not in parts",
        ),
        (
            "part_standards.tsv",
            "normalisation\tG1.3",
            "normalisation\tG9.9",
            r"part_standards\.tsv:3: standard 'G9\.9' is not in standards",
        ),
        (
            "part_standards.tsv",
            "normalisation\tG1.3",
            "normalisation\tG1.0",
            "UNIQUE constraint failed: part_standards",
        ),
        (
            "features.tsv",
            "\tmedian centring\t",
            "\tchoice among several normalisation methods\t",
            "UNIQUE constraint failed: features.part, features.label",
        ),
        (
            "features.tsv",
            "median_centring\t",
            "normalisation_choice\t",
            "UNIQUE constraint failed: features.id",
        ),
        (
            "features.tsv",
            "normalisation\tmedian_centring",
            "nowhere\tmedian_centring",
            r"features\.tsv:3: part 'nowhere' is not in parts",
        ),
        (
            "features.tsv",
            "normalisation\tmedian_centring\tmedian centring",
            "normalisation\tmedian_centring\t",
            "NOT NULL constraint failed: features.label",
        ),
        (
            "features.tsv",
            "part\tid\t",
            "part\tkey\t",
            "expected the tab-separated columns part, id",
        ),
        (
            "features.tsv",
            MEDIAN_ROW,
            "\tmedian centring\t\tstandard",
            r"features\.tsv:3: expected 8 cells, found 5",
        ),
    ],
)
def test_invalid_partlist_is_rejected(
    repo: Path, file: str, old: str, new: str, message: str
) -> None:
    replace_in(repo / "config" / file, old, new)
    with pytest.raises(QpdaError, match=message):
        load_partlist(repo)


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
        ("maxlfq\t", "nowhere\t", r"feature_terms\.tsv:\d+: feature 'nowhere' is not in features"),
        (
            "R8Y2pCA0SWM8tL7WuES2vzl\texact",
            "R8Y2pCA0SWM8tL7WuES2vzl\tsame",
            "CHECK constraint failed: relation IN",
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
    with pytest.raises(QpdaError, match="UNIQUE constraint failed: feature_terms"):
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


@pytest.mark.parametrize("name", ["schema.sql", "part_standards.tsv"])
def test_missing_schema_or_table_is_reported(repo: Path, name: str) -> None:
    (repo / "config" / name).unlink()
    with pytest.raises(QpdaError, match=rf"{name.replace('.', r'\.')}: file not found"):
        load_partlist(repo)
