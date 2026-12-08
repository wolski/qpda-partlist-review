"""The mechanical prompt check: did the run start from the rendered prompt template?"""

from __future__ import annotations

import difflib
from dataclasses import dataclass
from pathlib import Path

from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.fields import text
from qpda_partlist_review.prompts import PROMPT_FILES, PromptKind, render_prompt
from qpda_partlist_review.reports import ADVERSARY_FILE, REPORT_FILE, qpda_header
from qpda_partlist_review.sessions import first_user_message

SESSION_FILE = "session.jsonl"
"""File name of the session copied next to a report."""


@dataclass(frozen=True)
class CheckResult:
    """Outcome of a prompt check.

    Attributes:
        passed: Whether the session's first user message equals the rendered prompt.
        expected: The rendered prompt, stripped of leading and trailing whitespace.
        found: The session's first user message, stripped the same way.
        diff: Unified diff from ``expected`` to ``found``; empty when they are equal.
    """

    passed: bool
    expected: str
    found: str
    diff: str

    def summary(self) -> str:
        """Return the text written to ``prompt_check.txt``: the outcome, then any diff."""
        if self.passed:
            return "passed: the session's first user message equals the rendered prompt\n"
        return (
            "failed: the session's first user message differs from the rendered prompt\n\n"
            f"{self.diff}\n"
        )


def run_report(run_dir: Path) -> tuple[Path, PromptKind]:
    """Return the report file of a run directory and the kind of run it records.

    Raises:
        QpdaError: If the directory has neither or both of ``report.qmd`` and
            ``adversary.qmd``.
    """
    review = (run_dir / REPORT_FILE).is_file()
    adversary = (run_dir / ADVERSARY_FILE).is_file()
    if review == adversary:
        raise QpdaError(f"{run_dir}: expected exactly one of {REPORT_FILE} and {ADVERSARY_FILE}")
    if review:
        return run_dir / REPORT_FILE, "review"
    return run_dir / ADVERSARY_FILE, "adversary"


def check_prompt(root: Path, run_dir: Path) -> CheckResult:
    """Compare a run's first user message with the prompt rendered from the template.

    The tool and part come from the report's ``qpda:`` front matter; the kind of run from the
    report's file name. Only leading and trailing whitespace is ignored.

    Args:
        root: Repository root, for the templates and the tool entry.
        run_dir: Directory with ``report.qmd`` or ``adversary.qmd`` and ``session.jsonl``.

    Returns:
        The check result.

    Raises:
        QpdaError: If the report, its front matter, the session or the tool entry is missing
            or invalid.
    """
    report, kind = run_report(run_dir)
    header = qpda_header(report, kind)
    where = f"{report}: qpda"
    expected = render_prompt(root, kind, text(header, "tool", where), text(header, "part", where))
    expected = expected.strip()
    found = first_user_message(run_dir / SESSION_FILE).strip()
    diff = "\n".join(
        difflib.unified_diff(
            expected.splitlines(),
            found.splitlines(),
            fromfile=f"expected ({PROMPT_FILES[kind]})",
            tofile=f"found ({SESSION_FILE})",
            lineterm="",
        )
    )
    return CheckResult(passed=expected == found, expected=expected, found=found, diff=diff)
