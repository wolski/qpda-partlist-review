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


def _commit(repository: Path, author: str, date: str, *trailers: str) -> None:
    _git(
        repository,
        "commit",
        "--allow-empty",
        "-q",
        "-m",
        "\n\n".join((f"work by {author}", *trailers)),
        f"--author={author} <{author.lower()}@example.org>",
        date=date,
    )


@pytest.fixture
def local_repository(tmp_path: Path) -> Path:
    """Return a local git repository: three commits by two authors, tags v1 and v2."""
    repository = tmp_path / "upstream"
    repository.mkdir()
    _git(repository, "init", "-q")
    (repository / "R").mkdir()
    (repository / "R" / "analysis.R").write_text(
        "# A comment\n\nfit <- function(x) x\nplot_it <- function(x) plot(x)\n", encoding="utf-8"
    )
    (repository / "tests").mkdir()
    (repository / "tests" / "test.R").write_text("stopifnot(TRUE)\n", encoding="utf-8")
    (repository / ".github/workflows").mkdir(parents=True)
    (repository / ".github/workflows/check.yml").write_text(
        "steps:\n  - run: Rscript -e 'covr::package_coverage()'\n", encoding="utf-8"
    )
    (repository / "coverage.xml").write_text('<coverage line-rate="0.75"/>', encoding="utf-8")
    _git(repository, "add", ".")
    _commit(repository, "Ada", "2020-01-02T10:00:00")
    _commit(repository, "Bob", "2021-05-06T10:00:00", "Assisted-by: AI coding agent")
    _git(repository, "tag", "v1")
    _commit(repository, "Ada", "2022-07-08T10:00:00", "Co-authored-by: Codex <bot@example.com>")
    _git(repository, "tag", "v2")
    return repository


def test_git_history_stops_at_the_pinned_version(local_repository: Path) -> None:
    history = git_history(str(local_repository), "v1")
    assert (history.first_commit, history.last_commit) == ("2020-01-02", "2021-05-06")
    assert (history.commits, history.contributors, history.tags) == (2, 2, 1)
    stats = history.stats
    assert stats is not None
    assert (stats.first_ai_date, stats.ai_commits) == ("2021-05-06", 1)
    assert stats.first_ai_revision == stats.revision == stats.last_revision
    assert stats.first_revision != stats.last_revision
    assert stats.source_lines == 2
    assert stats.ci_paths == (".github/workflows/check.yml",)
    assert stats.coverage_configured
    assert (stats.coverage_percent, stats.coverage_source) == (75.0, "coverage.xml")
    assert git_history(str(local_repository), "v2").commits == 3


def test_git_history_reports_unknown_versions(local_repository: Path) -> None:
    with pytest.raises(QpdaError, match=r"git -C .* log .* failed"):
        git_history(str(local_repository), "v9")


def test_coverage_uses_the_successful_job_at_the_exact_pin(
    local_repository: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _git(local_repository, "rm", "coverage.xml")
    _commit(local_repository, "Ada", "2022-07-10T10:00:00")
    revision = subprocess.check_output(
        ["git", "-C", str(local_repository), "rev-parse", "HEAD"], text=True
    ).strip()
    workflow = ".github/workflows/check.yml"
    api = "repos/org/repo/actions"
    responses = {
        f"{api}/runs?head_sha={revision}&status=success&per_page=30": json.dumps(
            {
                "workflow_runs": [
                    {"path": workflow, "head_sha": "c" * 40, "id": 10},
                    {"path": workflow, "head_sha": revision, "id": 20},
                ]
            }
        ),
        f"{api}/runs/20/jobs?per_page=50": json.dumps(
            {
                "jobs": [
                    {
                        "id": 31,
                        "conclusion": "success",
                        "steps": [{"name": "Report coverage", "conclusion": "success"}],
                    }
                ]
            }
        ),
        f"{api}/jobs/31/logs": "2026-12-09T12:00Z TOTAL       800    110    86%\n",
    }

    def github_api(executable: str, endpoint: str) -> str:
        assert executable == "/test/gh"
        return responses[endpoint]

    def git_command(*arguments: str) -> str:
        command = ["git", *arguments]
        if arguments[0] == "clone":
            command[-2] = str(local_repository)
        return subprocess.check_output(command, text=True, stderr=subprocess.DEVNULL)

    def locate(executable: str) -> str:
        assert executable == "gh"
        return "/test/gh"

    def no_codecov(url: str) -> object:
        raise QpdaError(f"No Codecov report for {url}")

    monkeypatch.setattr("qpda_partlist_review.profile._git", git_command)
    monkeypatch.setattr("qpda_partlist_review.profile.fetch_json", no_codecov)
    monkeypatch.setattr("qpda_partlist_review.profile.shutil.which", locate)
    monkeypatch.setattr("qpda_partlist_review.profile._gh", github_api)
    stats = git_history("https://github.com/org/repo", revision).stats
    assert stats is not None
    assert (stats.coverage_percent, stats.coverage_source) == (
        86.0,
        "https://github.com/org/repo/actions/runs/20/job/31",
    )
