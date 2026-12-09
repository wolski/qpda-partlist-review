## Tool and parts

- Tool: <!-- id from tools/ -->
- Parts in this pull request: <!-- part ids -->
- Your relation to the tool: <!-- author | contributor | user | competitor -->

## Submission checklist

Per report (one tool × one part):

- [ ] Report from the qpda-review skill's template; YAML header with tool, components, version, part, date, one verdict per criterion
- [ ] Each verdict ✓ / ✗ / "not claimed", with a one-line reason and evidence links pinned to the reviewed version
- [ ] Author line: person, harness, model; for a local model also the weights tag or hash and the quantisation
- [ ] Commit of this repository's skills used
- [ ] Session file, native format, one per report
- [ ] `qpda check-prompt` passes: the session's first user message equals the rendered prompt template
- [ ] Redactions stated
- [ ] Run setup stated: fresh empty directory, user-level instruction files off, loaded instruction files listed
- [ ] "Not run" section: what the agent could not do

Per pull request:

- [ ] One tool per pull request
- [ ] Tool entry: repositories, pinned versions, licences, languages, paper DOIs; nothing else
- [ ] Every part reviewed; parts the tool does not offer are reported "not claimed"
- [ ] New feature rows proposed by the reports added to the relevant files under `config/parts/`, then `qpda sync`

Merge gate (for maintainers):

- [ ] Two adversary reviews from outside the tool's team, each with report and session file
- [ ] Every disputed verdict, false feature claim and duplicate new row resolved
