"""Tests for the default Snakemake review targets."""

import sys
from pathlib import Path

import pytest

from support import REPO_ROOT, replace_in


def test_every_run_gets_the_pi_agent_folder(monkeypatch: pytest.MonkeyPatch) -> None:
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
    assert run_args(config, "codex-gpt-6-2-sol") == (
        "--harness codex --model gpt-6.2-sol --pi-agent-dir /agents/pi"
    )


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
        f"reviews/new_tool/{part}/{label}/{filename}"
        for part in ("normalisation", "ui")
        for label in ("pi-local-qwen-qwen", "pi-local-deepseek-deepseek", "codex-gpt-6-2-sol")
        for filename in ("report.md", "session.jsonl")
    }
    assert "reviews/new_tool/ui/claude-code-opus/report.md" in review_targets(repo, config)


def test_review_grids_leave_out_parts_excluded_from_comparison(
    repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(sys, "path", [str(REPO_ROOT), *sys.path])
    from workflow_helpers import adversary_targets, default_review_targets, review_targets

    replace_in(repo / "tools/alpha.yaml", "papers:", "excluded_parts: [ui]\npapers:")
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
    assert not [target for target in targets if target.startswith("reviews/alpha/ui/")]
    assert "reviews/alpha/normalisation/claude-code-opus/report.md" in targets
    assert "reviews/beta/ui/claude-code-opus/report.md" in targets
