# Running reviews

A review is one agent run on one part of one tool. It starts in a fresh directory that holds only a read-only copy of the tool's code at the pinned commit, from a prompt that holds everything else the agent reads: the task, the review skill, the part's criteria and feature rows, the text of the standards they cite, and the report template. The reviewer's personal instruction files, skills, memories and MCP servers are switched off, and the agent needs no network. It never installs or runs the tool's code.

Every run leaves four files: the prompt, the report, the session file that records what the agent read and did, and `run.json` with the model, the harness version and the commit of this repository.

## Setup

```bash
uv sync --group dev --group workflow --group docs
```

`qpda` is this repository's command line. `workflow.smk` schedules reviews with the models and tools in [review-grid.yaml](https://github.com/wolski/qpda-partlist-review/blob/main/config/review-grid.yaml).

## Clones and prompts

```bash
.venv/bin/qpda clone [<tool> ...]     # check out each component once; default: every tool
.venv/bin/qpda prompts                # write every review prompt to build/prompts/<tool>/<part>.md
.venv/bin/qpda render-prompt <tool> <part>
```

`qpda clone` checks out each component of a [tool entry](tool-entry.md) at its pinned version into `clones/<tool>/<component>/`, which Git ignores, and records the resolved commits in `clones/<tool>/clones.json`. A clone is kept until its pin changes; `qpda run` clones what is missing, under a lock so that parallel runs wait for each other. Each run gets a read-only copy of the working trees it reviews, without `.git`, in `./src/<component>`.

The prompt of a tool and part is the same for every model. The review skill in `skills/` stays the source; the prompt carries its `SKILL.md`, the part's section of the part list, only the standards that part cites, and the report template. `qpda prompts` writes all of them, so they can be read before a grid starts.

## One review

```bash
.venv/bin/qpda run <tool> <part> --harness pi --model <provider>/<model>
.venv/bin/qpda run <tool> <part> --harness claude-code --model <claude model> --effort medium
.venv/bin/qpda run <tool> <part> --harness codex --model <openai model>
```

`qpda run` renders the prompt, creates the run directory with the copies of the code, starts the harness, checks the report, redacts local paths and copies the prompt (`prompt.md`), the report, the session and `run.json` to `reviews/<tool>/<part>/<harness>-<model>/`.

