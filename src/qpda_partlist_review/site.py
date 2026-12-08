"""Staging of the site source: the comparison, the docs pages and every report in one folder.

The documentation system builds a site from one folder, but the pages live in three places:
``docs/``, ``reviews/`` and the assembled comparison. :func:`stage_site` collects them in
``build/site-src/``; ``mkdocs.yml`` at the repository root points there.
"""

from __future__ import annotations

import re
import shutil
from pathlib import Path

from qpda_partlist_review.assemble import assemble
from qpda_partlist_review.check import SESSION_FILE
from qpda_partlist_review.partlist import PARTLIST_FILE
from qpda_partlist_review.reports import ADVERSARY_FILE, REPORT_FILE
from qpda_partlist_review.runinfo import RUN_INFO_FILE

SITE_SOURCE = Path("build") / "site-src"
"""Staged site source, relative to the repository root."""

ROOT_FILES = (PARTLIST_FILE, "config.yaml")
"""Files at the repository root that docs pages link to; staged as downloads."""

INDEX_NOTE = "One criteria table and one feature table per part; reasons, reports, defects and tool profiles follow."
"""Paragraph below the title of the front page."""

TAG_START = re.compile(r"<(?=[A-Za-z/!?])(?!https?://)")
"""A "<" that would open an HTML tag; reports use such text for placeholders like <run-dir>."""


def stage_site(root: Path) -> Path:
    """Assemble the comparison and collect the site source under ``build/site-src/``.

    The folder is emptied first. It receives the comparison as ``index.md``, the pages of
    ``docs/`` in ``docs/``, the root files those pages link to, and every review and adversary
    review at its path under ``reviews/``, with its session file and ``run.json`` next to it.
    Each report page gets a line of links to those files below its front matter. Text that
    would be read as an HTML tag is escaped in the comparison and the reports, so placeholders
    such as ``<run-dir>`` stay visible and report text cannot inject markup.

    Args:
        root: Repository root.

    Returns:
        The staged folder.

    Raises:
        QpdaError: If assembling the comparison fails.
    """
    comparison = assemble(root)
    target = root / SITE_SOURCE
    if target.exists():
        shutil.rmtree(target)
    (target / "docs").mkdir(parents=True)
    _write(target / "index.md", with_note(comparison.read_text(encoding="utf-8"), INDEX_NOTE))
    for page in sorted((root / "docs").glob("*.md")):
        shutil.copyfile(page, target / "docs" / page.name)
    for name in ROOT_FILES:
        if (root / name).is_file():
            shutil.copyfile(root / name, target / name)
    for report in sorted((root / "reviews").glob(f"*/*/*/{REPORT_FILE}")):
        run_dir = report.parent
        staged = target / run_dir.relative_to(root)
        adversaries = sorted(run_dir.glob(f"adversary/*/{ADVERSARY_FILE}"))
        links = [
            f"[{path.parent.name}](adversary/{path.parent.name}/{ADVERSARY_FILE})"
            for path in adversaries
        ]
        note = f"Adversary reviews: {', '.join(links) or 'none'}."
        _stage_run(run_dir, staged, REPORT_FILE, note)
        for adversary in adversaries:
            note = f"Checked report: [{run_dir.name}](../../{REPORT_FILE})."
            _stage_run(
                adversary.parent, staged / "adversary" / adversary.parent.name, ADVERSARY_FILE, note
            )
    return target


def escape_tags(text: str) -> str:
    """Escape every "<" that would open an HTML tag, outside code.

    Fenced code blocks and inline code spans are left alone, and so are autolinks such as
    ``<https://example.org>``.
    """
    lines: list[str] = []
    fenced = False
    for line in text.split("\n"):
        if line.lstrip().startswith(("```", "~~~")):
            fenced = not fenced
        elif not fenced:
            pieces = line.split("`")
            pieces[::2] = [TAG_START.sub("&lt;", piece) for piece in pieces[::2]]
            line = "`".join(pieces)
        lines.append(line)
    return "\n".join(lines)


TITLE = re.compile(r"""title:\s*["']?(.*?)["']?\s*""")
"""The ``title:`` line of a front matter."""


def with_note(text: str, note: str) -> str:
    """Insert the title as a heading, and ``note`` as a paragraph, below the front matter.

    The body below the front matter is escaped with :func:`escape_tags`. A page without
    front matter gets the note only.
    """
    lines = text.split("\n")
    end = next(
        (i for i in range(1, len(lines)) if lines[i].rstrip() in ("---", "...")),
        None,
    )
    if not lines or lines[0].rstrip() != "---" or end is None:
        return f"{note}\n\n{text}"
    head, body = lines[: end + 1], escape_tags("\n".join(lines[end + 1 :]))
    titles = [match.group(1) for line in head if (match := TITLE.fullmatch(line))]
    heading = f"# {escape_tags(titles[0])}\n\n" if titles else ""
    return "\n".join(head) + f"\n\n{heading}{note}\n{body}"


def _stage_run(run_dir: Path, staged: Path, report_name: str, note: str) -> None:
    staged.mkdir(parents=True)
    files = [name for name in (SESSION_FILE, RUN_INFO_FILE) if (run_dir / name).is_file()]
    for name in files:
        shutil.copyfile(run_dir / name, staged / name)
    downloads = ", ".join(f"[{name}]({name})" for name in files) or "none"
    text = (run_dir / report_name).read_text(encoding="utf-8")
    _write(staged / report_name, with_note(text, f"Run files: {downloads}. {note}"))


def _write(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8")
