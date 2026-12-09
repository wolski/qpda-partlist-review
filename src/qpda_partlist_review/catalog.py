"""Render the parts catalog's data from the validated part list."""

from __future__ import annotations

import json
from dataclasses import asdict
from urllib.parse import quote

from qpda_partlist_review.partlist import Partlist

CATALOG_PAGE = "docs/parts-catalog.md"


def catalog_page(partlist: Partlist) -> str:
    """Return a static view of feature rows and vocabulary terms."""
    parts = [
        {
            "id": part.id,
            "title": part.title,
            "covers": part.covers,
            "features": [
                {
                    "id": feature.id,
                    "label": feature.label,
                    "description": feature.description,
                    "prepaired_row": feature.prepaired_row,
                    "terms": [
                        {"snapshot": ref.snapshot, "id": ref.term.id, "relation": ref.relation}
                        for ref in feature.psi_terms
                    ],
                }
                for feature in part.features
            ],
        }
        for part in partlist.parts
    ]
    vocabularies = [
        {
            "id": vocabulary.id,
            "title": vocabulary.title,
            "source_url": vocabulary.source_url,
            "download": f"../../config/{quote(vocabulary.path.as_posix())}",
            "terms": [asdict(term) for term in vocabulary.terms.values()],
        }
        for vocabulary in partlist.vocabularies
    ]
    data = json.dumps({"parts": parts, "vocabularies": vocabularies}, ensure_ascii=False)
    safe_data = data.replace("<", "\\u003c")
    return (
        "---\nhide:\n  - toc\n  - navigation\n---\n\n"
        "# Parts catalog\n\n"
        '<div id="parts-catalog-app"></div>\n'
        f'<script type="application/json" id="parts-catalog-data">{safe_data}</script>\n'
        "<noscript>Enable JavaScript to filter the catalog.</noscript>\n"
    )
