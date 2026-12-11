# By default, run missing primary reviews for the default models in config/review-grid.yaml.
# The explicit "all" target runs the full review grid, adversaries and site build.
#   .venv/bin/snakemake -s workflow.smk -n                              # what would run
#   .venv/bin/snakemake -s workflow.smk -j 4 --resources qwen=1 deepseek=1 codex=2
# See docs/running.md.

import os
from pathlib import Path

from workflow_helpers import (
    adversary_targets,
    codex_slots,
    default_review_targets,
    endpoint_slots,
    review_targets,
    run_args,
    tool_ids,
)

configfile: "config/review-grid.yaml"

ROOT = Path(workflow.basedir)
QPDA = ".venv/bin/qpda"

# Reviews live in a round folder outside git; reviews is a link to it (make round ROUND=<folder>).
# Without the link, runs would land in an untracked folder of the checkout that no sync copies.
if not (ROOT / "reviews").is_symlink():
    raise ValueError("reviews is no round link: make round ROUND=<round folder>")

# Every run redacts the hosts of the pi providers it finds in the pi agent folder. pi runs get
# the folder as --pi-agent-dir; the others read it from here. An option in their params would
# make Snakemake rerun every finished Codex and Claude Code run.
os.environ["PI_CODING_AGENT_DIR"] = str(Path(config["pi_agent_dir"]).expanduser())

wildcard_constraints:
    tool="[a-z0-9_]+",
    part="[a-z_]+",
    label="[a-z0-9-]+",
    adv="[a-z0-9-]+",


rule primary_reviews:
    default_target: True
    input:
        default_review_targets(ROOT, config),


rule all:
    input:
        site="build/site/index.html",


# Reviews are expensive: inputs are ancient(), so editing a tool entry, the part list or a
# prompt does not rerun finished reviews. Rerun deliberately with -R review or -f <report.md>.
# qpda run checks out a tool's components itself on first use; the clones are no input here,
# so cloning never makes finished reviews look outdated.
rule review:
    input:
        tool=ancient("tools/{tool}.yaml"),
        partlist=ancient("config/partlist.yaml"),
        prompt=ancient("prompts/review.md"),
    output:
        report="reviews/{tool}/{part}/{label}/report.md",
        session="reviews/{tool}/{part}/{label}/session.jsonl",
    params:
        args=lambda wc: run_args(config, wc.label),
    resources:
        qwen=lambda wc: endpoint_slots(config, wc.label, "qwen"),
        deepseek=lambda wc: endpoint_slots(config, wc.label, "deepseek"),
        codex=lambda wc: codex_slots(config, wc.label),
    log:
        "logs/review/{tool}/{part}/{label}.log",
    shell:
        "{QPDA} run {wildcards.tool} {wildcards.part} {params.args} > {log:q} 2>&1"


rule adversary:
    input:
        report="reviews/{tool}/{part}/{label}/report.md",
        session="reviews/{tool}/{part}/{label}/session.jsonl",
        prompt=ancient("prompts/adversary_review.md"),
    output:
        report="reviews/{tool}/{part}/{label}/adversary/{adv}/adversary.md",
    params:
        args=lambda wc: run_args(config, wc.adv),
    resources:
        qwen=lambda wc: endpoint_slots(config, wc.adv, "qwen"),
        deepseek=lambda wc: endpoint_slots(config, wc.adv, "deepseek"),
        codex=lambda wc: codex_slots(config, wc.adv),
    log:
        "logs/adversary/{tool}/{part}/{label}/{adv}.log",
    shell:
        "{QPDA} run {wildcards.tool} {wildcards.part} --kind adversary"
        " --report {input.report:q} {params.args} > {log:q} 2>&1"


rule profile:
    input:
        tool="tools/{tool}.yaml",
        profiler="src/qpda_partlist_review/profile.py",
    output:
        profile="tools/{tool}.profile.json",
    log:
        "logs/profile/{tool}.log",
    shell:
        "{QPDA} profile {wildcards.tool} > {log:q} 2>&1"


rule site:
    input:
        partlist="config/partlist.yaml",
        parts=sorted(str(path.relative_to(ROOT)) for path in (ROOT / "config/parts").glob("*.yaml")),
        features=["config/features.tsv", "config/feature_terms.tsv"],
        tools=sorted(str(path.relative_to(ROOT)) for path in (ROOT / "tools").glob("*.yaml")),
        reviews=review_targets(ROOT, config),
        adversary=adversary_targets(ROOT, config),
        profiles=expand("tools/{tool}.profile.json", tool=tool_ids(ROOT, config)),
        config="docs/mkdocs.yml",
        pages=sorted(str(path.relative_to(ROOT)) for path in (ROOT / "docs").glob("*.md")),
        stylesheet="docs/assets/site.css",
        footer="docs/overrides/main.html",
        logos=sorted(str(path.relative_to(ROOT)) for path in (ROOT / "docs/assets/institutions").iterdir()),
        viewer="src/qpda_partlist_review/viewer/web/index.html",
    output:
        site="build/site/index.html",
    log:
        "logs/site.log",
    shell:
        "make docs > {log:q} 2>&1"
