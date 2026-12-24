"""Set membership, shared reports, scoring scope and job selection."""

from __future__ import annotations

import json
import shutil
from dataclasses import replace
from typing import TYPE_CHECKING, Any

import pytest

from qpda_partlist_review.assemble import load_comparison
from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.export import export_data
from qpda_partlist_review.prompts import render_prompt
from qpda_partlist_review.sets import Registry, load_registry
from qpda_partlist_review.workflow import adversary_targets, review_targets, tool_ids, tool_runs
from support import ALPHA_RUN, CODEX_RUN, REPO_ROOT, replace_in

if TYPE_CHECKING:
    from pathlib import Path


def _add(repo: Path, table: str, row: str) -> None:
    with (repo / f"config/{table}.tsv").open("a", encoding="utf-8") as target:
        target.write(row + "\n")


def _overlap(repo: Path) -> None:
    _add(repo, "sets", "second\tSecond\tAnother question?\t0\tsecond")
    _add(repo, "set_chapters", "second\tqp")
    replace_in(
        repo / "tools/alpha.yaml",
        "sets:\n",
        "sets:\n  second: {chapters: {proteomics_downstream_analysis: {}}}\n",
    )


@pytest.fixture(scope="module")
def migrated() -> Registry:
    """Check the exact schema 2 cohort without constraining future contributions."""
    original = {
        "alphapepttools",
        "aorsf",
        "apb2",
        "canaper",
        "coevolve",
        "concstats",
        "dapar",
        "deprot",
        "dfms",
        "distionary",
        "dynamite",
        "ednajoint",
        "epistraindynamics",
        "ernest",
        "galamm",
        "gigs",
        "glmmcosinor",
        "hdcuremodels",
        "lightr",
        "melt",
        "msmu",
        "partialling_out",
        "pimms",
        "plater",
        "predictnmb",
        "priorsense",
        "prolfqua",
        "prolfqua_r",
        "proteobridge",
        "proteopy",
        "pvebayes",
        "quadratik",
        "rangr",
        "rcrisp",
        "reviser",
        "stochlab",
        "treeio",
        "tsbox",
        "waywiser",
    }
    registry = load_registry(REPO_ROOT)
    return replace(
        registry,
        entries=tuple(e for e in registry.entries if e.tool in original),
        sets=tuple(
            replace(g, members=tuple(m for m in g.members if m.tool in original))
            for g in registry.sets
            if g.id in {"qpda", "data_import", "ropensci_stats"}
        ),
    )


def test_registered_comparisons(migrated: Registry) -> None:
    registry = migrated
    assert len(registry.entries) == 39
    members = [m for g in registry.sets for m in g.members]
    assert len(members) == 40
    assert sum(m.role == "reference" for m in members) == 29
    assert sum(bool(m.review_url) for m in members) == 30
    assert sum(len(c.excluded_sections) for m in members for c in m.scopes) == 10
    for group in registry.sets:
        for member in group.members:
            packaging = [c for c in member.scopes if c.id == "sp"]
            assert bool(packaging) == (group.id in {"data_import", "ropensci_stats"})
            assert all(not c.excluded_sections for c in packaging)
    names = (None, "data_import", "ropensci_stats", "all")
    assert [len(registry.select(s)) for s in names] == [58, 15, 97, 168]
    qpda, imports, _ = registry.sets
    assert qpda.chapters == ("general", "eda", "regression", "unsupervised", "qp")
    assert all(run.id != "sp" for _, run in registry.select("qpda"))
    assert sum(run.id == "sp" for _, run in registry.select("data_import")) == 5
    assert qpda.pairs() & imports.pairs() == {
        ("proteobridge", run) for run in ("general_docs_tests", "general_code")
    }
    assert imports.chapters == ("sp", "general")
    assert {m.tool for m in imports.members if m.role == "reference" and m.review_url} == {
        "treeio",
        "lightr",
        "plater",
    }
    entries = {e.tool: e for e in registry.entries}
    assert entries["apb2"].components == entries["proteobridge"].components[:1]
    for name, count in (("qpda", 77), ("data_import", 89)):
        total = sum(
            len(section.standards)
            for tool, run in registry.select(name)
            if tool.tool == "proteobridge"
            for section in run.sections
            if not any(
                section.id in c.excluded_sections
                for g in tool.sets
                if g.id == name
                for c in g.chapters
            )
        )
        assert total == count


