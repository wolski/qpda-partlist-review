"""Generate the tool schema, offline preview inventory and chapter attributions."""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path
from typing import Any

from qpda_partlist_review.partlist import Partlist, load_partlist

ROOT = Path(__file__).resolve().parents[1]
type Json = dict[str, Any]


def record(properties: Json, *required: str) -> Json:
    return {
        "type": "object",
        "additionalProperties": False,
        "properties": properties,
        "required": list(required),
    }


def sections(choices: list[Json]) -> Json:
    return {"type": "array", "uniqueItems": True, "minItems": 1, "items": {"oneOf": choices}}


def generate(book: Partlist) -> tuple[Json, Json]:
    tables = {t.name: t.rows for t in book.tables}
    chapter_keys = {row[0]: row[-1] for row in tables["chapters"]}
    definitions: Json = {}
    all_sections: list[Json] = []
    chapters: Json = {}
    for c in book.chapters:
        choices = [{"const": s.id, "title": f"{s.id} {s.title}"} for s in c.sections]
        all_sections.extend(choices)
        key = chapter_keys[c.id]
        definitions[key] = {
            "title": key.replace("_", " ").capitalize(),
            "description": c.title,
            **record(
                {
                    "excluded_sections": {
                        "description": "Review these sections but omit their scores.",
                        **sections(choices),
                    }
                }
            ),
        }
        chapters[key] = {
            "id": c.id,
            "sections": [
                {"id": s.id, "title": s.title, "standards": len(s.standards)} for s in c.sections
            ],
        }
    sets: Json = {}
    set_ids: Json = {}
    general: list[Json] = []
    for sid, title, _, _, key in tables["sets"]:
        set_ids[key] = sid
        allowed = {
            chapter_keys[c]: {"$ref": f"#/$defs/{chapter_keys[c]}"}
            for group, c in tables["set_chapters"]
            if group == sid
        }
        sets[key] = {
            "title": key.replace("_", " ").capitalize() if sid == "qpda" else title,
            "description": f"Review this tool in {title}.",
            **record(
                {
                    "role": {
                        "enum": ["member", "reference"],
                        "default": "member",
                        "description": "Use reference for a comparison baseline.",
                    },
                    "review_url": {
                        "type": "string",
                        "pattern": r"^https://[^/\s]+(?:/\S*)?$",
                        "description": "Public HTTPS link to the peer review.",
                    },
                    "chapters": {"minProperties": 1, **record(allowed)},
                },
                "chapters",
            ),
        }
        if "general" in allowed:
            general.append(
                {
                    "type": "object",
                    "required": [key],
                    "properties": {
                        key: {
                            "type": "object",
                            "properties": {"chapters": {"type": "object", "required": ["general"]}},
                        }
                    },
                }
            )
    text = {"type": "string", "pattern": r"\S"}
    fields = {
        "name": "Unique component name.",
        "repository": "Repository URL.",
        "version": "Pinned tag or full commit. Quote numeric versions.",
        "licence": "Software licence.",
        "language": "Main programming language.",
    }
    component = record({k: {**text, "description": v} for k, v in fields.items()}, *fields)
    component["properties"]["sections"] = {
        "description": "Only read this repository for runs covering one of these sections.",
        **sections(all_sections),
    }
    schema = {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "title": "MethodMark tool entry",
        "$defs": definitions,
        **record(
            {
                "schema": {"const": 3},
                "tool": {
                    "type": "string",
                    "pattern": "^[a-z0-9_]+$",
                    "description": "File name under tools/ without the .yaml suffix.",
                },
                "title": {**text, "description": "Tool name shown in MethodMark."},
                "sets": {
                    "description": "Select General in at least one set.",
                    "minProperties": 1,
                    "anyOf": general,
                    **record(sets),
                },
                "components": {
                    "type": "array",
                    "minItems": 1,
                    "uniqueItems": True,
                    "items": component,
                },
                "papers": {
                    "type": "array",
                    "uniqueItems": True,
                    "items": record({"doi": {**text, "description": "Paper DOI."}}, "doi"),
                },
            },
            "schema",
            "tool",
            "title",
            "sets",
            "components",
        ),
    }
    preview = {
        "sets": set_ids,
        "chapters": chapters,
        "runs": [
            {
                "id": r.id,
                "title": r.title,
                "chapter": chapter_keys[r.chapter.id],
                "sections": list(r.section_ids()),
            }
            for r in book.runs
        ],
    }
    revision = hashlib.sha256(json.dumps([schema, preview]).encode()).hexdigest()[:12]
    return schema, {"revision": revision, **preview}


def book_catalogue(partlist: Partlist) -> Json:
    """Bundle the same book tables as the export, with exact chapter hashes for older ZIPs."""
    return {
        "tables": [
            {"id": t.name, "path": t.path, "columns": t.columns, "rows": t.rows}
            for t in partlist.tables
            if t.name in {"books", "chapter_books"}
        ],
        "digests": {
            chapter.id: hashlib.sha256(
                (ROOT / chapter.path()).read_text(encoding="utf-8").encode()
            ).hexdigest()
            for chapter in partlist.chapters
        },
    }


if __name__ == "__main__":
    partlist = load_partlist(ROOT)
    schema, inventory = generate(partlist)
    for name, value in [
        ("schema/tool.schema.json", schema),
        ("viewer/src/qpdac/editor/registry.json", inventory),
        ("viewer/src/qpdac/books.json", book_catalogue(partlist)),
    ]:
        path = ROOT / name
        content = json.dumps(value, ensure_ascii=False, indent=2) + "\n"
        if "--check" in sys.argv:
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                sys.exit(f"Stale {name}. Run uv run --frozen python scripts/tool_schema.py")
        else:
            path.parent.mkdir(exist_ok=True, parents=True)
            path.write_text(content, encoding="utf-8")