Git ignores `session.jsonl`. Keep the sessions on the review machine: the workflow treats a missing session as an unfinished review and runs it again, and adversary reviews read it. `qpda run` refuses a run folder that already holds a session; `--force` replaces it. Archive the round first (see [Review rounds](#review-rounds)).

A fresh report must answer every criterion and feature row for the part. It must list each component configured for that part in the [tool entry](tool-entry.md) once, with its repository, version and the commit `qpda clone` resolved. The runner checks that each feature link starts with `<repository>/blob/<commit>/` for a validated component before saving the report.

## Adversary reviews

An adversary review tries to refute one report. Its prompt adds the report, the report's prompt check, the scope to check and a digest of the review session: one line per tool call, with long arguments cut. It opens every cited line in its copy of the code, and marks each verdict as confirmed or disputed and each found feature as confirmed or a false claim.

The runner checks that a fresh adversary report identifies the review it received, agrees with the measured prompt check, and has one check per verdict and per found or proposed feature. The comparison shows unchecked items in archived reports.

A report is never checked by the model that wrote it. In the grid, the models in `config/review-grid.yaml` form a ring and each model's reports are checked by the next one.

```bash
.venv/bin/qpda run <tool> <part> --kind adversary \
  --report reviews/<tool>/<part>/<run>/report.md --harness pi --model <provider>/<model>
```

The result lands in `adversary/<harness>-<model>/` below the checked run.

## Run missing reviews

The default Snakemake target discovers tool entries in `tools/` when the run starts and schedules missing primary reviews with Qwen, DeepSeek, and Codex. Run the same command after adding another tool. A review needs its report and session files.

```bash
.venv/bin/snakemake -s workflow.smk -n                                        # what would run
.venv/bin/snakemake -s workflow.smk -j 4 --resources qwen=1 deepseek=1 codex=2
.venv/bin/snakemake -s workflow.smk -f reviews/<tool>/<part>/<run>/report.md -j 1   # redo one review
```

Put explicit targets before `--resources`: that option takes every following word as a resource, so targets after it fail with a parse error. In zsh, keep several targets in an array (`"${targets[@]}"`); an unquoted string variable reaches Snakemake as one target.

| Setting | Where | What it does |
| --- | --- | --- |
| `models` | `config/review-grid.yaml` | The reviewing models, in the order of the ring |
| `default_primary: false` | per model | Reserves a model for explicit review targets and the full grid |
| `local_endpoint` | per local model | Selects the local endpoint resource. `--resources qwen=1 deepseek=1` allows one job per endpoint at a time |
| `effort` | per Claude Code model | Effort level passed to Claude Code; recorded in `run.json` |
| `timeout_min` | `config/review-grid.yaml` | Stops a hung run and counts it as failed |
| `--resources codex=2` | command line | Limits how many Codex runs are active at once |

`qpda run` clones a tool's components itself where they are missing, so a grid needs no separate setup. Finished reviews are kept. Editing a tool entry, the part list or a prompt does not rerun them; use `-f <report>` or `-R review` to rerun on purpose. Logs are in `logs/<rule>/`, and a failed run keeps its run directory, which the log names.

When using Snakemake metadata from before the move into `config/`, add `--rerun-triggers code mtime params software-env`. This skips input-path changes so the manifest move alone does not reschedule completed reviews.

Commit before starting a grid. `run.json` records the commit and whether the working tree had uncommitted changes, and that is the only link between a report and the version of the skill that wrote it.

Run `make docs` to build the site from completed reports. Request the `all` target explicitly to run the full configured review grid, adversary checks, and site build together.

The comparison, its scores and the review grid follow `excluded_parts` in the [tool entry](tool-entry.md). Reports already written for an excluded part keep their pages.

## How each harness is isolated

### Claude Code

```bash
claude -p --setting-sources project,local --permission-mode acceptEdits \
  --allowedTools "Read,Glob,Grep,Write,Edit,Bash(ls *),..." --strict-mcp-config \
  --system-prompt-snapshot on --model <model> \
  --output-format stream-json --verbose "<prompt>"
```

| Flag | Effect |
| --- | --- |
| `--setting-sources project,local` | Leaves out the user's CLAUDE.md, skills, hooks and plugins, and keeps the subscription login. `--bare` would do the same but accepts only an API key |
| `--strict-mcp-config` | With no config file, loads no MCP server |
| `--allowedTools` | Allows reading and writing the report. Everything else is refused, which is what keeps the tool's code from being installed or run and the network unused |
| `--system-prompt-snapshot on` | Writes the full context into the session file |

### pi, for local models

```bash
pi -p --no-context-files --no-skills --no-extensions --no-mcp \
  --no-prompt-templates --agent-dir <pi agent dir> --session-dir <run>/session \
  --model <provider>/<model> "<prompt>"
```

pi runs with a separate agent directory so that local host names stay out of the session files. Give the providers neutral names there:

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

pi has no command allowlist and no network sandbox. For local models the rules against running the tool's code and using the network are instructions in the prompt, and the adversary review reports a session that broke them.

### Codex

```bash
codex exec --ignore-user-config --skip-git-repo-check -s workspace-write \
  -c approval_policy="never" \
  -m <model> --json "<prompt>"
```

Codex runs with `HOME` set to a directory that holds only `.codex/auth.json`, a link to the login. `--ignore-user-config` alone still loads `~/.codex/AGENTS.md` and the skills in `~/.agents/skills`. The sandbox allows writing in the run directory and no network.

## After a run

`qpda check-prompt <run dir>` compares the first user message of the session with the run's `prompt.md`. Runs from before prompts were recorded have none and cannot be checked; adversary reviews therefore go to newer runs only. `qpda run` does this itself and writes the result to `run.json`.

Redaction replaces the run directory, the home directory and the local folder of this repository with `<run-dir>`, `<home>` and `<repository>`. Every run replaces the hosts of the pi providers, from the pi agent folder (`--pi-agent-dir`, else `$PI_CODING_AGENT_DIR`, else `~/.pi/agent`; the workflow sets the variable from `pi_agent_dir` in the grid), with `<pi-provider-host>`. For Codex it also replaces the account and user ids in the session metadata.

`qpda export` gathers the part list, the active tool entries and every review the comparison shows into one JSON file, `qpdac.json`, in the structure of `schema/qpdac.schema.json`. It also computes the scores, so the viewer and any other reader show the same numbers.

## Review rounds

Each round ends with one zip of its reviews, sessions included, as one version of a Zenodo record, and a git tag on the commit holding its reports.

1. Run the round; commit the reports, adversary reviews, prompts and `run.json`
2. `.venv/bin/qpda snapshot` writes `build/snapshots/qpdac-reviews-<date>.zip`; copy it off the review machine
3. `git tag round-<date>` and push the tag
4. Upload the zip to Zenodo as a new version of the record

The zip holds `reviews/<tool>/` for each tool in `tools/`, the export `qpdac.json` and a README with the commit, layout and licence. `qpda snapshot` writes nothing when a run lacks its session or a file names a local model host: an FGCZ compute node (`fgcz-c-*`) or a host of the pi providers.

Snakemake deletes a job's outputs, session included, before it reruns the job with `-f` or `-R`; snapshot the round before forcing a rerun.

## The site

```bash
make build-web                                                # build the viewer into the Python package
make docs                                                     # build the guides, publish build/site/
make docs-serve                                               # look at it on localhost:8102
QPDA_DEPLOY_TARGET=user@web-host.example.org:/srv/www/site/ .venv/bin/qpda deploy
```

The published site in `build/site/` has three parts:

- the comparison viewer at the root: Overview, Comparison, Reviews, Tool configurations and Parts catalog
- `data/qpdac.json`, the export the viewer reads
- `docs/`, the guides and every report page

The viewer is a TypeScript application in `viewer/`, built with Vite like the apb-studio viewers. `make build-web` builds it and copies the bundle into `src/qpda_partlist_review/viewer/web/`, which is committed; `make check-web-assets` fails when that bundle differs from the sources. `npm --prefix viewer run dev` serves the viewer with live reload and forwards `data/` and `docs/` to `qpda view`.

`qpda site` collects the guides and every report of an active tool with its session file and `run.json` in `docs/site-src/`. Zensical reads the configuration in `docs/mkdocs.yml` and renders that Markdown into `docs/site/`. `qpda publish build/site` then copies the viewer, writes the export and copies the guides. All three output directories are generated. [Zensical configuration](https://zensical.org/docs/setup/basics/)

The build is not strict: report text is written by models, and the builder reads some of it, such as `[3-6]` in a search pattern, as a broken link. The links of the hand-written pages are checked by a test instead.

On the site a report page shows its results first and the prompt and command log last. The files under `reviews/` stay exactly as the agents wrote them. Text in a report that a browser would read as an HTML tag is escaped, so placeholders such as `<run-dir>` stay visible and a report cannot inject markup.

`qpda deploy` copies `build/site/` to a web folder with rsync over SSH and then makes the files readable for the web server. The target comes from `QPDA_DEPLOY_TARGET` or `--target` and is not stored in this repository. The `all` target builds the site locally. Deployment uses the separate command above.
