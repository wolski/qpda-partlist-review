"""Tests for reading and validating tool entries."""

from __future__ import annotations

from pathlib import Path

import pytest

from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.tools import load_tool, tool_ids
from support import replace_in


def test_load_tool_reads_components_and_papers(repo: Path) -> None:
    entry = load_tool(repo, "alpha")
    assert entry.title == "Alpha suite"
    assert [component.name for component in entry.components] == ["alphalib", "alphaapp"]
    assert entry.components[1].version == "0123456789abcdef0123456789abcdef01234567"
    assert entry.papers == ("10.1234/alpha.2024.1",)
    assert entry.excluded_parts == ()


def test_tool_without_papers(repo: Path) -> None:
    assert load_tool(repo, "beta").papers == ()


def test_tool_ids_lists_entries(repo: Path) -> None:
    assert tool_ids(repo) == ["alpha", "beta"]


@pytest.mark.parametrize(
    ("old", "new", "message"),
    [
        ("tool: alpha", "tool: gamma", "tool is 'gamma', but the file name says 'alpha'"),
        ("schema: 1", "schema: 3", "unsupported schema 3"),
        ("version: v1.2.0", "version: 1.10", "expected a string, got 1.1; quote it in YAML"),
        ("  - name: alphaapp", "  - name: alphalib", "duplicate component 'alphalib'"),
        ("papers:", "    parts: [missing]\npapers:", 'parts: "missing" is not one of'),
        ("papers:", "    parts: []\npapers:", "expected at least one part id"),
        ("papers:", "    parts: [ui, ui]\npapers:", "duplicate part id 'ui'"),
        ("papers:", "excluded_parts: [missing]\npapers:", 'excluded_parts: "missing"'),
        ("papers:", "excluded_parts: [ui, ui]\npapers:", "duplicate part id 'ui'"),
    ],
)
def test_invalid_tool_entry_is_rejected(repo: Path, old: str, new: str, message: str) -> None:
    replace_in(repo / "tools" / "alpha.yaml", old, new)
    with pytest.raises(QpdaError, match=message):
        load_tool(repo, "alpha")


@pytest.mark.parametrize("exclusion", ["", "excluded_parts: [normalisation]\n"])
def test_tool_must_cover_every_part(repo: Path, exclusion: str) -> None:
    path = repo / "tools/alpha.yaml"
    entry = path.read_text(encoding="utf-8").replace(
        "    language: R", "    language: R\n    parts: [ui]"
    )
    path.write_text(entry.replace("papers:", f"{exclusion}papers:"), encoding="utf-8")
    with pytest.raises(QpdaError, match="no component configured for normalisation"):
        load_tool(repo, "alpha")


def test_missing_tool_entry(repo: Path) -> None:
    with pytest.raises(QpdaError, match=r"gamma\.yaml: file not found"):
        load_tool(repo, "gamma")
