"""Redaction of local paths from reports and sessions before they are committed."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import cast
from urllib.parse import urlsplit

from qpda_partlist_review.fields import as_mapping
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

PI_API_KEY = re.compile(r'("apiKey"\s*:\s*)"(?:[^"\\]|\\.)*"')
"""An API key field inside a Pi tool result containing provider settings."""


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


def pi_endpoint_replacements(agent_dir: Path) -> dict[str, str]:
    """Return redactions for endpoints in the configured Pi provider settings."""
    settings = agent_dir / "models.json"
    if not settings.is_file():
        return {}
    parsed: object = json.loads(settings.read_text(encoding="utf-8"))
    config = as_mapping(parsed) or {}
    providers = as_mapping(config.get("providers")) or {}
    replacements: dict[str, str] = {}
    for provider in providers.values():
        endpoint = (as_mapping(provider) or {}).get("baseUrl")
        if isinstance(endpoint, str) and (host := urlsplit(endpoint).hostname):
            replacements[endpoint] = "<pi-provider-url>"
            replacements[host] = "<pi-provider-host>"
    return replacements


def _redact_pi_tool_result(line: str) -> str:
    record: object = json.loads(line)
    message = as_mapping((as_mapping(record) or {}).get("message")) or {}
    content = message.get("content")
    if message.get("role") != "toolResult" or not isinstance(content, list):
        return line
    for item in cast("list[object]", content):
        block = as_mapping(item)
        if block is not None and isinstance(value := block.get("text"), str):
            block["text"] = PI_API_KEY.sub(r'\1"<pi-provider-key>"', value)
    return json.dumps(record, ensure_ascii=False) + ("\n" if line.endswith("\n") else "")


def redact_pi_settings(session: Path, replacements: dict[str, str]) -> None:
    """Remove printed provider settings from a Pi session while preserving the prompt."""
    if not replacements:
        return
    raw = session.read_text(encoding="utf-8")
    if not any(endpoint in raw for endpoint in replacements):
        return
    cleaned = "".join(
        _redact_pi_tool_result(line)
        if '\\"apiKey\\"' in line and any(endpoint in line for endpoint in replacements)
        else line
        for line in raw.splitlines(keepends=True)
    )
    redacted, _ = redact_text(cleaned, replacements)
    session.write_text(redacted, encoding="utf-8")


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
