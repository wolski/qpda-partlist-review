"""The relative links of the hand-written and rendered pages must resolve in the repository."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from qpda_partlist_review.partlist import load_partlist
from support import REPO_ROOT

LINK = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")

PAGES = [REPO_ROOT / "README.md", *sorted((REPO_ROOT / "docs").glob("*.md"))]


@pytest.mark.parametrize("page", PAGES, ids=lambda page: page.name)
def test_relative_links_resolve(page: Path) -> None:
    for target in LINK.findall(page.read_text(encoding="utf-8")):
        if not target.startswith(("http://", "https://", "mailto:")):
            assert (page.parent / target).exists(), f"{page.name}: {target}"


def test_every_docs_page_is_in_the_navigation() -> None:
    navigation = (REPO_ROOT / "docs" / "mkdocs.yml").read_text(encoding="utf-8")
    for page in sorted((REPO_ROOT / "docs").glob("*.md")):
        assert f": {page.name}" in navigation, page.name


def test_qpda_standards_cover_exactly_the_criteria_without_an_ropensci_standard() -> None:
    partlist = load_partlist(REPO_ROOT)
    own = {c.id for part in partlist.parts for c in part.criteria if not c.standards}
    page = (REPO_ROOT / "docs" / "qpda-standards.md").read_text(encoding="utf-8")
    assert set(re.findall(r"^### ([A-Z]+-[A-Z]+-[A-Z]+)$", page, re.MULTILINE)) == own
