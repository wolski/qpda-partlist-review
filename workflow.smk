# Review grid: every part of every tool, by every model in config.yaml, then an
# adversary review of each report by the next model, then the comparison.
#   .venv/bin/snakemake -s workflow.smk -n                              # what would run
#   .venv/bin/snakemake -s workflow.smk -j 4 --resources local_gpu=1 codex=2    # run
# See docs/running.md.

from pathlib import Path

from workflow_helpers import (
    adversary_targets,
    codex_slots,
    gpu_slots,
    review_targets,
    run_args,
    tool_ids,
)

configfile: "config.yaml"

ROOT = Path(workflow.basedir)
QPDA = ".venv/bin/qpda"

wildcard_constraints:
    tool="[a-z0-9_]+",
    part="[a-z_]+",
    label="[a-z0-9-]+",
    adv="[a-z0-9-]+",


rule all:
    input:
        site="public/index.html",


# Reviews are expensive: inputs are ancient(), so editing a tool entry, the part list or a
# prompt does not rerun finished reviews. Rerun deliberately with -R review or -f <report.md>.
rule review:
    input:
        tool=ancient("tools/{tool}.yaml"),
        partlist=ancient("partlist.yaml"),
        prompt=ancient("prompts/review.md"),
    output:
        report="reviews/{tool}/{part}/{label}/report.md",
        session="reviews/{tool}/{part}/{label}/session.jsonl",
    params:
        args=lambda wc: run_args(config, wc.label),
    resources:
        local_gpu=lambda wc: gpu_slots(config, wc.label),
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
        local_gpu=lambda wc: gpu_slots(config, wc.adv),
        codex=lambda wc: codex_slots(config, wc.adv),
    log:
        "logs/adversary/{tool}/{part}/{label}/{adv}.log",
    shell:
        "{QPDA} run {wildcards.tool} {wildcards.part} --kind adversary"
        " --report {input.report:q} {params.args} > {log:q} 2>&1"


rule profile:
    input:
        tool=ancient("tools/{tool}.yaml"),
    output:
        profile="tools/{tool}.profile.json",
    log:
        "logs/profile/{tool}.log",
    shell:
        "{QPDA} profile {wildcards.tool} > {log:q} 2>&1"


rule assemble:
    input:
        reviews=review_targets(ROOT, config),
        adversary=adversary_targets(ROOT, config),
        profiles=expand("tools/{tool}.profile.json", tool=tool_ids(ROOT, config)),
    output:
        comparison="comparison.md",
    log:
        "logs/assemble.log",
    shell:
        "{QPDA} assemble > {log:q} 2>&1"


rule site:
    input:
        comparison="comparison.md",
    output:
        site="public/index.html",
    log:
        "logs/site.log",
    shell:
        "make docs > {log:q} 2>&1"
