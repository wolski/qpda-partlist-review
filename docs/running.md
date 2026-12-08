# Running reviews

Every review runs unattended in a fresh, empty directory, with the reviewer's own user context switched off: no personal instruction files, skills, memories or MCP servers. Only this repository's skills are loaded. The session file records what the agent saw and did, and the prompt check compares its first message with the fixed template.

## Setup

```bash
uv sync --group dev --group workflow --group docs
```

- `qpda` (this package) renders prompts, runs one review, checks prompts, redacts sessions, measures tool profiles and assembles the comparison
- `workflow.smk` runs the whole grid with Snakemake: every part of every tool, by every model in [config.yaml](../config.yaml), then the adversary reviews, the tool profiles and the comparison

## One review

```bash
.venv/bin/qpda run <tool> <part> --harness pi --model <provider>/<model>
.venv/bin/qpda run <tool> <part> --harness claude-code --model <claude model>
.venv/bin/qpda run <tool> <part> --kind adversary --report reviews/<tool>/<part>/<run>/report.md --harness pi --model <provider>/<model>
```

`qpda run` creates the run directory, launches the harness with the isolation below, checks the result, redacts the session and copies `report.md` and `session.jsonl` to `reviews/<tool>/<part>/<harness>-<model>/`. Adversary reviews land in `adversary/<harness>-<model>/` below the checked run.

## The whole grid

```bash
.venv/bin/snakemake -s workflow.smk -n                                # what would run
.venv/bin/snakemake -s workflow.smk -j 4 --resources local_gpu=1      # run
.venv/bin/snakemake -s workflow.smk -f reviews/<tool>/<part>/<run>/report.md -j 1   # redo one review
```

- **Models:** listed in `config.yaml`, in rotation order. Each report is checked by the next model in the list
- **Local GPU:** `local: true` marks models served from one shared GPU. `--resources local_gpu=1` runs them one at a time, while hosted models run in parallel
- **Codex:** `--resources codex=2` limits how many Codex runs are active at once
- **Effort:** `effort:` on a claude-code model in `config.yaml` (or `qpda run --effort`) sets Claude Code's effort level; it is recorded in `run.json` and shown in the list of reports
- **Finished reviews are kept:** inputs are marked `ancient()`, so editing a tool entry, the part list or a prompt does not rerun them. Rerun on purpose with `-f <report>` or `-R review`
- **Logs:** `logs/<rule>/...`; failed runs keep their run directory, named in the log
- **Time limit:** `timeout_min` in `config.yaml` stops a hung run and counts it as failed
- **Checks on a fresh report:** every criterion and feature row answered; components checked out at the pinned commit; feature links start with `<repository>/blob/<commit>/`. A report that fails is not copied to `reviews/`
- **`run.json`:** harness and version, model, duration, prompt check, and the commit of this repository the run used (`skill_commit`, `skill_dirty`). Commit before a grid run, so reports can be tied to a skill version

## Isolation per harness

### Claude Code

```bash
claude -p --setting-sources project,local --permission-mode acceptEdits \
  --allowedTools "Read,Glob,Grep,Write,Edit,Bash(git *),..." --strict-mcp-config \
  --plugin-dir <run>/.qpda-plugin --system-prompt-snapshot on --model <model> \
  --output-format stream-json --verbose "<prompt>"
```

- **No user settings:** leaving out the `user` setting source drops the user's CLAUDE.md, skills, hooks and plugins while keeping the subscription login. `--bare` would also work, but accepts only `ANTHROPIC_API_KEY`
- **No MCP:** `--strict-mcp-config` with no config file loads no MCP server
- **Plugin copy:** the plugin (`.claude-plugin/` and `skills/`) is copied into the run directory, because Claude Code reads files only inside its working directories
- **Narrow permissions:** `acceptEdits` and an explicit tool allowlist let the unattended run clone, read and write its report; everything else is refused, so the reviewed tool's code is never installed or run
- **Visible context:** the system-prompt snapshot puts the full context into the session file

### pi (local models)

```bash
pi -p --no-context-files --no-skills --skill <repo>/skills/<skill> --no-extensions --no-mcp \
  --no-prompt-templates --agent-dir <pi agent dir> --session-dir <run>/session \
  --model <provider>/<model> "<prompt>"
```

A separate agent directory keeps local host names out of session files. Name the providers neutrally there:

```json
{
  "providers": {
    "local-qwen": {
      "name": "Local Qwen",
      "baseUrl": "http://gpu-host.example.org:8002/v1",
      "api": "openai-completions",
      "apiKey": "<key>",
      "models": [{"id": "Qwen/Qwen4-35B-A3B-FP8", "name": "qwen4", "contextWindow": 1048576}]
    }
  }
}
```

Use the fully qualified host name if the short one does not resolve over VPN.

### Codex

`codex exec --ignore-user-config --skip-git-repo-check -s workspace-write -c sandbox_workspace_write.network_access=true -c approval_policy="never" -m <model> --json "<prompt>"`, run with `HOME` set to a directory that holds only `.codex/auth.json` (a link to the login). `--ignore-user-config` alone still loads `~/.codex/AGENTS.md` and the skills in `~/.agents/skills`. The skill is copied to `<run>/.agents/skills/`.

## After a run

- `qpda check-prompt <run dir>`: the session's first user message must equal the rendered template
- **Redaction:** run directory and home paths become `<run-dir>` and `<home>`. For Codex, the account and user IDs in the session metadata are replaced as well
- `qpda assemble`: writes `comparison.md`

## The site

```bash
make docs                                                     # stage build/site-src/, build public/
make docs-serve                                               # look at it on localhost:8102
QPDA_DEPLOY_TARGET=user@web-host.example.org:/srv/www/site/ .venv/bin/qpda deploy
```

- `qpda site` collects the comparison (front page), the pages of `docs/` and every report with its session file and `run.json` in `build/site-src/`; [Zensical](https://zensical.org) builds `public/` from there, configured by `mkdocs.yml`
- Text in reports that would be read as an HTML tag is escaped, so placeholders such as `<run-dir>` stay visible and report text cannot inject markup
- `qpda deploy` makes the target folder equal to `public/` with rsync over SSH, then makes the files readable for the web server. The target comes from `QPDA_DEPLOY_TARGET` or `--target`; it is not stored in this repository
- The grid's last rule builds the site; deploying is a separate, deliberate command
