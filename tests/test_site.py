"""Tests for staging the site source."""

from __future__ import annotations

import re
import shutil
from pathlib import Path

from qpda_partlist_review.partlist import load_partlist
from qpda_partlist_review.site import (
    escape_tags,
    report_page,
    results_first,
    split_front_matter,
    stage_site,
    titled,
)
from support import ALPHA_ADVERSARY_RUN, ALPHA_RUN, BETA_RUN, CODEX_RUN, replace_in

LINK = re.compile(r"\]\(([^)#]+)(?:#[^)]*)?\)")


def test_site_has_the_comparison_docs_reports_and_downloads(repo: Path) -> None:
    (repo / "docs" / "assets").mkdir(parents=True)
    (repo / "docs" / "assets" / "site.css").write_text("body {}\n", encoding="utf-8")
    for name in ("partlist.md", "criteria.md", "running.md"):
        (repo / "docs" / name).write_text("# Page\n", encoding="utf-8")
    (repo / "config.yaml").write_text("models: []\n", encoding="utf-8")
    site = stage_site(repo)
    assert site == repo / "build" / "site-src"
    index = (site / "index.md").read_text(encoding="utf-8")
    assert index.startswith('---\ntitle: "QPDA tools compared part by part"\nhide:\n  - navigation')
    assert "\n# QPDA tools compared part by part\n" in index
    assert (site / "docs" / "partlist.md").is_file()
    assert (site / "docs" / "assets" / "site.css").is_file()
    assert (site / "partlist.yaml").is_file()
    assert (site / "config.yaml").is_file()
    for run in (ALPHA_RUN, BETA_RUN, CODEX_RUN):
        assert (site / run / "report.md").is_file()
        assert (site / run / "session.jsonl").is_file()
    assert (site / CODEX_RUN / "run.json").is_file()
    assert (site / ALPHA_ADVERSARY_RUN / "adversary.md").is_file()


def test_report_page_has_a_title_and_a_line_about_the_run(repo: Path) -> None:
    site = stage_site(repo)
    report = (site / ALPHA_RUN / "report.md").read_text(encoding="utf-8")
    assert report.startswith("---\nhide:\n  - navigation\ntitle:")
    assert "\n# alpha: Normalisation, review\n" in report
    assert (
        "By claude-opus-4-1 with claude-code 2.1.309, 2026-12-05. Checked by: "
        "[pi-anthropic-claude-sonnet-4-5](adversary/pi-anthropic-claude-sonnet-4-5/adversary.md). "
        "Run files: [session.jsonl](session.jsonl)."
    ) in report
    codex = (site / CODEX_RUN / "report.md").read_text(encoding="utf-8")
    assert "By gpt-6.2-sol with codex 0.174.0, 2026-12-08. No adversary review yet." in codex
    assert "Run files: [session.jsonl](session.jsonl), [run.json](run.json)." in codex
    adversary = (site / ALPHA_ADVERSARY_RUN / "adversary.md").read_text(encoding="utf-8")
    assert "\n# alpha: Normalisation, adversary review\n" in adversary
    assert "Checks the [review by claude-code-claude-opus-4-1](../../report.md)." in adversary


def test_report_page_shows_results_before_the_prompt(repo: Path) -> None:
    page = report_page(repo / ALPHA_RUN / "report.md", load_partlist(repo), "Note.")
    assert page.index("## Headline") < page.index("## Prompt")
    assert "\n# Prompt" not in page


def test_results_first_reorders_sections_and_lowers_headings() -> None:
    body = "intro\n# Prompt\np\n## Sub\n# Method\n```\n# not a heading\n```\n# Verdicts\nv\n# Headline\nh"
    assert results_first(body).split("\n") == [
        "intro",
        "## Headline",
        "h",
        "## Verdicts",
        "v",
        "## Prompt",
        "p",
        "### Sub",
        "## Method",
        "```",
        "# not a heading",
        "```",
    ]


def test_relative_links_of_staged_pages_resolve(repo: Path) -> None:
    (repo / "docs").mkdir()
    for name in ("criteria.md", "running.md"):
        (repo / "docs" / name).write_text("# Page\n", encoding="utf-8")
    site = stage_site(repo)
    pages = [site / "index.md", *site.rglob("report.md"), *site.rglob("adversary.md")]
    for page in pages:
        for target in LINK.findall(page.read_text(encoding="utf-8")):
            if not target.startswith(("http://", "https://")):
                assert (page.parent / target).exists(), f"{page}: {target}"


def test_staging_replaces_an_earlier_site(repo: Path) -> None:
    stale = stage_site(repo) / "stale.md"
    stale.write_text("old", encoding="utf-8")
    shutil.rmtree(repo / BETA_RUN)
    site = stage_site(repo)
    assert not stale.exists()
    assert not (site / BETA_RUN).exists()


def test_placeholders_in_reports_stay_visible(repo: Path) -> None:
    replace_in(repo / ALPHA_RUN / "report.md", "Synthetic report", "Cloned to <run-dir>; `a<b>`")
    report = (stage_site(repo) / ALPHA_RUN / "report.md").read_text(encoding="utf-8")
    assert "Cloned to &lt;run-dir>; `a<b>`" in report


def test_escape_tags_leaves_code_comments_and_autolinks() -> None:
    text = "a <b> c `<d>` <https://example.org> 1 < 2\n```\n<e>\n```\n</f> <!-- g -->"
    assert escape_tags(text) == (
        "a &lt;b> c `<d>` <https://example.org> 1 < 2\n```\n<e>\n```\n&lt;/f> <!-- g -->"
    )


def test_bare_brackets_are_escaped_and_links_kept() -> None:
    text = "it document[s] this [link](a.md) ![img](b.png) [ref][r] `x[1]` - [ ] todo\n[r]: c.md"
    assert escape_tags(text) == (
        "it document\\[s\\] this [link](a.md) ![img](b.png) [ref][r] `x[1]` - \\[ \\] todo\n[r]: c.md"
    )


def test_pages_without_front_matter() -> None:
    assert split_front_matter("# Title\n") == ("", "# Title\n")
    assert split_front_matter("---\ntitle: x\n") == ("", "---\ntitle: x\n")
    assert titled("# Title <x>\n") == "# Title &lt;x>\n"
    assert titled("---\nauthor: a\n---\nbody") == "---\nauthor: a\n---\n\nbody"
