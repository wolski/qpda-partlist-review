"""Tests for the JSON export the viewer reads."""

from __future__ import annotations

import json
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import jsonschema

from qpda_partlist_review.export import EXPORT_FILE, export_data, write_export
from support import ALPHA_ADVERSARY_RUN, ALPHA_RUN, MEDIAN_ROW, REPO_ROOT, median_row, replace_in

SCHEMA = REPO_ROOT / "schema" / "qpdac.schema.json"

NOW = datetime(2026, 12, 10, 17, 0, tzinfo=UTC)


def _export(repo: Path) -> dict[str, Any]:
    return json.loads(json.dumps(export_data(repo, now=NOW), ensure_ascii=False))


def _score(data: dict[str, Any], model: str | None, tool: str, part: str | None) -> dict[str, Any]:
    (score,) = [
        s for s in data["scores"] if (s["model"], s["tool"], s["part"]) == (model, tool, part)
    ]
    return score


def test_export_matches_the_schema(repo: Path) -> None:
    replace_in(
        repo / "config/features.tsv", MEDIAN_ROW, median_row("unsafe", "Breaks the test.", "10.1/x")
    )
    data = _export(repo)
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    jsonschema.validate(data, schema, cls=jsonschema.Draft202012Validator)
    assert data["build"] == {"commit": None, "dirty": None, "generated": "2026-12-10T17:00:00Z"}
    g10 = next(s for s in data["standards"] if s["code"] == "G1.0")
    assert (g10["source"], g10["location"]) == ("rOpenSci", "standards/general.md#L3")
    assert data["parts"][0]["standards"] == ["G1.0", "G1.3", "NRM-PRV-RAW", "NRM-UNC-REPORT"]
    choice, median = data["parts"][0]["features"]
    assert (choice["class"], choice["caution"], choice["references"]) == ("standard", None, [])
    assert (median["class"], median["caution"], median["references"]) == (
        "unsafe",
        "Breaks the test.",
        ["10.1/x"],
    )


def test_scores_count_y_verdicts_per_model_tool_and_part(repo: Path) -> None:
    data = _export(repo)
    assert _score(data, None, "alpha", "normalisation") == {
        "model": None,
        "tool": "alpha",
        "part": "normalisation",
        "ticks": 5,
        "votes": 8,
        "percent": 63,
        "level": 3,
    }
    alpha_claude = _score(data, "claude-code-claude-opus-4-1", "alpha", None)
    assert (alpha_claude["ticks"], alpha_claude["votes"]) == (2, 4)
    assert (alpha_claude["percent"], alpha_claude["level"]) == (50, 2)
    assert _score(data, None, "beta", None)["percent"] == 33


def test_runs_carry_verdicts_features_and_adversary_findings(repo: Path) -> None:
    data = _export(repo)
    (run,) = [r for r in data["runs"] if r["report"] == f"{ALPHA_RUN.as_posix()}/report.md"]
    disputed = {v["standard"]: v["disputed"] for v in run["verdicts"]}
    assert disputed == {"G1.0": False, "G1.3": False, "NRM-PRV-RAW": True, "NRM-UNC-REPORT": False}
    features = {f["label"]: f for f in run["features"]}
    assert features["median centring"]["name"] == "normalise"
    assert features["robust z-score"]["proposed"] is True
    assert features["robust z-score"]["false_claim"] is True
    (adversary,) = run["adversaries"]
    assert adversary["report"] == f"{ALPHA_ADVERSARY_RUN.as_posix()}/adversary.md"
    assert adversary["findings"][0] == "1 of 4 verdicts disputed"


def test_models_are_listed_once_in_label_order(repo: Path) -> None:
    labels = [model["label"] for model in _export(repo)["models"]]
    assert labels == sorted(set(labels))
    assert "codex-gpt-6-2-sol" in labels


def test_excluded_parts_and_archived_tools_are_left_out(repo: Path) -> None:
    replace_in(repo / "tools/alpha.yaml", "papers:", "excluded_parts: [normalisation]\npapers:")
    archived = repo / "tools/archived"
    archived.mkdir()
    (repo / "tools/beta.yaml").rename(archived / "beta.yaml")
    data = _export(repo)
    assert [tool["id"] for tool in data["tools"]] == ["alpha"]
    assert data["tools"][0]["excluded_parts"] == ["normalisation"]
    assert data["runs"] == []
    assert data["scores"] == []


def test_tools_carry_their_yaml_source(repo: Path) -> None:
    data = _export(repo)
    alpha = next(tool for tool in data["tools"] if tool["id"] == "alpha")
    assert alpha["yaml"] == (repo / "tools/alpha.yaml").read_text(encoding="utf-8")


def test_tables_hold_the_part_list_files_cell_by_cell(repo: Path) -> None:
    tables = {table["id"]: table for table in _export(repo)["tables"]}
    assert list(tables) == [
        "parts",
        "families",
        "standards",
        "part_standards",
        "features",
        "feature_terms",
    ]
    standards = tables["standards"]
    assert standards["path"] == "config/standards.tsv"
    lines = (repo / standards["path"]).read_text(encoding="utf-8").splitlines()
    assert standards["columns"] == lines[0].split("\t")
    assert standards["rows"] == [line.split("\t") for line in lines[1:]]
    assert tables["feature_terms"]["rows"] == []


def test_write_export_creates_the_folder(repo: Path, tmp_path: Path) -> None:
    path = write_export(repo, tmp_path / "site" / "data")
    assert path == tmp_path / "site" / "data" / EXPORT_FILE
    assert json.loads(path.read_text(encoding="utf-8"))["format"] == 3
