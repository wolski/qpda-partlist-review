"""Tests for the JSON export the viewer reads."""

from __future__ import annotations

import json
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import jsonschema

from qpda_partlist_review.export import EXPORT_FILE, export_data, write_export
from support import ALPHA_ADVERSARY_RUN, ALPHA_RUN, REPO_ROOT, replace_in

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
        repo / "config/parts/normalisation.yaml",
        "  - label: median centring",
        "  - label: median centring\n    class: unsafe\n    caution: Breaks the test.\n"
        "    references: [10.1/x]",
    )
    data = _export(repo)
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    jsonschema.validate(data, schema, cls=jsonschema.Draft202012Validator)
    assert data["build"] == {"commit": None, "dirty": None, "generated": "2026-12-10T17:00:00Z"}
    assert data["standards"]["pages"]["G1.0"] == "ropensci-general.md#G1_0"
    choice, median = data["parts"][0]["features"]
    assert (choice["class"], choice["caution"], choice["references"]) == ("standard", None, [])
    assert (median["class"], median["caution"], median["references"]) == (
        "unsafe",
        "Breaks the test.",
        ["10.1/x"],
    )


def test_scores_count_checkmarks_per_model_tool_and_part(repo: Path) -> None:
    data = _export(repo)
    assert _score(data, None, "alpha", "normalisation") == {
        "model": None,
        "tool": "alpha",
        "part": "normalisation",
        "ticks": 3,
        "votes": 6,
        "percent": 50,
        "level": 2,
    }
    alpha_claude = _score(data, "claude-code-claude-opus-4-1", "alpha", None)
    assert (alpha_claude["ticks"], alpha_claude["votes"]) == (1, 3)
    assert (alpha_claude["percent"], alpha_claude["level"]) == (33, 1)
    assert _score(data, None, "beta", None)["percent"] == 50


def test_runs_carry_verdicts_features_and_adversary_findings(repo: Path) -> None:
    data = _export(repo)
    (run,) = [r for r in data["runs"] if r["report"] == f"{ALPHA_RUN.as_posix()}/report.md"]
    disputed = {v["criterion"]: v["disputed"] for v in run["verdicts"]}
    assert disputed == {"NRM-STD-DOC": False, "NRM-PRV-RAW": True, "NRM-UNC-REPORT": False}
    features = {f["label"]: f for f in run["features"]}
    assert features["median centring"]["name"] == "normalise"
    assert features["robust z-score"]["proposed"] is True
    assert features["robust z-score"]["false_claim"] is True
    (adversary,) = run["adversaries"]
    assert adversary["report"] == f"{ALPHA_ADVERSARY_RUN.as_posix()}/adversary.md"
    assert adversary["findings"][0] == "1 of 3 verdicts disputed"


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


def test_tools_and_parts_carry_their_yaml_source(repo: Path) -> None:
    data = _export(repo)
    alpha = next(tool for tool in data["tools"] if tool["id"] == "alpha")
    assert alpha["yaml"] == (repo / "tools/alpha.yaml").read_text(encoding="utf-8")
    part = data["parts"][0]
    source = repo / "config/parts" / f"{part['id']}.yaml"
    assert part["yaml"] == source.read_text(encoding="utf-8")


def test_write_export_creates_the_folder(repo: Path, tmp_path: Path) -> None:
    path = write_export(repo, tmp_path / "site" / "data")
    assert path == tmp_path / "site" / "data" / EXPORT_FILE
    assert json.loads(path.read_text(encoding="utf-8"))["format"] == 1
