"""Shared fixtures: a copy of the synthetic repository and fake executables on PATH."""

from __future__ import annotations

import os
import shlex
import shutil
import sys
from pathlib import Path

import pytest

from support import DATA, FAKE_HARNESS, FAKE_R_LIBS_USER, REPO_ROOT, make_executable


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    """Return a writable copy of the synthetic repository in ``tests/data/repo``, with the real
    part-list schema ``config/schema.sql``."""
    target = tmp_path / "repo"
    shutil.copytree(DATA / "repo", target)
    shutil.copy(REPO_ROOT / "config/schema.sql", target / "config/schema.sql")
    return target


@pytest.fixture
def fake_bin(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Put fake ``claude``, ``pi``, ``codex`` and ``Rscript`` first on PATH; HOME is empty.

    The fake ``Rscript`` prints ``FAKE_R_LIBS_USER`` whatever it is asked.

    Returns:
        The fake home directory.
    """
    bin_dir = tmp_path / "bin"
    for name in ("claude", "pi", "codex"):
        make_executable(bin_dir, name, f'exec "{sys.executable}" "{FAKE_HARNESS}" {name} "$@"')
    git = shutil.which("git")
    assert git is not None
    make_executable(
        bin_dir,
        "git",
        'if [ "$1" = ls-remote ] && [ "$5" = https://example.org/alpha/alphalib ]; then\n'
        "  printf '%s\\t%s\\n' a1b2c3d4e5f60718293a4b5c6d7e8f9012345678 refs/tags/v1.2.0\n"
        "else\n"
        f'  exec {shlex.quote(git)} "$@"\n'
        "fi",
    )
    make_executable(bin_dir, "Rscript", f"printf '%s' '{FAKE_R_LIBS_USER}'")
    home = tmp_path / "home"
    home.mkdir()
    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    monkeypatch.setenv("HOME", str(home))
    for name in ("CLAUDE_CONFIG_DIR", "PI_CODING_AGENT_DIR", "QPDA_CODEX_HOME", "CODEX_HOME"):
        monkeypatch.delenv(name, raising=False)
    return home
