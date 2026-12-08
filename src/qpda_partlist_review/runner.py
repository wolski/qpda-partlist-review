"""Running a review or adversary review in a fresh directory through a harness.

The command builders are pure functions; :func:`run` creates the run directory, optionally
executes the harness there, and copies the redacted report and session into ``reviews/``.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import tempfile
import uuid
from dataclasses import dataclass
from pathlib import Path
from typing import Literal

from qpda_partlist_review.check import SESSION_FILE, check_prompt
from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.partlist import load_partlist
from qpda_partlist_review.prompts import PromptKind, render_prompt
from qpda_partlist_review.redact import default_replacements, redact_file
from qpda_partlist_review.reports import ADVERSARY_FILE, REPORT_FILE, load_adversary, load_review
from qpda_partlist_review.sessions import claude_project_name
from qpda_partlist_review.tools import tool_path

type Harness = Literal["claude-code", "pi"]
"""Supported harnesses."""

HARNESSES: tuple[Harness, ...] = ("claude-code", "pi")
"""Supported harnesses, for command-line choices."""

SKILL_NAMES: dict[PromptKind, str] = {"review": "qpda-review", "adversary": "qpda-adversary-review"}
"""Skill folder under ``skills/`` per kind of run."""

REPORT_NAMES: dict[PromptKind, str] = {"review": REPORT_FILE, "adversary": ADVERSARY_FILE}
"""File the harness writes per kind of run."""

REVIEWS_DIR = "reviews"
"""Folder of committed runs, relative to the repository root."""

INPUT_DIR = "input"
"""Folder of an adversary run's inputs, relative to the run directory."""

HARNESS_LOG = "harness.log"

#: Folder in a Claude Code run directory holding a copy of the plugin (``.claude-plugin`` and
#: ``skills``), so the skill's references lie inside the working directory and are readable.
PLUGIN_COPY_DIR = ".qpda-plugin"

#: Tools a Claude Code run may use without asking: reading, writing inside the run directory,
#: cloning, inspecting and testing the tool, and fetching from GitHub. Everything else is denied.
CLAUDE_ALLOWED_TOOLS = (
    "Read",
    "Glob",
    "Grep",
    "Write",
    "Edit",
    "Bash(git *)",
    "Bash(mkdir *)",
    "Bash(ls *)",
    "Bash(cat *)",
    "Bash(head *)",
    "Bash(tail *)",
    "Bash(sed *)",
    "Bash(grep *)",
    "Bash(rg *)",
    "Bash(find *)",
    "Bash(wc *)",
    "Bash(Rscript *)",
    "Bash(R *)",
    "Bash(python3 *)",
    "Bash(pytest *)",
    "Bash(uv *)",
    "WebFetch(domain:github.com)",
    "WebFetch(domain:raw.githubusercontent.com)",
)
"""File receiving the harness's standard output, in the run directory."""

PI_SESSION_DIR = "session"
"""Folder of pi's session file, relative to the run directory."""


@dataclass(frozen=True)
class RunResult:
    """What :func:`run` did.

    Attributes:
        run_dir: The fresh run directory.
        command: The harness command, run with the run directory as working directory.
        destination: Folder under ``reviews/`` holding the redacted report and session; None
            when the command was not executed.
    """

    run_dir: Path
    command: tuple[str, ...]
    destination: Path | None


def parse_harness(value: str) -> Harness:
    """Return ``value`` as a harness name.

    Raises:
        QpdaError: If the harness is not supported.
    """
    for harness in HARNESSES:
        if value == harness:
            return harness
    raise QpdaError(f"unknown harness {value!r}; expected one of {', '.join(HARNESSES)}")


def model_slug(model: str) -> str:
    """Return the model id as used in folder names: lowercase, "/" and ":" replaced by "-"."""
    return model.lower().replace("/", "-").replace(":", "-")


def run_label(harness: Harness, model: str) -> str:
    """Return the folder name of a run: ``<harness>-<model slug>``."""
    return f"{harness}-{model_slug(model)}"


def claude_command(plugin_dir: Path, model: str, prompt: str) -> list[str]:
    """Return the Claude Code command for one run.

    Args:
        plugin_dir: The run directory's copy of the plugin, loaded so that only its skills
            are available.
        model: Claude model id or alias.
        prompt: The rendered prompt.

    ``--setting-sources project,local`` leaves out the user's settings, CLAUDE.md, skills,
    hooks and plugins while keeping the subscription login; the run directory is fresh, so
    there are no project files either. ``--strict-mcp-config`` without a config loads no MCP
    server, and the system-prompt snapshot records the full context in the session.
    ``--permission-mode acceptEdits`` with ``CLAUDE_ALLOWED_TOOLS`` lets the unattended run
    clone, read, test and write its report; any other tool call is denied.
    """
    return [
        "claude",
        "-p",
        "--setting-sources",
        "project,local",
        "--permission-mode",
        "acceptEdits",
        "--allowedTools",
        ",".join(CLAUDE_ALLOWED_TOOLS),
        "--strict-mcp-config",
        "--plugin-dir",
        str(plugin_dir),
        "--system-prompt-snapshot",
        "on",
        "--model",
        model,
        "--output-format",
        "stream-json",
        "--verbose",
        prompt,
    ]


