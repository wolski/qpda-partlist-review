"""Tests for the default Snakemake review targets."""

import sys
from pathlib import Path

import pytest

from support import REPO_ROOT, replace_in


def test_only_pi_runs_get_the_pi_agent_folder_as_an_option(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(sys, "path", [str(REPO_ROOT), *sys.path])
    from workflow_helpers import run_args

    config = {
        "pi_agent_dir": "/agents/pi",
        "models": [
            {"harness": "pi", "model": "local-qwen/qwen"},
            {"harness": "codex", "model": "gpt-6.2-sol"},
        ],
    }
    assert run_args(config, "pi-local-qwen-qwen").endswith("--pi-agent-dir /agents/pi")
    assert run_args(config, "codex-gpt-6-2-sol") == "--harness codex --model gpt-6.2-sol"


def test_default_targets_discover_new_tools_and_both_review_outputs(
    repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(sys, "path", [str(REPO_ROOT), *sys.path])
    from workflow_helpers import default_review_targets, review_targets

    config = {
        "tools": "all",
        "models": [
            {"harness": "pi", "model": "local-qwen/qwen"},
            {"harness": "pi", "model": "local-deepseek/deepseek"},
            {"harness": "codex", "model": "gpt-6.2-sol"},
            {"harness": "claude-code", "model": "opus", "default_primary": False},
        ],
    }
    before = set(default_review_targets(repo, config))
    alpha = (repo / "tools/alpha.yaml").read_text(encoding="utf-8")
    (repo / "tools/new_tool.yaml").write_text(
        alpha.replace("tool: alpha", "tool: new_tool"), encoding="utf-8"
    )
    added = set(default_review_targets(repo, config)) - before
    assert added == {
        f"reviews/new_tool/{run}/{label}/{filename}"
        for run in ("general", "normalisation", "ui")
        for label in ("pi-local-qwen-qwen", "pi-local-deepseek-deepseek", "codex-gpt-6-2-sol")
        for filename in ("report.md", "session.jsonl")
    }
    assert "reviews/new_tool/ui/claude-code-opus/report.md" in review_targets(repo, config)


def test_review_grids_cover_the_tools_chapters_and_excluded_sections_too(
    repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(sys, "path", [str(REPO_ROOT), *sys.path])
    from workflow_helpers import adversary_targets, default_review_targets, review_targets

    replace_in(repo / "tools/alpha.yaml", "papers:", "excluded_sections: [QP2]\npapers:")
    replace_in(repo / "tools/beta.yaml", "chapters: [general, qp]", "chapters: [general]")
    config = {
        "tools": "all",
        "models": [
            {"harness": "codex", "model": "gpt-6.2-sol"},
            {"harness": "claude-code", "model": "opus", "default_primary": False},
        ],
        "adversary": True,
    }
    targets = [
        *default_review_targets(repo, config),
        *review_targets(repo, config),
        *adversary_targets(repo, config),
    ]
    assert "reviews/alpha/ui/claude-code-opus/report.md" in targets
    assert "reviews/beta/general/claude-code-opus/report.md" in targets
    assert not [target for target in targets if target.startswith("reviews/beta/ui/")]


def test_each_machine_runs_only_its_harnesses(repo: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(sys, "path", [str(REPO_ROOT), *sys.path])
    from workflow_helpers import adversary_targets, review_targets

    config = {
        "tools": ["alpha"],
        "models": [
            {"harness": "pi", "model": "local-qwen/qwen"},
            {"harness": "codex", "model": "gpt-6.2-sol"},
        ],
        "adversary": True,
        "harnesses": ["pi"],
    }
    reviews = review_targets(repo, config)
    assert "reviews/alpha/normalisation/pi-local-qwen-qwen/report.md" in reviews
    assert not [target for target in reviews if "/codex-" in target]
    # The Codex review of normalisation is in the round, so pi checks it; the other runs wait.
    assert adversary_targets(repo, config) == [
        "reviews/alpha/normalisation/codex-gpt-6-2-sol/adversary/pi-local-qwen-qwen/adversary.md"
    ]
    config["harnesses"] = ["codex"]
    adversaries = adversary_targets(repo, config)
    assert "reviews/alpha/ui/pi-local-qwen-qwen/adversary/codex-gpt-6-2-sol/adversary.md" not in (
        adversaries
    )
    assert not [target for target in adversaries if "/adversary/pi-" in target]
