"""Shared fixtures: a copy of the synthetic repository and fake executables on PATH."""

from __future__ import annotations

import os
import shutil
import sys
from pathlib import Path

import pytest

from support import DATA, FAKE_HARNESS, make_executable


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    """Return a writable copy of the synthetic repository in ``tests/data/repo``."""
    target = tmp_path / "repo"
    shutil.copytree(DATA / "repo", target)
    return target


@pytest.fixture
def fake_bin(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Put fake ``claude`` and ``pi`` first on PATH and point HOME at an empty folder.

    Returns:
        The fake home directory.
    """
    bin_dir = tmp_path / "bin"
    for name in ("claude", "pi"):
        make_executable(bin_dir, name, f'exec "{sys.executable}" "{FAKE_HARNESS}" {name} "$@"')
    home = tmp_path / "home"
    home.mkdir()
    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.delenv("CLAUDE_CONFIG_DIR", raising=False)
    monkeypatch.delenv("PI_CODING_AGENT_DIR", raising=False)
    return home
