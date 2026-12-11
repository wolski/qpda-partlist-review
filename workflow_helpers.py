"""Targets and run arguments for workflow.smk, derived from config/ and tools/*.yaml."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

from qpda_partlist_review.api import load_partlist, load_tool, model_slug


@dataclass(frozen=True)
class Reviewer:
    """One harness and model from the review grid."""

    harness: str
    model: str
    local_endpoint: str | None = None
    effort: str | None = None
    default_primary: bool = True

    @property
    def label(self) -> str:
        """Run-folder name, as `qpda run` names it: ``<harness>-<model slug>``."""
        return f"{self.harness}-{model_slug(self.model)}"


def reviewers(config: dict[str, Any]) -> list[Reviewer]:
    """Return the reviewers in rotation order."""
    return [
        Reviewer(
            harness=m["harness"],
            model=m["model"],
            local_endpoint=m.get("local_endpoint"),
            effort=m.get("effort"),
            default_primary=m.get("default_primary", True),
        )
        for m in config["models"]
    ]


def reviewer(config: dict[str, Any], label: str) -> Reviewer:
    """Return the reviewer whose run-folder label is ``label``."""
    for candidate in reviewers(config):
        if candidate.label == label:
            return candidate
    raise ValueError(f"no model in config/review-grid.yaml has the run label {label!r}")


def runs_here(config: dict[str, Any], r: Reviewer) -> bool:
    """Return whether this machine runs ``r``: ``harnesses`` is "all" or names its harness.

    The Mac runs Codex and Claude Code with personal logins, the review host the local models;
    each sets ``harnesses`` on the command line, e.g. ``--config 'harnesses=[pi]'``.
    """
    harnesses = config.get("harnesses", "all")
    return harnesses == "all" or r.harness in harnesses


def adversary_of(config: dict[str, Any], label: str) -> Reviewer:
    """Return the next reviewer in rotation order, which checks ``label``'s reports."""
    order = reviewers(config)
    labels = [r.label for r in order]
    return order[(labels.index(label) + 1) % len(order)]


def tool_ids(root: Path, config: dict[str, Any]) -> list[str]:
    """Return the tools to review: every tools/*.yaml, or the list in the review grid."""
    if config["tools"] == "all":
        return sorted(path.stem for path in (root / "tools").glob("*.yaml"))
    return list(config["tools"])


def tool_parts(root: Path, config: dict[str, Any]) -> list[tuple[str, str]]:
    """Return each tool and part the grid reviews: every part a tool's entry does not exclude."""
    parts = load_partlist(root).part_ids()
    return [
        (tool, part)
        for tool in tool_ids(root, config)
        for part in parts
        if load_tool(root, tool).includes_in_comparison(part)
    ]


def review_targets(root: Path, config: dict[str, Any], *, default_only: bool = False) -> list[str]:
    """Return every review report the grid should produce: every included part of every tool.

    The review of a part the tool does not offer finds that, and says "not claimed". Parts in
    a tool's ``excluded_parts`` are left out; review one explicitly by naming its report. Only
    reviewers this machine runs (:func:`runs_here`) count.
    """
    models = [
        r
        for r in reviewers(config)
        if (r.default_primary or not default_only) and runs_here(config, r)
    ]
    return [
        f"reviews/{tool}/{part}/{r.label}/report.md"
        for tool, part in tool_parts(root, config)
        for r in models
    ]


def default_review_targets(root: Path, config: dict[str, Any]) -> list[str]:
    """Return the report and session outputs required for the default primary reviews."""
    return [
        output
        for report in review_targets(root, config, default_only=True)
        for output in (report, Path(report).with_name("session.jsonl").as_posix())
    ]


def adversary_targets(root: Path, config: dict[str, Any]) -> list[str]:
    """Return every adversary report: each review checked by the next reviewer.

    Only adversaries this machine runs count, and a review another machine writes only once it
    is in the round: the sync brings it, and the next run checks it.
    """
    if not config.get("adversary") or len(reviewers(config)) < 2:
        return []
    targets: list[str] = []
    for tool, part in tool_parts(root, config):
        for r in reviewers(config):
            adversary = adversary_of(config, r.label)
            run = f"reviews/{tool}/{part}/{r.label}"
            if runs_here(config, adversary) and (
                runs_here(config, r) or (root / run / "report.md").is_file()
            ):
                targets.append(f"{run}/adversary/{adversary.label}/adversary.md")
    return targets


def run_args(config: dict[str, Any], label: str) -> str:
    """Return the `qpda run` options selecting the harness and model of ``label``."""
    r = reviewer(config, label)
    args = f"--harness {r.harness} --model {r.model}"
    if config.get("timeout_min"):
        args += f" --timeout-min {config['timeout_min']}"
    if r.effort:
        args += f" --effort {r.effort}"
    if r.harness == "pi":
        args += f" --pi-agent-dir {Path(config['pi_agent_dir']).expanduser()}"
    return args


def codex_slots(config: dict[str, Any], label: str) -> int:
    """Return 1 for Codex runs, else 0; limits how many run at once (--resources codex=N)."""
    return 1 if reviewer(config, label).harness == "codex" else 0


def endpoint_slots(config: dict[str, Any], label: str, endpoint: str) -> int:
    """Return 1 when the review uses the named local endpoint."""
    return int(reviewer(config, label).local_endpoint == endpoint)
