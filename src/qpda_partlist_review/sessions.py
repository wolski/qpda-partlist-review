"""Reading harness session files (Claude Code and pi JSONL)."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Literal, cast

from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.fields import as_mapping, mapping

type SessionFormat = Literal["claude-code", "pi"]
"""Session file formats: Claude Code project JSONL, or pi session JSONL (version 3)."""


def claude_project_name(cwd: Path) -> str:
    """Return the folder name Claude Code uses under ``~/.claude/projects`` for ``cwd``.

    Claude Code replaces every character that is not an ASCII letter or digit by "-"; for
    example ``/Users/me/my_project`` becomes ``-Users-me-my-project``.
    """
    return re.sub(r"[^A-Za-z0-9]", "-", str(cwd))


def session_format(path: Path) -> SessionFormat:
    """Detect the format of a session file.

    Args:
        path: JSONL session file.

    Returns:
        "pi" if the first record is a pi session header, "claude-code" if the file has Claude
        Code user or assistant records.

    Raises:
        QpdaError: If the file is missing, not JSONL, or in neither format.
    """
    return _detect(_records(path), path)


def first_user_message(path: Path) -> str:
    """Return the text of the first user message in a session file.

    Claude Code records skipped: meta records (``isMeta: true``) and user records without text
    blocks, such as tool results. pi records skipped: every message whose role is not "user".
    The text blocks of a message are joined with newlines.

    Args:
        path: JSONL session file in Claude Code or pi format.

    Returns:
        The message text, as recorded.

    Raises:
        QpdaError: If the file is unreadable or has no user message.
    """
    records = _records(path)
    if _detect(records, path) == "pi":
        messages = (_pi_user_text(record) for record in records)
    else:
        messages = (_claude_user_text(record) for record in records)
    for message in messages:
        if message is not None:
            return message
    raise QpdaError(f"{path}: no user message found")


def _records(path: Path) -> list[dict[str, object]]:
    if not path.is_file():
        raise QpdaError(f"{path}: file not found")
    records: list[dict[str, object]] = []
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if not line.strip():
            continue
        try:
            value: object = json.loads(line)
        except json.JSONDecodeError as error:
            raise QpdaError(f"{path}:{number}: invalid JSON: {error}") from error
        records.append(mapping(value, f"{path}:{number}"))
    return records


def _detect(records: list[dict[str, object]], path: Path) -> SessionFormat:
    if records and records[0].get("type") == "session":
        return "pi"
    if any(record.get("type") in ("user", "assistant") for record in records):
        return "claude-code"
    raise QpdaError(f"{path}: neither a Claude Code nor a pi session file")


def _claude_user_text(record: dict[str, object]) -> str | None:
    if record.get("type") != "user" or record.get("isMeta") is True:
        return None
    message = as_mapping(record.get("message"))
    if message is None:
        return None
    return _content_text(message.get("content"))


def _pi_user_text(record: dict[str, object]) -> str | None:
    if record.get("type") != "message":
        return None
    message = as_mapping(record.get("message"))
    if message is None or message.get("role") != "user":
        return None
    return _content_text(message.get("content"))


def _content_text(content: object) -> str | None:
    """Return the text of a message content: a string, or the joined text blocks of a list."""
    if isinstance(content, str):
        return content
    if not isinstance(content, list):
        return None
    texts: list[str] = []
    for item in cast("list[object]", content):
        block = as_mapping(item) or {}
        value = block.get("text")
        if block.get("type") == "text" and isinstance(value, str):
            texts.append(value)
    return "\n".join(texts) if texts else None
