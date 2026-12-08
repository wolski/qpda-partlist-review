"""Tests for staging the site source."""

from __future__ import annotations

import re
import shutil
from pathlib import Path

from qpda_partlist_review.site import escape_tags, stage_site, with_note
from support import ALPHA_ADVERSARY_RUN, ALPHA_RUN, BETA_RUN, CODEX_RUN, replace_in

LINK = re.compile(r"\]\(([^)#]+)(?:#[^)]*)?\)")


def test_site_has_the_comparison_docs_reports_and_downloads(repo: Path) -> None:
    (repo / "docs").mkdir()
    (repo / "docs" / "partlist.md").write_text("# Parts\n", encoding="utf-8")
    (repo / "config.yaml").write_text("models: []\n", encoding="utf-8")
    site = stage_site(repo)
    assert site == repo / "build" / "site-src"
    index = (site / "index.md").read_text(encoding="utf-8")
    assert index.startswith('---\ntitle: "QPDA tools compared part by part"\n---\n\n# QPDA tools')
    assert (site / "docs" / "partlist.md").is_file()
    assert (site / "partlist.yaml").is_file()
    assert (site / "config.yaml").is_file()
    for run in (ALPHA_RUN, BETA_RUN, CODEX_RUN):
        assert (site / run / "report.md").is_file()
        assert (site / run / "session.jsonl").is_file()
    assert (site / CODEX_RUN / "run.json").is_file()
    assert (site / ALPHA_ADVERSARY_RUN / "adversary.md").is_file()


def test_report_pages_link_their_run_files_and_adversaries(repo: Path) -> None:
    site = stage_site(repo)
    report = (site / ALPHA_RUN / "report.md").read_text(encoding="utf-8")
    assert (
        "\n---\n\n# alpha — Normalisation: AI-assisted part review\n\n"
        "Run files: [session.jsonl](session.jsonl). Adversary reviews: "
        "[pi-anthropic-claude-sonnet-4-5](adversary/pi-anthropic-claude-sonnet-4-5/adversary.md)."
    ) in report
    codex = (site / CODEX_RUN / "report.md").read_text(encoding="utf-8")
    assert "Run files: [session.jsonl](session.jsonl), [run.json](run.json). " in codex
    assert "Adversary reviews: none." in codex
    adversary = (site / ALPHA_ADVERSARY_RUN / "adversary.md").read_text(encoding="utf-8")
    assert "Checked report: [claude-code-claude-opus-4-1](../../report.md)." in adversary


def test_relative_links_of_staged_pages_resolve(repo: Path) -> None:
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


def test_escape_tags_leaves_code_and_autolinks() -> None:
    text = "a <b> c `<d>` <https://example.org> 1 < 2\n```\n<e>\n```\n</f> <!-- g -->"
    assert escape_tags(text) == (
        "a &lt;b> c `<d>` <https://example.org> 1 < 2\n```\n<e>\n```\n&lt;/f> &lt;!-- g -->"
    )


def test_note_on_a_page_without_front_matter() -> None:
    assert with_note("# Title\n", "Note.") == "Note.\n\n# Title\n"
    assert with_note("---\ntitle: x\n", "Note.") == "Note.\n\n---\ntitle: x\n"
