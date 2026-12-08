"""The error raised for missing or invalid repository content."""

from __future__ import annotations


class QpdaError(Exception):
    """Missing or invalid repository content, with a message meant for the user."""
