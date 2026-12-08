"""Tests for building harness commands and running reviews with fake harnesses."""

from __future__ import annotations

import os
from pathlib import Path

import pytest

from qpda_partlist_review.check import check_prompt
from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.prompts import render_prompt
from qpda_partlist_review.runner import (
    CLAUDE_ALLOWED_TOOLS,
    PLUGIN_COPY_DIR,
    claude_command,
    claude_config_dir,
    find_claude_session,
    find_pi_session,
    model_slug,
    parse_harness,
    pi_agent_dir_default,
    pi_command,
    run,
)
from support import ALPHA_ADVERSARY_RUN, ALPHA_RUN, BETA_RUN, DATA


def _linked_base(tmp_path: Path) -> Path:
    """Return a workdir base reached through a symlink, like /var on macOS."""
    real = tmp_path / "real-tmp"
    real.mkdir()
    link = tmp_path / "tmp"
    link.symlink_to(real, target_is_directory=True)
    return link


def _fake_report(tmp_path: Path, source: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    report = tmp_path / "fake-report.qmd"
    extra = "\nCloned into RUN_DIR/src/alphalib; cache in HOME_DIR/.cache.\n"
    report.write_text(source.read_text(encoding="utf-8") + extra, encoding="utf-8")
    monkeypatch.setenv("FAKE_REPORT", str(report))


def test_claude_command() -> None:
    assert claude_command(Path("/repo"), "claude-opus-4-1", "do it") == [
        "claude",
        "-p",
        "--setting-sources",
        "project,local",
        "--permission-mode",
        "acceptEdits",
        "--allowedTools",
        ",".join(CLAUDE_ALLOWED_TOOLS),
        "--strict-mcp-config",
        "--plugin-dir",
        "/repo",
        "--system-prompt-snapshot",
        "on",
        "--model",
        "claude-opus-4-1",
        "--output-format",
        "stream-json",
        "--verbose",
        "do it",
    ]


def test_pi_command() -> None:
    command = pi_command(
        Path("/repo"), "qpda-review", Path("/agent"), Path("/run"), "anthropic/claude", "do it"
    )
    assert command == [
        "pi",
        "-p",
        "--no-context-files",
        "--no-skills",
        "--skill",
        "/repo/skills/qpda-review",
        "--no-extensions",
        "--no-mcp",
        "--no-prompt-templates",
        "--agent-dir",
        "/agent",
        "--session-dir",
        "/run/session",
        "--model",
        "anthropic/claude",
        "do it",
    ]


def test_pi_model_needs_a_provider() -> None:
    with pytest.raises(QpdaError, match="<provider>/<model id>"):
        pi_command(Path("/r"), "qpda-review", Path("/a"), Path("/w"), "claude", "p")


def test_model_slug_and_harness_names() -> None:
    assert (
        model_slug("Anthropic/Claude-Sonnet-4-5:thinking") == "anthropic-claude-sonnet-4-5-thinking"
    )
    assert parse_harness("pi") == "pi"
    with pytest.raises(QpdaError, match="unknown harness 'codex'"):
        parse_harness("codex")


def test_config_folders_follow_environment(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path / "claude"))
    monkeypatch.setenv("PI_CODING_AGENT_DIR", str(tmp_path / "pi"))
    assert claude_config_dir() == tmp_path / "claude"
    assert pi_agent_dir_default() == tmp_path / "pi"
    monkeypatch.delenv("CLAUDE_CONFIG_DIR")
    monkeypatch.delenv("PI_CODING_AGENT_DIR")
    assert claude_config_dir() == Path.home() / ".claude"
    assert pi_agent_dir_default() == Path.home() / ".pi" / "agent"


