"""Constants and helpers shared by the tests."""

from __future__ import annotations

from pathlib import Path

DATA = Path(__file__).parent / "data"
"""Static test data."""

REPO_ROOT = Path(__file__).resolve().parents[1]
"""Root of this repository, with the real review configuration."""

FAKE_HARNESS = Path(__file__).parent / "fake_harness.py"
"""Script standing in for the claude, pi and codex executables."""

FAKE_R_LIBS_USER = "/fake/R/library"
"""What the fake ``Rscript`` prints."""

ALPHA_RUN = Path("reviews/alpha/normalisation/claude-code-claude-opus-4-1")
"""Fixture review of alpha's normalisation, with one adversary review below it."""

ALPHA_ADVERSARY_RUN = ALPHA_RUN / "adversary" / "pi-anthropic-claude-sonnet-4-5"
"""Fixture adversary review of ``ALPHA_RUN``."""

BETA_RUN = Path("reviews/beta/normalisation/pi-anthropic-claude-sonnet-4-5")
"""Fixture review of beta's normalisation, from a pi session."""

CODEX_RUN = Path("reviews/alpha/normalisation/codex-gpt-6-2-sol")
"""Fixture review of alpha's normalisation from a Codex session, with ``run.json`` and defects."""

CODEX_USER_ID = "user-SYNTHETICUSER00000000001"
"""``creator_user_id`` in the session of ``CODEX_RUN``."""

CODEX_ACCOUNT_ID = "00000000-0000-4000-8000-0000000000aa"
"""``creator_account_id`` in the session of ``CODEX_RUN``."""


MEDIAN_ROW = "\tmedian centring\t\tstandard\t\t\t"
"""Label to the end of the fixture's ``median centring`` row in config/features.tsv."""


def median_row(feature_class: str, caution: str, references: str) -> str:
    """Return ``MEDIAN_ROW`` with another class, caution and references."""
    return f"\tmedian centring\t\t{feature_class}\t{caution}\t{references}\t"


def replace_in(path: Path, old: str, new: str) -> None:
    """Replace the first occurrence of ``old`` in a text file, which must contain it."""
    content = path.read_text(encoding="utf-8")
    assert old in content, f"{old!r} not in {path}"
    path.write_text(content.replace(old, new, 1), encoding="utf-8")


def make_executable(folder: Path, name: str, body: str) -> Path:
    """Write a shell script ``name`` into ``folder`` and make it executable."""
    folder.mkdir(parents=True, exist_ok=True)
    script = folder / name
    script.write_text(f"#!/bin/sh\n{body}\n", encoding="utf-8")
    script.chmod(0o755)
    return script
