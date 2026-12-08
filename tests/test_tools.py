"""Tests for reading and validating tool entries."""

from __future__ import annotations

from pathlib import Path

import pytest

from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.tools import load_tool, tool_ids
from support import replace_in


def test_load_tool_reads_components_papers_and_parts(repo: Path) -> None:
    entry = load_tool(repo, "alpha")
    assert entry.title == "Alpha suite"
    assert entry.date == "2026-12-01"
    assert [component.name for component in entry.components] == ["alphalib", "alphaapp"]
    assert entry.papers == ("10.1234/alpha.2024.1",)
    claim = entry.claim("normalisation")
    assert claim.claimed
    assert claim.components == ("alphalib",)
    assert claim.features[1].implementation == 'normalise(method = "robscale")'
    assert not entry.claim("ui").claimed
    assert entry.claim("ui").features == ()


def test_quoted_date_is_kept(repo: Path) -> None:
    assert load_tool(repo, "beta").date == "2026-12-02"


def test_part_components_are_the_listed_ones(repo: Path) -> None:
    entry = load_tool(repo, "alpha")
    assert [c.name for c in entry.part_components("normalisation")] == ["alphalib"]


def test_part_without_components_uses_all_components(repo: Path) -> None:
    entry = load_tool(repo, "alpha")
    assert [c.name for c in entry.part_components("ui")] == ["alphalib", "alphaapp"]


def test_tool_ids_lists_entries(repo: Path) -> None:
    assert tool_ids(repo) == ["alpha", "beta"]


def test_unknown_part_of_tool(repo: Path) -> None:
    with pytest.raises(QpdaError, match="tool 'alpha' has no part 'io'"):
        load_tool(repo, "alpha").claim("io")


@pytest.mark.parametrize(
    ("old", "new", "message"),
    [
        ("  ui:\n    claimed: false\n", "", "parts ui are missing; every part in partlist.yaml"),
        ("  ui:\n", "  io:\n    claimed: false\n  ui:\n", "parts io are not in partlist.yaml"),
        ("components: [alphalib]", "components: [alphagui]", "unknown component 'alphagui'"),
        ("    claimed: true", "    claimed: false", "claimed is false but features are declared"),
        ("tool: alpha", "tool: gamma", "tool is 'gamma', but the file name says 'alpha'"),
        ("schema: 1", "schema: 3", "unsupported schema 3"),
        ("date: 2026-12-01", "date: 5", "expected a date YYYY-MM-DD"),
        ("version: v1.2.0", "version: 1.10", "expected a string, got 1.1; quote it in YAML"),
        ("    claimed: true", "    claimed: yes please", "expected true or false"),
        ("  - name: alphaapp", "  - name: alphalib", "duplicate component 'alphalib'"),
    ],
)
def test_invalid_tool_entry_is_rejected(repo: Path, old: str, new: str, message: str) -> None:
    replace_in(repo / "tools" / "alpha.yaml", old, new)
    with pytest.raises(QpdaError, match=message):
        load_tool(repo, "alpha")


def test_missing_tool_entry(repo: Path) -> None:
    with pytest.raises(QpdaError, match=r"gamma\.yaml: file not found"):
        load_tool(repo, "gamma")