def test_dry_run_prepares_a_run_dir_with_only_the_plugin_copy(repo: Path, tmp_path: Path) -> None:
    result = run(
        repo, "alpha", "normalisation", "claude-code", "opus", workdir_base=tmp_path, execute=False
    )
    plugin_dir = result.run_dir / PLUGIN_COPY_DIR
    assert result.destination is None
    assert result.run_dir.parent == tmp_path
    assert result.run_dir.name.startswith("qpda-run-")
    assert list(result.run_dir.iterdir()) == [plugin_dir]
    assert (plugin_dir / ".claude-plugin" / "plugin.json").is_file()
    assert (plugin_dir / "skills" / "qpda-review" / "SKILL.md").is_file()
    assert str(plugin_dir) in result.command
    assert result.command[-1] == render_prompt(repo, "review", "alpha", "normalisation")


def test_dry_run_of_pi_uses_the_skill_and_agent_dir(repo: Path, tmp_path: Path) -> None:
    result = run(
        repo,
        "beta",
        "normalisation",
        "pi",
        "anthropic/m",
        workdir_base=tmp_path,
        pi_agent_dir=tmp_path / "agent",
        execute=False,
    )
    command = list(result.command)
    assert command[command.index("--skill") + 1] == str(repo / "skills" / "qpda-review")
    assert command[command.index("--agent-dir") + 1] == str(tmp_path / "agent")
    assert command[command.index("--session-dir") + 1] == str(result.run_dir / "session")


def test_adversary_dry_run_copies_the_inputs(repo: Path, tmp_path: Path) -> None:
    report = repo / ALPHA_RUN / "report.qmd"
    result = run(
        repo,
        "alpha",
        "normalisation",
        "pi",
        "anthropic/m",
        kind="adversary",
        report=report,
        workdir_base=tmp_path,
        execute=False,
    )
    inputs = result.run_dir / "input"
    assert sorted(path.name for path in inputs.iterdir()) == [
        "prompt_check.txt",
        "report.qmd",
        "session.jsonl",
        "tool.yaml",
    ]
    assert (inputs / "report.qmd").read_bytes() == report.read_bytes()
    assert (inputs / "prompt_check.txt").read_text(encoding="utf-8").startswith("passed")
    command = list(result.command)
    assert command[command.index("--skill") + 1].endswith("qpda-adversary-review")


