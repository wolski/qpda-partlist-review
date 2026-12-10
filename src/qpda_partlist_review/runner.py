"""Running a review or adversary review in a fresh directory through a harness.

The command builders are pure functions; :func:`run` creates the run directory, optionally
executes the harness there, and copies the redacted report and session into ``reviews/``,
with the run's metadata in ``run.json``.
"""

from __future__ import annotations

import datetime as dt
import json
import math
import os
import re
import shutil
import subprocess
import tempfile
import time
import uuid
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import Literal

from qpda_partlist_review.check import SESSION_FILE, check_prompt
from qpda_partlist_review.errors import QpdaError
from qpda_partlist_review.fields import as_mapping
from qpda_partlist_review.partlist import load_partlist
from qpda_partlist_review.prompts import PromptKind, render_prompt
from qpda_partlist_review.redact import (
    codex_replacements,
    default_replacements,
    pi_endpoint_replacements,
    redact_file,
    redact_pi_settings,
)
from qpda_partlist_review.reports import (
    ADVERSARY_FILE,
    REPORT_FILE,
    SHA,
    Review,
    ReviewedComponent,
    check_adversary_complete,
    check_complete,
    load_adversary,
    load_review,
)
from qpda_partlist_review.runinfo import RUN_INFO_FILE, RunInfo, write_run_info
from qpda_partlist_review.sessions import claude_project_name, codex_session_cwd
from qpda_partlist_review.tools import Component, load_tool

type Harness = Literal["claude-code", "pi", "codex"]
"""Supported harnesses."""

HARNESSES: tuple[Harness, ...] = ("claude-code", "pi", "codex")
"""Supported harnesses, for command-line choices."""

SKILL_NAMES: dict[PromptKind, str] = {"review": "qpda-review", "adversary": "qpda-adversary-review"}
"""Skill folder under ``skills/`` per kind of run."""

REVIEWS_DIR = "reviews"
"""Folder of committed runs, relative to the repository root."""

INPUT_DIR = "input"
"""Folder of an adversary run's inputs, relative to the run directory."""

HARNESS_LOG = "harness.log"

#: Folder in a Claude Code run directory holding a copy of the plugin (``.claude-plugin`` and
#: ``skills``), so the skill's references lie inside the working directory and are readable.
PLUGIN_COPY_DIR = ".qpda-plugin"

#: Tools a Claude Code run may use without asking: reading, writing inside the run directory,
#: cloning and inspecting the tool, and fetching from GitHub. Everything else is denied, so the
#: reviewed tool's code is never installed or run.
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
    "Bash(nl *)",
    "Bash(head *)",
    "Bash(tail *)",
    "Bash(sed *)",
    "Bash(grep *)",
    "Bash(rg *)",
    "Bash(find *)",
    "Bash(wc *)",
    "WebFetch(domain:github.com)",
    "WebFetch(domain:raw.githubusercontent.com)",
)
"""File receiving the harness's standard output, in the run directory."""

PI_SESSION_DIR = "session"
"""Folder of pi's session file, relative to the run directory."""

CODEX_SKILLS_DIR = Path(".agents") / "skills"
"""Folder of the project-level skills Codex discovers, relative to the run directory."""

CODEX_SESSIONS_DIR = Path(".codex") / "sessions"
"""Folder of Codex's session files, relative to the Codex home."""

type RLibsUser = Callable[[], str | None]
"""Function returning the user's R library folder, or None if it is unknown."""

type ProgramVersion = Callable[[str], str | None]
"""Function returning the version of an installed program, or None if it is unknown."""

VERSION_PATTERN = re.compile(r"\d+(?:\.\d+)+(?:[-+][0-9A-Za-z.-]+)?")
"""A version-looking token, such as ``2.1.339`` or ``0.174.0``."""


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
    """Return the model id as used in folder names: lowercase, "/", ":" and "." replaced by "-".

    For example ``gpt-6.2-sol`` becomes ``gpt-6-2-sol``.
    """
    return re.sub(r"[/:.]", "-", model.lower())


def run_label(harness: Harness, model: str) -> str:
    """Return the folder name of a run: ``<harness>-<model slug>``."""
    return f"{harness}-{model_slug(model)}"


EFFORTS = ("low", "medium", "high", "xhigh", "max")
"""Effort levels Claude Code accepts."""


