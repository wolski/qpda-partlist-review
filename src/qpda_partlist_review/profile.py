"""Measured tool profiles: citations from OpenAlex and repository history from git.

``profile_tool`` writes ``tools/<tool>.profile.json``; the network and git are reached only
through the injectable ``fetch`` and ``git`` functions.
"""

from __future__ import annotations

import datetime as dt
import json
import subprocess
import tempfile
import urllib.parse
import urllib.request
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.fields import integer, mapping, mappings, text
from qpda_partlist_review.tools import TOOLS_DIR, load_tool

OPENALEX_WORKS = "https://api.openalex.org/works/doi:"
"""OpenAlex works endpoint, followed by a DOI."""

USER_AGENT = "qpda-partlist-review"
"""User agent sent with HTTP requests."""


@dataclass(frozen=True)
class GitHistory:
    """History of a repository up to a pinned version.

    Attributes:
        first_commit: Author date (YYYY-MM-DD) of the oldest commit.
        last_commit: Author date (YYYY-MM-DD) of the newest commit.
        commits: Number of commits reachable from the version.
        contributors: Number of distinct author e-mail addresses among those commits.
        tags: Number of tags reachable from the version.
    """

    first_commit: str
    last_commit: str
    commits: int
    contributors: int
    tags: int


@dataclass(frozen=True)
class ComponentProfile:
    """Measured history of one component."""

    name: str
    repository: str
    version: str
    history: GitHistory
    source: str


@dataclass(frozen=True)
class PaperProfile:
    """Measured citations of one paper."""

    doi: str
    cited_by_count: int
    source: str


@dataclass(frozen=True)
class ToolProfile:
    """The content of ``tools/<tool>.profile.json``."""

    tool: str
    measured_on: str
    components: tuple[ComponentProfile, ...]
    papers: tuple[PaperProfile, ...]


type FetchJson = Callable[[str], object]
"""Function returning the parsed JSON body of a URL."""

type GitHistoryFunction = Callable[[str, str], GitHistory]
"""Function returning the history of a repository URL up to a version."""


def openalex_url(doi: str) -> str:
    """Return the OpenAlex works URL for a DOI."""
    return OPENALEX_WORKS + urllib.parse.quote(doi, safe="/")


def fetch_json(url: str) -> object:
    """Return the parsed JSON body of an HTTP(S) or file URL.

    Raises:
        QpdaError: If the URL cannot be read or the body is not JSON.
    """
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            body: bytes = response.read()
        return json.loads(body)
    except (OSError, ValueError) as error:
        raise QpdaError(f"{url}: {error}") from error


def git_history(repository: str, version: str) -> GitHistory:
    """Measure a repository's history up to ``version`` from a blobless clone.

    Args:
        repository: Clone URL or local path.
        version: Tag, branch or commit SHA.

    Returns:
        The measured history.

    Raises:
        QpdaError: If cloning or a git command fails.
    """
    with tempfile.TemporaryDirectory(prefix="qpda-profile-") as tmp:
        clone = str(Path(tmp) / "repo")
        _git("clone", "--quiet", "--filter=blob:none", "--no-checkout", "--", repository, clone)
        log = _git("-C", clone, "log", "--format=%as %aE", "--end-of-options", version)
        tags = _git("-C", clone, "tag", f"--merged={version}")
    entries = [line.split(" ", 1) for line in log.splitlines() if line]
    dates = [entry[0] for entry in entries]
    if not dates:
        raise QpdaError(f"{repository} at {version}: no commits")
    return GitHistory(
        first_commit=min(dates),
        last_commit=max(dates),
        commits=len(dates),
        contributors=len({entry[1].lower() for entry in entries if len(entry) == 2}),
        tags=len([line for line in tags.splitlines() if line]),
    )


def profile_path(root: Path, tool_id: str) -> Path:
    """Return the path of a tool's profile."""
    return root / TOOLS_DIR / f"{tool_id}.profile.json"


