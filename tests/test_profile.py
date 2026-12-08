"""Tests for tool profiles, with recorded OpenAlex responses and local git repositories."""

from __future__ import annotations

import datetime as dt
import json
import os
import subprocess
from pathlib import Path

import pytest

from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.profile import (
    GitHistory,
    fetch_json,
    git_history,
    load_profile,
    openalex_url,
    profile_tool,
)
from support import DATA

WORK = DATA / "openalex" / "work.json"
"""Recorded OpenAlex works response."""

HISTORY = GitHistory(
    first_commit="2019-03-01", last_commit="2026-11-30", commits=812, contributors=9, tags=41
)


def _recorded_openalex(url: str) -> object:
    assert url == "https://api.openalex.org/works/doi:10.1234/alpha.2024.1"
    return json.loads(WORK.read_text(encoding="utf-8"))


def _fake_git(repository: str, version: str) -> GitHistory:
    assert repository.startswith("https://example.org/alpha/")
    assert version in ("v1.2.0", "0123456789abcdef0123456789abcdef01234567")
    return HISTORY


def test_profile_tool_writes_measurements_and_sources(repo: Path) -> None:
    path = profile_tool(repo, "alpha", fetch=_recorded_openalex, git=_fake_git)
    assert path == repo / "tools" / "alpha.profile.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    assert data["measured_on"] == dt.date.today().isoformat()
    assert data["papers"] == [
        {
            "doi": "10.1234/alpha.2024.1",
            "cited_by_count": 42,
            "source": "https://api.openalex.org/works/doi:10.1234/alpha.2024.1",
        }
    ]
    first = data["components"][0]
    assert (first["name"], first["commits"], first["tags"]) == ("alphalib", 812, 41)
    assert first["source"].startswith("git clone --filter=blob:none https://example.org/alpha/")
    profile = load_profile(repo, "alpha")
    assert profile is not None
    assert profile.components[1].history == HISTORY
    assert profile.papers[0].cited_by_count == 42


def test_unexpected_openalex_response_is_reported(repo: Path) -> None:
    with pytest.raises(QpdaError, match="missing key 'cited_by_count'"):
        profile_tool(repo, "alpha", fetch=lambda url: {"id": url}, git=_fake_git)


def test_missing_and_invalid_profiles(repo: Path) -> None:
    assert load_profile(repo, "beta") is None
    (repo / "tools" / "beta.profile.json").write_text("{", encoding="utf-8")
    with pytest.raises(QpdaError, match="invalid JSON"):
        load_profile(repo, "beta")


def test_openalex_url_quotes_the_doi() -> None:
    assert openalex_url("10.1002/(SICI)1097") == (
        "https://api.openalex.org/works/doi:10.1002/%28SICI%291097"
    )


def test_fetch_json_reads_a_url() -> None:
    assert fetch_json(WORK.as_uri()) == json.loads(WORK.read_text(encoding="utf-8"))


def test_fetch_json_reports_failures(tmp_path: Path) -> None:
    with pytest.raises(QpdaError, match=r"missing\.json"):
        fetch_json((tmp_path / "missing.json").as_uri())
    broken = tmp_path / "broken.json"
    broken.write_text("{", encoding="utf-8")
    with pytest.raises(QpdaError, match=r"broken\.json"):
        fetch_json(broken.as_uri())


def _git(repository: Path, *arguments: str, date: str = "2020-01-01T12:00:00") -> None:
    environment = {
        **os.environ,
        "GIT_CONFIG_GLOBAL": os.devnull,
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_AUTHOR_DATE": date,
        "GIT_COMMITTER_DATE": date,
        "GIT_COMMITTER_NAME": "Committer",
        "GIT_COMMITTER_EMAIL": "committer@example.org",
    }
    subprocess.run(
        ["git", "-C", str(repository), *arguments], check=True, env=environment, capture_output=True
    )


def _commit(repository: Path, author: str, date: str) -> None:
    _git(
        repository,
        "commit",
        "--allow-empty",
        "-q",
        "-m",
        f"work by {author}",
        f"--author={author} <{author.lower()}@example.org>",
        date=date,
    )


@pytest.fixture
def local_repository(tmp_path: Path) -> Path:
    """Return a local git repository: three commits by two authors, tags v1 and v2."""
    repository = tmp_path / "upstream"
    repository.mkdir()
    _git(repository, "init", "-q")
    _commit(repository, "Ada", "2020-01-02T10:00:00")
    _commit(repository, "Bob", "2021-05-06T10:00:00")
    _git(repository, "tag", "v1")
    _commit(repository, "Ada", "2022-07-08T10:00:00")
    _git(repository, "tag", "v2")
    return repository


def test_git_history_stops_at_the_pinned_version(local_repository: Path) -> None:
    assert git_history(str(local_repository), "v1") == GitHistory(
        first_commit="2020-01-02", last_commit="2021-05-06", commits=2, contributors=2, tags=1
    )
    assert git_history(str(local_repository), "v2").commits == 3


def test_git_history_reports_unknown_versions(local_repository: Path) -> None:
    with pytest.raises(QpdaError, match=r"git -C .* log .* failed"):
        git_history(str(local_repository), "v9")
