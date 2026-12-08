"""Targets and run arguments for workflow.smk, derived from tools/*.yaml and config.yaml."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

from qpda_partlist_review.api import load_tool, model_slug


@dataclass(frozen=True)
class Reviewer:
    """One harness and model from config.yaml."""

    harness: str
    model: str
    local: bool

    @property
    def label(self) -> str:
        """Run-folder name, as `qpda run` names it: ``<harness>-<model slug>``."""
        return f"{self.harness}-{model_slug(self.model)}"


def reviewers(config: dict[str, Any]) -> list[Reviewer]:
    """Return the reviewers in rotation order."""
    return [
        Reviewer(harness=m["harness"], model=m["model"], local=bool(m.get("local", False)))
        for m in config["models"]
    ]


def reviewer(config: dict[str, Any], label: str) -> Reviewer:
    """Return the reviewer whose run-folder label is ``label``."""
    for candidate in reviewers(config):
        if candidate.label == label:
            return candidate
    raise ValueError(f"no model in config.yaml has the run label {label!r}")


def adversary_of(config: dict[str, Any], label: str) -> Reviewer:
    """Return the next reviewer in rotation order, which checks ``label``'s reports."""
    order = reviewers(config)
    labels = [r.label for r in order]
    return order[(labels.index(label) + 1) % len(order)]


def tool_ids(root: Path, config: dict[str, Any]) -> list[str]:
    """Return the tools to review: every tools/*.yaml, or the list in config.yaml."""
    if config["tools"] == "all":
        return sorted(path.stem for path in (root / "tools").glob("*.yaml"))
    return list(config["tools"])


def claimed_parts(root: Path, tool: str) -> list[str]:
    """Return the parts the tool entry claims."""
    return [claim.part for claim in load_tool(root, tool).parts if claim.claimed]


def review_targets(root: Path, config: dict[str, Any]) -> list[str]:
    """Return every review report the grid should produce."""
    return [
        f"reviews/{tool}/{part}/{r.label}/report.qmd"
        for tool in tool_ids(root, config)
        for part in claimed_parts(root, tool)
        for r in reviewers(config)
    ]


def adversary_targets(root: Path, config: dict[str, Any]) -> list[str]:
    """Return every adversary report: each review checked by the next reviewer."""
    if not config.get("adversary") or len(reviewers(config)) < 2:
        return []
    return [
        f"reviews/{tool}/{part}/{r.label}/adversary/{adversary_of(config, r.label).label}/adversary.qmd"
        for tool in tool_ids(root, config)
        for part in claimed_parts(root, tool)
        for r in reviewers(config)
    ]


def run_args(config: dict[str, Any], label: str) -> str:
    """Return the `qpda run` options selecting the harness and model of ``label``."""
    r = reviewer(config, label)
    args = f"--harness {r.harness} --model {r.model}"
    if r.harness == "pi":
        args += f" --pi-agent-dir {Path(config['pi_agent_dir']).expanduser()}"
    return args


def gpu_slots(config: dict[str, Any], label: str) -> int:
    """Return 1 for models on the shared local GPU, else 0."""
    return 1 if reviewer(config, label).local else 0