def profile_tool(
    root: Path,
    tool_id: str,
    fetch: FetchJson = fetch_json,
    git: GitHistoryFunction = git_history,
) -> Path:
    """Measure a tool and write ``tools/<tool>.profile.json``.

    Each component's history is measured at its pinned version; each paper's citation count
    comes from OpenAlex. Every value records its source, and the file records the date.

    Args:
        root: Repository root.
        tool_id: Tool id.
        fetch: Returns the parsed JSON of a URL.
        git: Returns the history of a repository up to a version.

    Returns:
        Path of the written profile.

    Raises:
        QpdaError: If the tool entry is invalid or a measurement fails.
    """
    entry = load_tool(root, tool_id)
    components = [
        ComponentProfile(
            name=component.name,
            repository=component.repository,
            version=component.version,
            history=git(component.repository, component.version),
            source=(
                f"git clone --filter=blob:none {component.repository}; "
                f"git log {component.version}; git tag --merged {component.version}"
            ),
        )
        for component in entry.components
    ]
    papers = [_paper(doi, fetch) for doi in entry.papers]
    profile = ToolProfile(
        tool=tool_id,
        measured_on=dt.date.today().isoformat(),
        components=tuple(components),
        papers=tuple(papers),
    )
    path = profile_path(root, tool_id)
    path.write_text(
        json.dumps(_profile_json(profile), indent=2, ensure_ascii=False) + "\n", "utf-8"
    )
    return path


def load_profile(root: Path, tool_id: str) -> ToolProfile | None:
    """Read a tool's profile, or return None if the tool has not been profiled.

    Raises:
        QpdaError: If the profile exists but is invalid.
    """
    path = profile_path(root, tool_id)
    if not path.is_file():
        return None
    where = f"{TOOLS_DIR}/{path.name}"
    try:
        data = mapping(json.loads(path.read_text(encoding="utf-8")), where)
    except json.JSONDecodeError as error:
        raise QpdaError(f"{where}: invalid JSON: {error}") from error
    return ToolProfile(
        tool=text(data, "tool", where),
        measured_on=text(data, "measured_on", where),
        components=tuple(
            ComponentProfile(
                name=text(item, "name", label),
                repository=text(item, "repository", label),
                version=text(item, "version", label),
                history=GitHistory(
                    first_commit=text(item, "first_commit", label),
                    last_commit=text(item, "last_commit", label),
                    commits=integer(item, "commits", label),
                    contributors=integer(item, "contributors", label),
                    tags=integer(item, "tags", label),
                ),
                source=text(item, "source", label),
            )
            for item, label in mappings(data, "components", where)
        ),
        papers=tuple(
            PaperProfile(
                doi=text(item, "doi", label),
                cited_by_count=integer(item, "cited_by_count", label),
                source=text(item, "source", label),
            )
            for item, label in mappings(data, "papers", where)
        ),
    )


def _paper(doi: str, fetch: FetchJson) -> PaperProfile:
    url = openalex_url(doi)
    work = mapping(fetch(url), url)
    return PaperProfile(doi=doi, cited_by_count=integer(work, "cited_by_count", url), source=url)


def _profile_json(profile: ToolProfile) -> dict[str, object]:
    return {
        "schema": 1,
        "tool": profile.tool,
        "measured_on": profile.measured_on,
        "components": [
            {
                "name": component.name,
                "repository": component.repository,
                "version": component.version,
                "first_commit": component.history.first_commit,
                "last_commit": component.history.last_commit,
                "commits": component.history.commits,
                "contributors": component.history.contributors,
                "tags": component.history.tags,
                "source": component.source,
            }
            for component in profile.components
        ],
        "papers": [
            {"doi": paper.doi, "cited_by_count": paper.cited_by_count, "source": paper.source}
            for paper in profile.papers
        ],
    }


def _git(*arguments: str) -> str:
    command = ["git", *arguments]
    completed = subprocess.run(command, capture_output=True, text=True, check=False)
    if completed.returncode != 0:
        raise QpdaError(f"{' '.join(command)} failed: {completed.stderr.strip()}")
    return completed.stdout