def pi_command(
    root: Path, skill: str, agent_dir: Path, run_dir: Path, model: str, prompt: str
) -> list[str]:
    """Return the pi command for one run.

    Args:
        root: Repository root.
        skill: Skill folder name under ``skills/``, the only skill loaded.
        agent_dir: pi's agent directory (settings and credentials).
        run_dir: The run directory; the session is written to its ``session/`` folder.
        model: Model as ``<provider>/<model id>``.
        prompt: The rendered prompt.

    Raises:
        QpdaError: If ``model`` has no provider part.
    """
    if "/" not in model:
        raise QpdaError(f"pi model {model!r} must be given as <provider>/<model id>")
    return [
        "pi",
        "-p",
        "--no-context-files",
        "--no-skills",
        "--skill",
        str(root / "skills" / skill),
        "--no-extensions",
        "--no-mcp",
        "--no-prompt-templates",
        "--agent-dir",
        str(agent_dir),
        "--session-dir",
        str(run_dir / PI_SESSION_DIR),
        "--model",
        model,
        prompt,
    ]


def claude_config_dir() -> Path:
    """Return Claude Code's configuration folder: ``$CLAUDE_CONFIG_DIR`` or ``~/.claude``."""
    configured = os.environ.get("CLAUDE_CONFIG_DIR")
    return Path(configured) if configured else Path.home() / ".claude"


def pi_agent_dir_default() -> Path:
    """Return pi's agent folder: ``$PI_CODING_AGENT_DIR`` or ``~/.pi/agent``."""
    configured = os.environ.get("PI_CODING_AGENT_DIR")
    return Path(configured) if configured else Path.home() / ".pi" / "agent"


def find_claude_session(run_dir: Path, claude_dir: Path) -> Path:
    """Return the newest Claude Code session file of a run.

    Claude Code stores sessions in ``<claude_dir>/projects/<escaped cwd>/``. The working
    directory may be recorded as given or resolved (on macOS ``/var`` is ``/private/var``),
    so both folders are searched.

    Raises:
        QpdaError: If no session file exists.
    """
    projects = claude_dir / "projects"
    candidates = [
        session
        for cwd in dict.fromkeys((run_dir, run_dir.resolve()))
        for session in (projects / claude_project_name(cwd)).glob("*.jsonl")
    ]
    if not candidates:
        raise QpdaError(f"no Claude Code session for {run_dir} in {projects}")
    return max(candidates, key=lambda path: path.stat().st_mtime)


def find_pi_session(run_dir: Path) -> Path:
    """Return the newest pi session file under the run's ``session/`` folder.

    Raises:
        QpdaError: If no session file exists.
    """
    candidates = list((run_dir / PI_SESSION_DIR).rglob("*.jsonl"))
    if not candidates:
        raise QpdaError(f"no pi session in {run_dir / PI_SESSION_DIR}")
    return max(candidates, key=lambda path: path.stat().st_mtime)


def copy_plugin(root: Path, run_dir: Path) -> Path:
    """Copy the plugin manifest and the skills into the run directory.

    Claude Code reads files only inside its working directories, so the skills' references
    must lie inside the run directory.

    Args:
        root: Repository root.
        run_dir: The fresh run directory.

    Returns:
        The plugin copy, to pass as ``--plugin-dir``.
    """
    plugin_dir = run_dir / PLUGIN_COPY_DIR
    shutil.copytree(root / ".claude-plugin", plugin_dir / ".claude-plugin")
    shutil.copytree(root / "skills", plugin_dir / "skills")
    return plugin_dir


