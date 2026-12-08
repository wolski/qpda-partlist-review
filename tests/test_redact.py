"""Tests for redacting local paths."""

from __future__ import annotations

from pathlib import Path

from qpda_partlist_review.redact import default_replacements, redact_file, redact_text


def test_longer_keys_are_replaced_first() -> None:
    text = "cd /home/me/runs/qpda-run-1/src; ls /home/me; ls /home/me/runs/qpda-run-1"
    replacements = {"/home/me": "<home>", "/home/me/runs/qpda-run-1": "<run-dir>", "": "x"}
    redacted, applied = redact_text(text, replacements)
    assert redacted == "cd <run-dir>/src; ls <home>; ls <run-dir>"
    assert applied == ["/home/me/runs/qpda-run-1 -> <run-dir>: 2", "/home/me -> <home>: 1"]


def test_nothing_to_redact() -> None:
    assert redact_text("no paths here", {"/home/me": "<home>"}) == ("no paths here", [])


def test_default_replacements_cover_resolved_and_escaped_run_dir(tmp_path: Path) -> None:
    real = tmp_path / "real"
    real.mkdir()
    link = tmp_path / "link"
    link.symlink_to(real, target_is_directory=True)
    run_dir = link / "qpda-run-abc"
    run_dir.mkdir()
    home = tmp_path / "home"
    replacements = default_replacements(run_dir, home)
    assert replacements[str(run_dir)] == "<run-dir>"
    assert replacements[str(run_dir.resolve())] == "<run-dir>"
    assert any(key.endswith("-link-qpda-run-abc") for key in replacements)
    assert replacements[str(home)] == "<home>"


def test_default_home_is_the_user_home(tmp_path: Path) -> None:
    assert str(Path.home()) in default_replacements(tmp_path)


def test_redact_file_rewrites_only_when_needed(tmp_path: Path) -> None:
    path = tmp_path / "session.jsonl"
    path.write_text('{"cwd": "/w/qpda-run-1"}\n', encoding="utf-8")
    assert redact_file(path, {"/w/qpda-run-1": "<run-dir>"}) == ["/w/qpda-run-1 -> <run-dir>: 1"]
    assert path.read_text(encoding="utf-8") == '{"cwd": "<run-dir>"}\n'
    assert redact_file(path, {"/elsewhere": "<x>"}) == []
