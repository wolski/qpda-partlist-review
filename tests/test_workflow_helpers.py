"""Tests for the default Snakemake review targets."""

import sys
from pathlib import Path

import pytest

from support import REPO_ROOT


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
    (repo / "tools" / "new_tool.yaml").touch()
    added = set(default_review_targets(repo, config)) - before
    assert added == {
        f"reviews/new_tool/{part}/{label}/{filename}"
        for part in ("normalisation", "ui")
        for label in ("pi-local-qwen-qwen", "pi-local-deepseek-deepseek", "codex-gpt-6-2-sol")
        for filename in ("report.md", "session.jsonl")
    }
    assert "reviews/new_tool/ui/claude-code-opus/report.md" in review_targets(repo, config)