def run(
    root: Path,
    tool: str,
    part: str,
    harness: Harness,
    model: str,
    kind: PromptKind = "review",
    report: Path | None = None,
    workdir_base: Path | None = None,
    pi_agent_dir: Path | None = None,
    execute: bool = True,
) -> RunResult:
    """Run one review or adversary review in a fresh, empty directory.

    An adversary run gets the checked report, its session, the tool entry and the prompt check
    result in ``<run>/input/``. After the harness finishes, the report and the harness's
    session file are validated, redacted and copied to
    ``reviews/<tool>/<part>/<harness>-<model slug>/`` (adversary runs: below the checked run's
    folder, in ``adversary/<harness>-<model slug>/``).

    Args:
        root: Repository root.
        tool: Tool id.
        part: Part id.
        harness: "claude-code" or "pi".
        model: Model id; for pi ``<provider>/<model id>``.
        kind: "review" or "adversary".
        report: For adversary runs, the checked ``report.qmd``, with its ``session.jsonl``
            next to it.
        workdir_base: Folder for the run directory; defaults to the system temporary folder.
        pi_agent_dir: pi's agent folder; defaults to ``$PI_CODING_AGENT_DIR`` or
            ``~/.pi/agent``.
        execute: Whether to execute the harness; if false, only prepare the run directory.

    Returns:
        The run directory, the command, and the destination folder if executed.

    Raises:
        QpdaError: If inputs are missing or invalid, the harness fails, or it writes no valid
            report.
    """
    prompt = render_prompt(root, kind, tool, part)
    label = run_label(harness, model)
    part_dir = root / REVIEWS_DIR / tool / part
    if kind == "review":
        if report is not None:
            raise QpdaError("a review run takes no report; --report is for adversary runs")
        destination = part_dir / label
    else:
        if report is None:
            raise QpdaError("an adversary run needs the checked report (--report)")
        report = report.resolve()
        destination = part_dir / report.parent.name / "adversary" / label
    base = Path(tempfile.gettempdir()) if workdir_base is None else workdir_base
    run_dir = base / f"qpda-run-{uuid.uuid4().hex}"
    run_dir.mkdir(parents=True)
    if report is not None:
        _prepare_adversary_input(root, tool, part, report, run_dir)
    agent_dir = pi_agent_dir_default() if pi_agent_dir is None else pi_agent_dir
    if harness == "claude-code":
        command = claude_command(copy_plugin(root, run_dir), model, prompt)
    else:
        command = pi_command(root, SKILL_NAMES[kind], agent_dir, run_dir, model, prompt)
    if not execute:
        return RunResult(run_dir=run_dir, command=tuple(command), destination=None)
    _execute(command, run_dir)
    _collect(root, tool, part, harness, kind, run_dir, destination)
    return RunResult(run_dir=run_dir, command=tuple(command), destination=destination)


def _prepare_adversary_input(root: Path, tool: str, part: str, report: Path, run_dir: Path) -> None:
    review = load_review(report, load_partlist(root))
    if (review.tool, review.part) != (tool, part):
        raise QpdaError(f"{report}: reviews {review.tool}/{review.part}, not {tool}/{part}")
    session = report.parent / SESSION_FILE
    if not session.is_file():
        raise QpdaError(f"{session}: file not found; the checked report needs its session")
    input_dir = run_dir / INPUT_DIR
    input_dir.mkdir()
    shutil.copyfile(report, input_dir / REPORT_FILE)
    shutil.copyfile(session, input_dir / SESSION_FILE)
    shutil.copyfile(tool_path(root, tool), input_dir / "tool.yaml")
    summary = check_prompt(root, report.parent).summary()
    (input_dir / "prompt_check.txt").write_text(summary, encoding="utf-8")


def _execute(command: list[str], run_dir: Path) -> None:
    log = run_dir / HARNESS_LOG
    try:
        with log.open("wb") as stdout:
            completed = subprocess.run(
                command, cwd=run_dir, stdin=subprocess.DEVNULL, stdout=stdout, check=False
            )
    except FileNotFoundError as error:
        raise QpdaError(f"{command[0]}: not found on PATH") from error
    if completed.returncode != 0:
        raise QpdaError(f"{command[0]} exited with status {completed.returncode}; see {log}")


def _collect(
    root: Path,
    tool: str,
    part: str,
    harness: Harness,
    kind: PromptKind,
    run_dir: Path,
    destination: Path,
) -> None:
    name = REPORT_NAMES[kind]
    produced = run_dir / name
    if not produced.is_file():
        raise QpdaError(f"{run_dir}: the harness wrote no {name}; see {run_dir / HARNESS_LOG}")
    partlist = load_partlist(root)
    written = (
        load_review(produced, partlist) if kind == "review" else load_adversary(produced, partlist)
    )
    if (written.tool, written.part) != (tool, part):
        raise QpdaError(f"{produced}: reports on {written.tool}/{written.part}, not {tool}/{part}")
    if harness == "claude-code":
        session = find_claude_session(run_dir, claude_config_dir())
    else:
        session = find_pi_session(run_dir)
    destination.mkdir(parents=True, exist_ok=True)
    replacements = default_replacements(run_dir)
    for source, target in ((produced, destination / name), (session, destination / SESSION_FILE)):
        shutil.copyfile(source, target)
        redact_file(target, replacements)