def claude_command(
    plugin_dir: Path, model: str, prompt: str, effort: str | None = None
) -> list[str]:
    """Return the Claude Code command for one run.

    Args:
        plugin_dir: The run directory's copy of the plugin, loaded so that only its skills
            are available.
        model: Claude model id or alias.
        prompt: The rendered prompt.
        effort: Effort level, one of ``EFFORTS``; None for the harness's default.

    ``--setting-sources project,local`` leaves out the user's settings, CLAUDE.md, skills,
    hooks and plugins while keeping the subscription login; the run directory is fresh, so
    there are no project files either. ``--strict-mcp-config`` without a config loads no MCP
    server, and the system-prompt snapshot records the full context in the session.
    ``--permission-mode acceptEdits`` with ``CLAUDE_ALLOWED_TOOLS`` lets the unattended run
    clone, read and write its report; any other tool call is denied.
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
        *(["--effort", effort] if effort else []),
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


def codex_command(model: str, prompt: str) -> list[str]:
    """Return the Codex command for one run.

    Args:
        model: OpenAI model id.
        prompt: The rendered prompt.

    ``--ignore-user-config`` leaves out the user's ``config.toml``; the user's ``AGENTS.md``
    and skills are kept out by running Codex with a separate home directory (see
    :func:`codex_environment`). The sandbox lets the run write inside the run directory and
    reach the network to clone; ``approval_policy="never"`` keeps the unattended run from
    stopping for approvals.
    """
    return [
        "codex",
        "exec",
        "--ignore-user-config",
        "--skip-git-repo-check",
        "-s",
        "workspace-write",
        "-c",
        "sandbox_workspace_write.network_access=true",
        "-c",
        'approval_policy="never"',
        "-m",
        model,
        "--json",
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


def codex_home_default() -> Path:
    """Return the Codex home: ``$QPDA_CODEX_HOME`` or ``~/.config/qpda/codex-home``.

    The folder holds only ``.codex/auth.json``, a link to the user's Codex login, so that a
    run sees none of the user's instructions, skills or configuration.
    """
    configured = os.environ.get("QPDA_CODEX_HOME")
    return Path(configured) if configured else Path.home() / ".config" / "qpda" / "codex-home"


def real_r_libs_user() -> str | None:
    """Return the user's R library folder, expanded with the real home directory.

    Asks ``Rscript --vanilla`` in the current environment.

    Returns:
        The folder, or None if Rscript is not on PATH, fails, or prints nothing.
    """
    command = ["Rscript", "--vanilla", "-e", 'cat(path.expand(Sys.getenv("R_LIBS_USER")))']
    try:
        completed = subprocess.run(
            command, stdin=subprocess.DEVNULL, capture_output=True, text=True, check=False
        )
    except FileNotFoundError:
        return None
    value = completed.stdout.strip()
    return value if completed.returncode == 0 and value else None


def version_token(output: str) -> str | None:
    """Return the first version-looking token of a ``--version`` output, or None."""
    match = VERSION_PATTERN.search(output)
    return match.group(0) if match else None


def program_version(program: str) -> str | None:
    """Return the version ``<program> --version`` prints, such as ``0.174.0``.

    Returns:
        The first version-looking token on standard output, else on standard error; None if
        the program is not on PATH or prints no version.
    """
    try:
        completed = subprocess.run(
            [program, "--version"],
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            check=False,
        )
    except FileNotFoundError:
        return None
    return version_token(completed.stdout) or version_token(completed.stderr)


def repository_state(root: Path) -> tuple[str | None, bool | None]:
    """Return the commit of the repository at ``root`` and whether it has uncommitted changes.

    Returns:
        ``(None, None)`` if ``root`` is not a git repository or git is not on PATH.
    """
    try:
        head = subprocess.run(
            ["git", "-C", str(root), "rev-parse", "HEAD"],
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            check=False,
        )
        status = subprocess.run(
            ["git", "-C", str(root), "status", "--porcelain", "--untracked-files=no"],
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            check=False,
        )
    except FileNotFoundError:
        return None, None
    if head.returncode != 0 or status.returncode != 0:
        return None, None
    return head.stdout.strip(), bool(status.stdout.strip())


def harness_usage(harness: Harness, log: Path) -> tuple[float | None, dict[str, object] | None]:
    """Return the cost in USD and the token usage a harness printed to its log.

    Claude Code: ``total_cost_usd`` and ``usage`` of the last stream-json ``result`` event.
    Codex: no cost; ``usage`` of the last ``turn.completed`` event. pi: neither. Lines that
    are not JSON objects are skipped.

    Args:
        harness: The harness that wrote the log.
        log: The harness's standard output, ``harness.log``.

    Returns:
        The cost and the usage; each None when not reported.
    """
    if harness == "pi":
        return None, None
    wanted = "result" if harness == "claude-code" else "turn.completed"
    event: dict[str, object] = {}
    for line in log.read_text(encoding="utf-8", errors="replace").splitlines():
        record = _json_object(line)
        if record is not None and record.get("type") == wanted:
            event = record
    cost = event.get("total_cost_usd")
    if isinstance(cost, bool) or not isinstance(cost, int | float):
        cost = None
    return (None if cost is None else float(cost)), as_mapping(event.get("usage"))


def _json_object(line: str) -> dict[str, object] | None:
    try:
        value: object = json.loads(line)
    except ValueError:
        return None
    return as_mapping(value)


def codex_environment(codex_home: Path, r_libs_user: str | None) -> dict[str, str]:
    """Return the environment of a Codex run: the current one, with Codex's home replaced.

    ``HOME`` becomes ``codex_home`` and ``CODEX_HOME`` is removed, so Codex reads only
    ``<codex_home>/.codex``. So that the reviewed tool's tests still find the user's R
    packages and uv cache, ``R_LIBS_USER`` is set to ``r_libs_user`` (unless None) and
    ``UV_CACHE_DIR`` to ``~/.cache/uv`` of the real home unless already set. ``PATH`` is kept.

    Args:
        codex_home: The Codex home.
        r_libs_user: The user's R library folder, from :func:`real_r_libs_user`.
    """
    environment = dict(os.environ)
    environment.pop("CODEX_HOME", None)
    environment.setdefault("UV_CACHE_DIR", str(Path.home() / ".cache" / "uv"))
    environment["HOME"] = str(codex_home)
    if r_libs_user is not None:
        environment["R_LIBS_USER"] = r_libs_user
    return environment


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


def find_codex_session(codex_home: Path, since: float, run_dir: Path) -> Path:
    """Return the newest Codex session file a run wrote.

    Codex stores sessions as ``<codex_home>/.codex/sessions/YYYY/MM/DD/rollout-*.jsonl``, all
    runs together. A run's session is the one that records the run directory as its working
    directory, which keeps runs in parallel apart.

    Args:
        codex_home: The Codex home the run used.
        since: Start of the run, in seconds since the epoch; compared with the modification
            time to the whole second.
        run_dir: The run directory, matched as given and resolved.

    Raises:
        QpdaError: If no session file of this run directory was written since then.
    """
    sessions = codex_home / CODEX_SESSIONS_DIR
    start = math.floor(since)
    directories = {str(run_dir), str(run_dir.resolve())}
    candidates = [
        path
        for path in sessions.rglob("rollout-*.jsonl")
        if path.stat().st_mtime >= start and codex_session_cwd(path) in directories
    ]
    if not candidates:
        raise QpdaError(f"no Codex session for {run_dir} in {sessions} since the run started")
    return max(candidates, key=lambda path: path.stat().st_mtime)


def copy_skill(root: Path, skill: str, run_dir: Path) -> Path:
    """Copy one skill into the run directory's ``.agents/skills``, where Codex finds it.

    Args:
        root: Repository root.
        skill: Skill folder name under ``skills/``.
        run_dir: The fresh run directory.

    Returns:
        The skill copy.
    """
    target = run_dir / CODEX_SKILLS_DIR / skill
    shutil.copytree(root / "skills" / skill, target)
    return target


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
    codex_home: Path | None = None,
    r_libs_user: RLibsUser = real_r_libs_user,
    harness_version: ProgramVersion = program_version,
    execute: bool = True,
    timeout_s: float | None = None,
    effort: str | None = None,
) -> RunResult:
    """Run one review or adversary review in a fresh, empty directory.

    An adversary run gets the checked report, its session and the prompt check
    result in ``<run>/input/``. After the harness finishes, the report and the harness's
    session file are validated, redacted and copied to
    ``reviews/<tool>/<part>/<harness>-<model slug>/`` (adversary runs: below the checked run's
    folder, in ``adversary/<harness>-<model slug>/``), with ``run.json`` (see
    :class:`~qpda_partlist_review.runinfo.RunInfo`).

    Args:
        root: Repository root.
        tool: Tool id.
        part: Part id.
        harness: "claude-code", "pi" or "codex".
        model: Model id; for pi ``<provider>/<model id>``.
        kind: "review" or "adversary".
        report: For adversary runs, the checked ``report.md``, with its ``session.jsonl``
            next to it.
        workdir_base: Folder for the run directory; defaults to the system temporary folder.
        pi_agent_dir: pi's agent folder; defaults to ``$PI_CODING_AGENT_DIR`` or
            ``~/.pi/agent``.
        codex_home: Folder Codex runs with as its home directory; defaults to
            ``$QPDA_CODEX_HOME`` or ``~/.config/qpda/codex-home``.
        r_libs_user: Codex runs: function returning the user's R library folder, passed on
            as ``R_LIBS_USER``.
        harness_version: Function returning the version of the harness program, recorded in
            ``run.json``.
        execute: Whether to execute the harness; if false, only prepare the run directory.
        timeout_s: Seconds after which a running harness is stopped and the run fails; None
            for no limit.
        effort: Claude Code only: effort level, one of ``EFFORTS``; None for the default.

    Returns:
        The run directory, the command, and the destination folder if executed.

    Raises:
        QpdaError: If inputs are missing or invalid, the harness fails or exceeds the time
            limit, or it writes no valid and complete report.
    """
    if effort is not None and (harness != "claude-code" or effort not in EFFORTS):
        raise QpdaError(
            f"effort {effort!r} with {harness}: effort is one of {', '.join(EFFORTS)}, "
            "for claude-code only"
        )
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
    checked = _prepare_adversary_input(root, tool, part, report, run_dir) if report else None
    if checked is None:
        part_spec = load_partlist(root).part(part)
        input_dir = run_dir / INPUT_DIR
        input_dir.mkdir()
        (input_dir / "scope.json").write_text(
            json.dumps({"feature_labels": part_spec.feature_labels()}, ensure_ascii=False, indent=2)
            + "\n",
            encoding="utf-8",
        )
    agent_dir = pi_agent_dir_default() if pi_agent_dir is None else pi_agent_dir
    home = codex_home_default() if codex_home is None else codex_home
    command = _command(root, harness, kind, model, prompt, run_dir, agent_dir, effort)
    if not execute:
        return RunResult(run_dir=run_dir, command=tuple(command), destination=None)
    environment = codex_environment(home, r_libs_user()) if harness == "codex" else None
    version = harness_version(command[0])
    skill_commit, skill_dirty = repository_state(root)
    started = time.time()
    _execute(command, run_dir, environment, timeout_s)
    duration = time.time() - started
    _collect(root, tool, part, harness, checked, run_dir, destination, home, agent_dir, started)
    cost, tokens = harness_usage(harness, run_dir / HARNESS_LOG)
    info = RunInfo(
        harness=harness,
        harness_version=version,
        model=model,
        started=dt.datetime.fromtimestamp(started, dt.UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
        duration_s=round(duration, 1),
        cost_usd=cost,
        tokens=tokens,
        prompt_check="passed" if check_prompt(root, destination).passed else "failed",
        skill_commit=skill_commit,
        skill_dirty=skill_dirty,
        effort=effort,
    )
    write_run_info(destination / RUN_INFO_FILE, info)
    return RunResult(run_dir=run_dir, command=tuple(command), destination=destination)


def _command(
    root: Path,
    harness: Harness,
    kind: PromptKind,
    model: str,
    prompt: str,
    run_dir: Path,
    agent_dir: Path,
    effort: str | None,
) -> list[str]:
    if harness == "claude-code":
        return claude_command(copy_plugin(root, run_dir), model, prompt, effort)
    if harness == "pi":
        return pi_command(root, SKILL_NAMES[kind], agent_dir, run_dir, model, prompt)
    copy_skill(root, SKILL_NAMES[kind], run_dir)
    return codex_command(model, prompt)


def _prepare_adversary_input(
    root: Path, tool: str, part: str, report: Path, run_dir: Path
) -> tuple[Review, bool]:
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
    prompt_check = check_prompt(root, report.parent)
    (input_dir / "prompt_check.txt").write_text(prompt_check.summary(), encoding="utf-8")
    scope = {
        "reviewed_report": {"harness": review.harness, "model": review.model},
        "criterion_ids": [verdict.criterion for verdict in review.verdicts],
        "feature_labels": sorted(review.feature_labels_to_check()),
    }
    (input_dir / "scope.json").write_text(
        json.dumps(scope, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    return review, prompt_check.passed


def _execute(
    command: list[str], run_dir: Path, environment: dict[str, str] | None, timeout_s: float | None
) -> None:
    log = run_dir / HARNESS_LOG
    try:
        with log.open("wb") as stdout:
            completed = subprocess.run(
                command,
                cwd=run_dir,
                stdin=subprocess.DEVNULL,
                stdout=stdout,
                env=environment,
                timeout=timeout_s,
                check=False,
            )
    except FileNotFoundError as error:
        raise QpdaError(f"{command[0]}: not found on PATH") from error
    except subprocess.TimeoutExpired as error:
        raise QpdaError(f"{command[0]} stopped after {timeout_s:g} s; see {log}") from error
    if completed.returncode != 0:
        raise QpdaError(f"{command[0]} exited with status {completed.returncode}; see {log}")


def _collect(
    root: Path,
    tool: str,
    part: str,
    harness: Harness,
    checked: tuple[Review, bool] | None,
    run_dir: Path,
    destination: Path,
    codex_home: Path,
    pi_agent_dir: Path,
    started: float,
) -> None:
    name = REPORT_FILE if checked is None else ADVERSARY_FILE
    produced = run_dir / name
    if not produced.is_file():
        raise QpdaError(f"{run_dir}: the harness wrote no {name}; see {run_dir / HARNESS_LOG}")
    partlist = load_partlist(root)
    written = (
        load_review(produced, partlist) if checked is None else load_adversary(produced, partlist)
    )
    if (written.tool, written.part) != (tool, part):
        raise QpdaError(f"{produced}: reports on {written.tool}/{written.part}, not {tool}/{part}")
    if isinstance(written, Review):
        pins = tuple(
            ReviewedComponent(c.name, c.repository, c.version, _resolve_commit(c))
            for c in load_tool(root, tool).components_for(part)
        )
        check_complete(written, partlist.part(part), pins, str(produced))
    else:
        assert checked is not None
        check_adversary_complete(written, *checked, str(produced))
    replacements = default_replacements(run_dir, repository=root)
    if harness == "claude-code":
        session = find_claude_session(run_dir, claude_config_dir())
    elif harness == "pi":
        session = find_pi_session(run_dir)
    else:
        session = find_codex_session(codex_home, started, run_dir)
        replacements |= codex_replacements(session, codex_home)
    destination.mkdir(parents=True, exist_ok=True)
    for source, target in ((produced, destination / name), (session, destination / SESSION_FILE)):
        shutil.copyfile(source, target)
        redact_file(target, replacements)
    if harness == "pi":
        endpoints = pi_endpoint_replacements(pi_agent_dir)
        redact_file(destination / name, endpoints)
        redact_pi_settings(destination / SESSION_FILE, endpoints)


def _resolve_commit(component: Component) -> str:
    if SHA.fullmatch(component.version):
        return component.version
    tag = f"refs/tags/{component.version}"
    peeled = f"{tag}^{{}}"
    try:
        completed = subprocess.run(
            ["git", "ls-remote", "--exit-code", "--tags", "--", component.repository, tag, peeled],
            capture_output=True,
            text=True,
            check=True,
            stdin=subprocess.DEVNULL,
            timeout=30,
            env=os.environ | {"GIT_TERMINAL_PROMPT": "0"},
        )
    except (OSError, subprocess.SubprocessError) as error:
        raise QpdaError(
            f"could not resolve tag {component.version!r} for {component.name}"
        ) from error
    refs = {
        name: commit
        for commit, name in (
            line.split("\t", maxsplit=1) for line in completed.stdout.splitlines() if "\t" in line
        )
    }
    commit = refs.get(peeled) or refs.get(tag)
    if commit is None or not SHA.fullmatch(commit):
        raise QpdaError(f"tag {component.version!r} for {component.name} did not resolve to a SHA")
    return commit