def test_review_run_with_fake_claude(
    repo: Path, tmp_path: Path, fake_bin: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _fake_report(tmp_path, repo / ALPHA_RUN / "report.qmd", monkeypatch)
    result = run(
        repo,
        "alpha",
        "normalisation",
        "claude-code",
        "claude-opus-4-1",
        workdir_base=_linked_base(tmp_path),
    )
    destination = repo / ALPHA_RUN
    assert result.destination == destination
    report = (destination / "report.qmd").read_text(encoding="utf-8")
    assert "Cloned into <run-dir>/src/alphalib; cache in <home>/.cache." in report
    session = (destination / "session.jsonl").read_text(encoding="utf-8")
    assert '"cwd": "<run-dir>"' in session
    assert str(tmp_path) not in report + session
    assert (
        (result.run_dir / "harness.log").read_text(encoding="utf-8").startswith('{"type": "result"')
    )
    assert check_prompt(repo, destination).passed


def test_adversary_run_with_fake_pi(
    repo: Path, tmp_path: Path, fake_bin: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _fake_report(tmp_path, DATA / "repo" / ALPHA_ADVERSARY_RUN / "adversary.qmd", monkeypatch)
    monkeypatch.setenv("FAKE_REPORT_NAME", "adversary.qmd")
    (repo / ALPHA_ADVERSARY_RUN / "adversary.qmd").unlink()
    result = run(
        repo,
        "alpha",
        "normalisation",
        "pi",
        "anthropic/claude-sonnet-4-5",
        kind="adversary",
        report=repo / ALPHA_RUN / "report.qmd",
        workdir_base=tmp_path,
    )
    destination = repo / ALPHA_ADVERSARY_RUN
    assert result.destination == destination
    assert "<run-dir>/src" in (destination / "adversary.qmd").read_text(encoding="utf-8")
    assert check_prompt(repo, destination).passed


@pytest.mark.parametrize(
    ("environment", "message"),
    [
        ({"FAKE_EXIT": "3"}, "claude exited with status 3"),
        ({"FAKE_REPORT_NAME": "notes.qmd"}, "the harness wrote no report.qmd"),
    ],
)
def test_failed_harness_runs_are_reported(
    repo: Path,
    tmp_path: Path,
    fake_bin: Path,
    monkeypatch: pytest.MonkeyPatch,
    environment: dict[str, str],
    message: str,
) -> None:
    _fake_report(tmp_path, repo / ALPHA_RUN / "report.qmd", monkeypatch)
    for key, value in environment.items():
        monkeypatch.setenv(key, value)
    with pytest.raises(QpdaError, match=message):
        run(repo, "alpha", "normalisation", "claude-code", "opus", workdir_base=tmp_path)


def test_report_on_another_tool_is_rejected(
    repo: Path, tmp_path: Path, fake_bin: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _fake_report(tmp_path, repo / ALPHA_RUN / "report.qmd", monkeypatch)
    with pytest.raises(QpdaError, match="reports on alpha/normalisation, not beta/normalisation"):
        run(repo, "beta", "normalisation", "claude-code", "opus", workdir_base=tmp_path)


def test_missing_harness_is_reported(
    repo: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("PATH", str(tmp_path / "empty"))
    with pytest.raises(QpdaError, match="claude: not found on PATH"):
        run(repo, "alpha", "normalisation", "claude-code", "opus", workdir_base=tmp_path)


def test_report_argument_must_match_the_kind(repo: Path, tmp_path: Path) -> None:
    report = repo / ALPHA_RUN / "report.qmd"
    with pytest.raises(QpdaError, match="a review run takes no report"):
        run(repo, "alpha", "normalisation", "pi", "a/m", report=report, workdir_base=tmp_path)
    with pytest.raises(QpdaError, match="an adversary run needs the checked report"):
        run(repo, "alpha", "normalisation", "pi", "a/m", kind="adversary", workdir_base=tmp_path)


def test_adversary_inputs_are_validated(repo: Path, tmp_path: Path) -> None:
    with pytest.raises(QpdaError, match="reviews beta/normalisation, not alpha/normalisation"):
        run(
            repo,
            "alpha",
            "normalisation",
            "pi",
            "a/m",
            kind="adversary",
            report=repo / BETA_RUN / "report.qmd",
            workdir_base=tmp_path,
            execute=False,
        )
    (repo / ALPHA_RUN / "session.jsonl").unlink()
    with pytest.raises(QpdaError, match="the checked report needs its session"):
        run(
            repo,
            "alpha",
            "normalisation",
            "pi",
            "a/m",
            kind="adversary",
            report=repo / ALPHA_RUN / "report.qmd",
            workdir_base=tmp_path,
            execute=False,
        )


def test_sessions_must_exist(tmp_path: Path) -> None:
    with pytest.raises(QpdaError, match="no Claude Code session"):
        find_claude_session(tmp_path, tmp_path / ".claude")
    with pytest.raises(QpdaError, match="no pi session"):
        find_pi_session(tmp_path)


def test_newest_claude_session_is_chosen(tmp_path: Path) -> None:
    run_dir = tmp_path / "qpda-run-1"
    run_dir.mkdir()
    folder = tmp_path / ".claude" / "projects" / str(run_dir).replace("/", "-").replace("_", "-")
    folder.mkdir(parents=True)
    old, new = folder / "old.jsonl", folder / "new.jsonl"
    old.write_text("{}", encoding="utf-8")
    new.write_text("{}", encoding="utf-8")
    os.utime(old, (1_000_000, 1_000_000))
    assert find_claude_session(run_dir, tmp_path / ".claude") == new