def test_ropensci_stats_compares_standalone_prolfqua_with_approved_packages(
    migrated: Registry,
) -> None:
    registry = migrated
    stats = next(s for s in registry.sets if s.id == "ropensci_stats")
    entries = {e.tool: e for e in registry.entries}
    assert entries["prolfqua_r"].components == entries["prolfqua"].components[:1]
    assert [m.tool for m in stats.members if m.role == "member"] == ["prolfqua_r"]
    refs = [m for m in stats.members if m.role == "reference"]
    assert len(refs) == len({m.review_url for m in refs}) == 26
    issues = "https://github.com/ropensci/software-review/issues/"
    assert all(m.review_url and m.review_url.startswith(issues) for m in refs)
    assert all(m.runs[:2] == ("general_docs_tests", "general_code") for m in stats.members)
    assert all("sp" in m.runs for m in stats.members)
    assert {m.tool for m in stats.members if "unsupervised" in m.runs} == {
        "canaper",
        "dfms",
        "quadratik",
    }
    assert {m.tool for m in stats.members if "eda" in m.runs} == {
        "prolfqua_r",
        "concstats",
        "gigs",
        "partialling_out",
        "predictnmb",
        "priorsense",
        "stochlab",
    }
    assert {m.tool for m in stats.members if "regression" in m.runs} == {
        "prolfqua_r",
        "dynamite",
        "galamm",
        "glmmcosinor",
        "hdcuremodels",
        "melt",
    }


def test_suite_gains_three_runs_when_added_to_the_downstream_comparison(tmp_path: Path) -> None:
    for directory in ("config", "tools"):
        shutil.copytree(REPO_ROOT / directory, tmp_path / directory)
    path = tmp_path / "tools/proteobridge.yaml"
    full = path.read_text()
    path.write_text(
        full[: full.index("  quantitative_proteomics:")] + full[full.index("  data_import:") :]
    )
    before = load_registry(tmp_path)
    path.write_text(full)
    after = load_registry(tmp_path)
    added = {(e.tool, r.id) for e, r in after.select("all")} - {
        (e.tool, r.id) for e, r in before.select("all")
    }
    assert added == {
        ("proteobridge", name)
        for name in ("data_preparation", "statistical_model", "use_and_tracing")
    }


def test_changing_membership_reuses_the_intersection(repo: Path) -> None:
    config: dict[str, Any] = {"tools": "all", "comparison_set": "all"}
    prompt = render_prompt(repo, "review", "alpha", "normalisation")
    before = tool_runs(repo, config)
    _overlap(repo)
    assert tool_runs(repo, config) == before
    assert tool_ids(repo, config) == ["alpha", "beta"]
    other = {**config, "comparison_set": "second"}
    assert tool_runs(repo, other) == [("alpha", "normalisation"), ("alpha", "ui")]
    assert tool_ids(repo, {**other, "tools": ["beta"]}) == []
    path = repo / "tools/alpha.yaml"
    replace_in(path, "second: {chapters", "second: {role: reference, chapters")
    assert render_prompt(repo, "review", "alpha", "normalisation") == prompt
    replace_in(path, "general: {}, proteomics_downstream_analysis: {}", "general: {}")
    assert tool_runs(repo, config) == before
    assert tool_runs(repo, {"tools": "all"}) == [
        ("alpha", "general"),
        ("beta", "general"),
        ("beta", "normalisation"),
        ("beta", "ui"),
    ]


@pytest.mark.parametrize(
    "case",
    [
        "unknown",
        "archived",
        "orphan",
        "empty",
        "no-default",
        "all",
        "duplicate",
        "bad-role",
        "bad-chapter",
        "bad-default",
        "bad-feature",
    ],
)
def test_invalid_registry(repo: Path, case: str) -> None:
    path = repo / "tools/alpha.yaml"
    if case == "unknown":
        replace_in(path, "quantitative_proteomics:", "ghost:")
    elif case == "archived":
        _add(repo, "set_features", "qpda\talpha\tmedian_centring")
        (repo / "tools/archived").mkdir()
        path.rename(repo / "tools/archived/alpha.yaml")
    elif case == "orphan":
        path.write_text(
            path.read_text().split("sets:")[0]
            + "sets: {}\ncomponents:"
            + path.read_text().split("components:")[1]
        )
    elif case == "no-default":
        replace_in(repo / "config/sets.tsv", "\t1\t", "\t0\t")
    elif case == "bad-role":
        replace_in(path, "chapters:", "role: guest\n    chapters:")
    else:
        table, row = {
            "empty": ("sets", "empty\tEmpty\tNobody?\t0\tempty"),
            "all": ("sets", "all\tReserved\tWhy?\t0\tall"),
            "duplicate": ("sets", "dup\tDuplicate\tWhy?\t0\tquantitative_proteomics"),
            "bad-chapter": ("set_chapters", "qpda\tmissing"),
            "bad-default": ("sets", "second\tSecond\tAnother question?\t1\tsecond"),
            "bad-feature": ("set_features", "qpda\tghost\tmedian_centring"),
        }[case]
        _add(repo, table, row)
    with pytest.raises(
        QpdaError, match=r"set_features.tsv:4" if case in {"archived", "bad-feature"} else None
    ):
        load_registry(repo)


