"""Stand-in for the claude and pi harnesses in the runner tests.

Called as ``python fake_harness.py <claude|pi> <harness arguments...>``. Like the real
harness, it writes a session file whose first user message is the prompt (the last argument),
and writes a report into the working directory: the file ``$FAKE_REPORT``, saved as
``$FAKE_REPORT_NAME``, with ``RUN_DIR`` and ``HOME_DIR`` replaced by the working and home
directories. It exits with ``$FAKE_EXIT``.
"""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path


def _session(harness: str, arguments: list[str], cwd: Path) -> tuple[Path, list[dict[str, object]]]:
    prompt = arguments[-1]
    if harness == "claude":
        project = re.sub(r"[^A-Za-z0-9]", "-", str(cwd))
        folder = Path(os.environ["HOME"]) / ".claude" / "projects" / project
        records: list[dict[str, object]] = [
            {"type": "user", "cwd": str(cwd), "message": {"role": "user", "content": prompt}},
            {"type": "assistant", "message": {"role": "assistant", "content": "Done."}},
        ]
        return folder, records
    folder = Path(arguments[arguments.index("--session-dir") + 1])
    records = [
        {"type": "session", "version": 3, "id": "fake", "cwd": str(cwd)},
        {
            "type": "message",
            "message": {"role": "user", "content": [{"type": "text", "text": prompt}]},
        },
    ]
    return folder, records


def main(argv: list[str]) -> int:
    """Act as the harness named by ``argv[0]``."""
    harness, arguments = argv[0], argv[1:]
    cwd = Path.cwd()
    folder, records = _session(harness, arguments, cwd)
    folder.mkdir(parents=True, exist_ok=True)
    lines = "".join(json.dumps(record) + "\n" for record in records)
    (folder / "fake-session.jsonl").write_text(lines, encoding="utf-8")
    report = Path(os.environ["FAKE_REPORT"]).read_text(encoding="utf-8")
    report = report.replace("RUN_DIR", str(cwd)).replace("HOME_DIR", os.environ["HOME"])
    (cwd / os.environ.get("FAKE_REPORT_NAME", "report.qmd")).write_text(report, encoding="utf-8")
    print(json.dumps({"type": "result", "harness": harness}))
    return int(os.environ.get("FAKE_EXIT", "0"))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
