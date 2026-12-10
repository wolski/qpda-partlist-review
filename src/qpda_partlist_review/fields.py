"""Typed access to parsed YAML and JSON documents, and to tab-separated tables.

Every accessor takes a ``where`` label (file and position) so that errors name the place
to fix.
"""

from __future__ import annotations

from pathlib import Path
from typing import cast

import yaml

from qpda_partlist_review.errors import QpdaError


def read_yaml(path: Path) -> object:
    """Parse a YAML file.

    Args:
        path: File to read.

    Returns:
        The parsed document.

    Raises:
        QpdaError: If the file is missing or is not valid YAML.
    """
    if not path.is_file():
        raise QpdaError(f"{path}: file not found")
    return parse_yaml(path.read_text(encoding="utf-8"), str(path))


def parse_yaml(text: str, where: str) -> object:
    """Parse YAML text.

    Args:
        text: YAML source.
        where: Label used in error messages.

    Returns:
        The parsed document.

    Raises:
        QpdaError: If the text is not valid YAML.
    """
    try:
        return yaml.safe_load(text)
    except yaml.YAMLError as error:
        raise QpdaError(f"{where}: invalid YAML: {error}") from error


def mapping(value: object, where: str) -> dict[str, object]:
    """Return ``value`` as a mapping with string keys.

    Raises:
        QpdaError: If ``value`` is not a mapping.
    """
    if not isinstance(value, dict):
        raise QpdaError(f"{where}: expected a mapping, got {value!r}")
    return cast("dict[str, object]", value)


def as_mapping(value: object) -> dict[str, object] | None:
    """Return ``value`` as a mapping with string keys, or None if it is not a mapping."""
    if isinstance(value, dict):
        return cast("dict[str, object]", value)
    return None


def field(data: dict[str, object], key: str, where: str) -> object:
    """Return a required entry of ``data``.

    Raises:
        QpdaError: If the key is missing.
    """
    if key not in data:
        raise QpdaError(f"{where}: missing key {key!r}")
    return data[key]


def text(data: dict[str, object], key: str, where: str) -> str:
    """Return a required string entry.

    Raises:
        QpdaError: If the key is missing or its value is not a string.
    """
    value = field(data, key, where)
    if not isinstance(value, str):
        raise QpdaError(f"{where}.{key}: expected a string, got {value!r}; quote it in YAML")
    return value


def optional_text(data: dict[str, object], key: str, where: str) -> str | None:
    """Return an optional string entry, or None when the key is absent or null.

    Raises:
        QpdaError: If the value is present but not a string.
    """
    if data.get(key) is None:
        return None
    return text(data, key, where)


def integer(data: dict[str, object], key: str, where: str) -> int:
    """Return a required integer entry.

    Raises:
        QpdaError: If the key is missing or its value is not an integer.
    """
    value = field(data, key, where)
    if isinstance(value, bool) or not isinstance(value, int):
        raise QpdaError(f"{where}.{key}: expected an integer, got {value!r}")
    return value


def flag(data: dict[str, object], key: str, where: str) -> bool:
    """Return a required boolean entry.

    Raises:
        QpdaError: If the key is missing or its value is not true or false.
    """
    value = field(data, key, where)
    if not isinstance(value, bool):
        raise QpdaError(f"{where}.{key}: expected true or false, got {value!r}")
    return value


def items(data: dict[str, object], key: str, where: str, optional: bool = False) -> list[object]:
    """Return a list entry; a null value is an empty list.

    Args:
        data: Mapping to read from.
        key: Entry name.
        where: Label used in error messages.
        optional: Whether a missing key means an empty list.

    Raises:
        QpdaError: If the key is required and missing, or the value is not a list.
    """
    if optional and key not in data:
        return []
    value = field(data, key, where)
    if value is None:
        return []
    if not isinstance(value, list):
        raise QpdaError(f"{where}.{key}: expected a list, got {value!r}")
    return cast("list[object]", value)


def mappings(
    data: dict[str, object], key: str, where: str, optional: bool = False
) -> list[tuple[dict[str, object], str]]:
    """Return a list of mappings, each with its own ``where`` label.

    Raises:
        QpdaError: If the entry is not a list of mappings.
    """
    labelled: list[tuple[dict[str, object], str]] = []
    for index, value in enumerate(items(data, key, where, optional)):
        label = f"{where}.{key}[{index}]"
        labelled.append((mapping(value, label), label))
    return labelled


def texts(data: dict[str, object], key: str, where: str, optional: bool = False) -> tuple[str, ...]:
    """Return a list of strings.

    Raises:
        QpdaError: If the entry is not a list of strings.
    """
    values = items(data, key, where, optional)
    for index, value in enumerate(values):
        if not isinstance(value, str):
            raise QpdaError(f"{where}.{key}[{index}]: expected a string, got {value!r}")
    return tuple(cast("list[str]", values))


def read_tsv(path: Path, columns: tuple[str, ...]) -> list[tuple[dict[str, str], str]]:
    """Read a tab-separated table whose header is exactly ``columns``.

    Args:
        path: File to read.
        columns: Expected column names, in order.

    Returns:
        Each row as a mapping from column to cell, with its ``path:line`` label.

    Raises:
        QpdaError: If the file is missing, the header differs, or a row has another cell count.
    """
    if not path.is_file():
        raise QpdaError(f"{path}: file not found")
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or tuple(lines[0].split("\t")) != columns:
        raise QpdaError(f"{path}: expected the tab-separated columns {', '.join(columns)}")
    rows: list[tuple[dict[str, str], str]] = []
    for number, line in enumerate(lines[1:], start=2):
        cells = line.split("\t")
        if len(cells) != len(columns):
            raise QpdaError(f"{path}:{number}: expected {len(columns)} cells, found {len(cells)}")
        rows.append((dict(zip(columns, cells, strict=True)), f"{path}:{number}"))
    return rows


def one_of(value: str, allowed: tuple[str, ...], where: str) -> str:
    """Return ``value`` if it is one of ``allowed``.

    Raises:
        QpdaError: Otherwise.
    """
    if value not in allowed:
        choices = ", ".join(f'"{choice}"' for choice in allowed)
        raise QpdaError(f'{where}: "{value}" is not one of {choices}')
    return value


def unique(values: list[str], what: str, where: str) -> None:
    """Check that ``values`` has no duplicates.

    Raises:
        QpdaError: Naming the first duplicate.
    """
    seen: set[str] = set()
    for value in values:
        if value in seen:
            raise QpdaError(f"{where}: duplicate {what} {value!r}")
        seen.add(value)