@pytest.mark.usefixtures("verified")
def test_scoring_exclusion_belongs_to_one_membership(repo: Path) -> None:
    _overlap(repo)
    prompt = render_prompt(repo, "review", "alpha", "normalisation")
    original = json.loads(json.dumps(export_data(repo)))
    replace_in(
        repo / "tools/alpha.yaml",
        "second: {chapters: {proteomics_downstream_analysis: {}}}",
        "second: {chapters: {proteomics_downstream_analysis: {excluded_sections: [QP1]}}}",
    )
    changed = json.loads(json.dumps(export_data(repo)))
    assert original["reviews"] == changed["reviews"]
    assert prompt == render_prompt(repo, "review", "alpha", "normalisation")
    assert [g["coverage"] for g in original["sets"]] == [g["coverage"] for g in changed["sets"]]
    assert any(s["set_id"] == "second" for s in original["scores"])
    assert [s for s in original["scores"] if s["set_id"] != "second"] == changed["scores"]


def test_unknown_selection(repo: Path) -> None:
    with pytest.raises(QpdaError, match="unknown comparison set"):
        load_registry(repo).select("missing")


@pytest.mark.usefixtures("verified")
@pytest.mark.parametrize("change", ["pin", "template", "identity", "session", "missing"])
def test_synced_evidence_is_reused_then_rejected_in_both_sets(repo: Path, change: str) -> None:
    _overlap(repo)
    shutil.rmtree(repo / "clones")
    (repo / ALPHA_RUN.parent / "notes.txt").touch()
    data: dict[str, Any] = json.loads(json.dumps(export_data(repo)))
    assert len(data["reviews"]) == 3
    assert not data["issues"]
    assert [
        s["votes"]
        for s in data["scores"]
        if s["tool"] == "alpha" and s["chapter"] is None and s["model"] == CODEX_RUN.name
    ] == [4, 4]
    config: dict[str, Any] = {
        "tools": ["alpha"],
        "models": [
            {"harness": "codex", "model": "gpt-6.2-sol"},
            {"harness": "claude-code", "model": "claude-opus-4-1"},
        ],
        "harnesses": ["claude-code"],
        "adversary": True,
    }
    assert len(adversary_targets(repo, config)) == 1
    folder = repo / CODEX_RUN
    if change == "pin":
        replace_in(repo / "tools/alpha.yaml", "v1.2.0", "v1.2.1")
    elif change == "template":
        replace_in(repo / "skills/legacy/qpda-review/review.md", "Review one run", "Assess one run")
    elif change == "identity":
        replace_in(folder / "run.json", "gpt-6.2-sol", "other")
    elif change == "session":
        replace_in(folder / "session.jsonl", "Review one run", "Assess one run")
    else:
        (folder / "run.json").unlink()
    data = json.loads(json.dumps(export_data(repo)))
    assert any(issue["path"] == str(CODEX_RUN) for issue in data["issues"])
    assert not any(s["model"] == CODEX_RUN.name for s in data["scores"])
    assert not adversary_targets(repo, config)
    assert not any(
        str(CODEX_RUN) in t for t in review_targets(repo, {**config, "harnesses": "all"})
    )
    assert (folder / "report.md").is_file()
    for group in data["sets"]:
        row = next(
            c
            for c in group["coverage"]
            if c["tool"] == "alpha" and c["chapter"] is None and c["model"] == CODEX_RUN.name
        )
        assert row["completed"] == 0
        assert row["expected"] == (3 if group["is_default"] else 2)


@pytest.mark.usefixtures("verified")
def test_empty_directories_are_pending_and_partial_records_are_protected(repo: Path) -> None:
    config: dict[str, Any] = {
        "tools": ["alpha"],
        "adversary": True,
        "models": [
            {"harness": "codex", "model": "gpt-6.2-sol"},
            {"harness": "claude-code", "model": "claude-opus-4-1"},
        ],
    }
    primary = repo / "reviews/alpha/general" / CODEX_RUN.name
    check = repo / CODEX_RUN / "adversary" / ALPHA_RUN.name
    primary.mkdir(parents=True)
    check.mkdir(parents=True)
    assert not load_comparison(repo).issues
    report = (primary / "report.md").relative_to(repo).as_posix()
    checked = (check / "adversary.md").relative_to(repo).as_posix()
    assert report in review_targets(repo, config)
    assert checked in adversary_targets(repo, config)
    (primary / "session.jsonl").touch()
    (check / "session.jsonl").touch()
    assert len(load_comparison(repo).issues) == 2
    assert report not in review_targets(repo, config)
    assert checked not in adversary_targets(repo, config)


@pytest.mark.usefixtures("verified")
def test_changed_report_invalidates_only_its_check(repo: Path) -> None:
    with (repo / ALPHA_RUN / "report.md").open("a", encoding="utf-8") as out:
        out.write("\nLater edits.\n")
    comparison = load_comparison(repo)
    assert len(comparison.runs) == 3
    assert not comparison.runs[0].adversaries
    assert len(comparison.issues) == 1
    assert "adversary" in comparison.issues[0].path
