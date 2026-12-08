"""Redaction of local paths from reports and sessions before they are committed."""

from __future__ import annotations

from pathlib import Path

from qpda_partlist_review.sessions import claude_project_name, codex_session_meta

RUN_DIR_MARK = "<run-dir>"
"""Replacement for the run directory."""

REPOSITORY_MARK = "<repository>"
"""Replacement for the local folder of this repository."""

HOME_MARK = "<home>"
"""Replacement for the user's home directory."""

CODEX_HOME_MARK = "<codex-home>"
"""Replacement for the folder Codex runs with as its home directory."""

CODEX_ID_MARKS = {
    "creator_user_id": "<codex-user-id>",
    "creator_account_id": "<codex-account-id>",
}
"""Replacement per identifier in a Codex ``session_meta`` record."""


def default_replacements(
    run_dir: Path, home: Path | None = None, repository: Path | None = None
) -> dict[str, str]:
    """Return the default replacements for files produced in ``run_dir``.

    The run directory becomes ``<run-dir>`` and the home directory ``<home>``. Each path is
    included as given and resolved (on macOS ``/var`` is ``/private/var``); the run directory
    also in the escaped form Claude Code uses for its project folder.

    Args:
        run_dir: The run directory.
        home: Home directory; defaults to the current user's.
        repository: Local folder of this repository, which becomes ``<repository>``; left
            alone when None.

    Returns:
        Mapping from text to replace to its replacement.
    """
    home = Path.home() if home is None else home
    replacements: dict[str, str] = {}
    for path in (run_dir, run_dir.resolve()):
        replacements[str(path)] = RUN_DIR_MARK
        replacements[claude_project_name(path)] = RUN_DIR_MARK
    for path in (home, home.resolve()):
        replacements[str(path)] = HOME_MARK
    if repository is not None:
        for path in (repository, repository.resolve()):
            replacements[str(path)] = REPOSITORY_MARK
    return replacements


def codex_replacements(session: Path, codex_home: Path) -> dict[str, str]:
    """Return the replacements a Codex session needs besides the default ones.

    The user and account ids from the session's ``session_meta`` record become
    ``<codex-user-id>`` and ``<codex-account-id>``; the Codex home, as given and resolved,
    becomes ``<codex-home>``.

    Args:
        session: The Codex session file.
        codex_home: The folder Codex ran with as its home directory.

    Returns:
        Mapping from text to replace to its replacement.

    Raises:
        QpdaError: If the session is not a Codex session file.
    """
    meta = codex_session_meta(session)
    replacements = {str(path): CODEX_HOME_MARK for path in (codex_home, codex_home.resolve())}
    for key, mark in CODEX_ID_MARKS.items():
        value = meta.get(key)
        if isinstance(value, str) and value:
            replacements[value] = mark
    return replacements


def redact_text(text: str, replacements: dict[str, str]) -> tuple[str, list[str]]:
    """Replace every occurrence of each key of ``replacements`` by its value.

    Longer keys are replaced first, so a run directory inside the home directory becomes
    ``<run-dir>`` rather than ``<home>/...``.

    Args:
        text: Text to redact.
        replacements: Mapping from text to replace to its replacement; empty keys are ignored.

    Returns:
        The redacted text, and one entry ``"<original> -> <replacement>: <count>"`` per
        replacement that occurred.
    """
    applied: list[str] = []
    for original in sorted(replacements, key=len, reverse=True):
        count = text.count(original) if original else 0
        if count:
            text = text.replace(original, replacements[original])
            applied.append(f"{original} -> {replacements[original]}: {count}")
    return text, applied


def redact_file(path: Path, replacements: dict[str, str]) -> list[str]:
    """Redact a text file in place.

    Args:
        path: File to redact.
        replacements: As for :func:`redact_text`.

    Returns:
        The applied redactions, as returned by :func:`redact_text`.
    """
    redacted, applied = redact_text(path.read_text(encoding="utf-8"), replacements)
    if applied:
        path.write_text(redacted, encoding="utf-8")
    return applied
