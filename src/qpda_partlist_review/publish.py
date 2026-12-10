"""The published site: the viewer at the root, the export in ``data/``, the guides in ``docs/``.

The folder holds only files, so any plain file server serves it; ``qpda view`` serves it
locally and ``qpda deploy`` copies it to the web host.
"""

from __future__ import annotations

import shutil
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.export import write_export

WEB_ROOT = Path(__file__).parent / "viewer" / "web"
"""The built viewer, which ``make build-web`` copies here from ``viewer/``."""

GUIDES_SITE = Path("docs/site")
"""The Zensical build of the guides and report pages, relative to the repository root."""

PUBLISHED_SITE = Path("build/site")
"""Default folder of the published site, relative to the repository root."""

DATA_DIR = "data"
"""Folder of the export in the published site."""

DOCS_DIR = "docs"
"""Folder of the guides and report pages in the published site."""

VIEW_PORT = 8102
"""Port of ``qpda view``."""


def publish_site(root: Path, site: Path) -> Path:
    """Write the viewer into ``site``, the export into ``site/data`` and the guides into
    ``site/docs``.

    Args:
        root: Repository root.
        site: Folder to write; it must be empty or not exist.

    Returns:
        The site folder.

    Raises:
        QpdaError: If ``site`` is not empty, the viewer is not built, or the guides are not
            built.
    """
    if site.exists() and any(site.iterdir()):
        raise QpdaError(f"publish into an empty folder: {site}")
    if not (WEB_ROOT / "index.html").is_file():
        raise QpdaError(f"no viewer in {WEB_ROOT}: run make build-web")
    guides = root / GUIDES_SITE
    if not (guides / "index.html").is_file():
        raise QpdaError(f"no guides in {guides}: run qpda site, then the Zensical build")
    shutil.copytree(WEB_ROOT, site, dirs_exist_ok=True)
    write_export(root, site / DATA_DIR)
    shutil.copytree(guides, site / DOCS_DIR)
    return site


def serve(site: Path, host: str = "127.0.0.1", port: int = VIEW_PORT) -> None:
    """Serve ``site`` as files until interrupted.

    Raises:
        QpdaError: If ``site`` holds no published site.
    """
    if not (site / "index.html").is_file():
        raise QpdaError(f"no published site in {site}: run make docs")
    handler = partial(SimpleHTTPRequestHandler, directory=str(site))
    with ThreadingHTTPServer((host, port), handler) as server:
        print(f"Serving {site} at http://{host}:{port}/", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            return
