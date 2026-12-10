"""Tests for cloning the tools' components once and copying them into runs."""

from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path

import pytest

from qpda_partlist_review.clones import clone_tool, copy_sources, load_clones
from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.tools import load_tool
from support import replace_in


def _source(folder: Path, tag: str | None = None) -> tuple[str, str]:
    """Create a repository with one commit, and an annotated tag if given.

    Returns:
        Its ``file://`` URL and the commit.
    """
    folder.mkdir()
    # The commit needs an author and the annotated tag a tagger; CI has no git identity.
    git = ["git", "-C", str(folder), "-c", "user.name=Reviewer", "-c", "user.email=r@example.org"]
    subprocess.run([*git, "init", "-q"], check=True)
    (folder / "code.R").write_text("f <- function(x) x\n", encoding="utf-8")
    subprocess.run([*git, "add", "code.R"], check=True)
    subprocess.run([*git, "commit", "--no-gpg-sign", "-qm", "Fixture commit"], check=True)
    if tag is not None:
        subprocess.run([*git, "tag", "--no-sign", "-a", tag, "-m", "Fixture tag"], check=True)
    commit = subprocess.check_output([*git, "rev-parse", "HEAD"], text=True).strip()
    return f"file://{folder}", commit


@pytest.fixture
def pinned(repo: Path, tmp_path: Path) -> tuple[str, str]:
    """Point the alpha entry at two local repositories: alphalib by tag, alphaapp by commit.

    Returns:
        The commits of alphalib and alphaapp.
    """
    library, library_commit = _source(tmp_path / "alphalib", tag="v1.2.0")
    app, app_commit = _source(tmp_path / "alphaapp")
    entry = repo / "tools/alpha.yaml"
    replace_in(entry, "https://example.org/alpha/alphalib", library)
    replace_in(entry, "https://example.org/alpha/alphaapp", app)
    replace_in(entry, "0123456789abcdef0123456789abcdef01234567", app_commit)
    return library_commit, app_commit


def test_clone_resolves_tags_and_commits_once(repo: Path, pinned: tuple[str, str]) -> None:
    clones = clone_tool(repo, "alpha")
    assert [(clone.name, clone.commit) for clone in clones] == [
        ("alphalib", pinned[0]),
        ("alphaapp", pinned[1]),
    ]
    record = json.loads((repo / "clones/alpha/clones.json").read_text(encoding="utf-8"))
    assert [item["commit"] for item in record["components"]] == list(pinned)
    assert (repo / "clones/alpha/alphalib/code.R").is_file()
    marker = repo / "clones/alpha/alphalib/kept"
    marker.write_text("", encoding="utf-8")
    assert clone_tool(repo, "alpha") == clones
    assert marker.is_file()


def test_changed_pin_clones_again(repo: Path, pinned: tuple[str, str], tmp_path: Path) -> None:
    clone_tool(repo, "alpha")
    marker = repo / "clones/alpha/alphalib/kept"
    marker.write_text("", encoding="utf-8")
    other, commit = _source(tmp_path / "other")
    replace_in(repo / "tools/alpha.yaml", f"file://{tmp_path / 'alphalib'}", other)
    replace_in(repo / "tools/alpha.yaml", "version: v1.2.0", f'version: "{commit}"')
    assert clone_tool(repo, "alpha")[0].commit == commit
    assert not marker.exists()


def test_failed_clone_is_reported(repo: Path, tmp_path: Path) -> None:
    replace_in(
        repo / "tools/alpha.yaml", "https://example.org/alpha/alphalib", f"file://{tmp_path}/no"
    )
    with pytest.raises(QpdaError, match="git fetch"):
        clone_tool(repo, "alpha")


def test_run_copies_are_read_only_and_have_no_git(
    repo: Path, pinned: tuple[str, str], tmp_path: Path
) -> None:
    clone_tool(repo, "alpha")
    clones = load_clones(repo, "alpha", load_tool(repo, "alpha").components)
    run_dir = tmp_path / "run"
    copy_sources(repo, "alpha", clones, run_dir)
    code = run_dir / "src/alphalib/code.R"
    assert code.read_text(encoding="utf-8") == "f <- function(x) x\n"
    assert not (run_dir / "src/alphalib/.git").exists()
    assert not os.access(code, os.W_OK)
    assert not os.access(code.parent, os.W_OK)
