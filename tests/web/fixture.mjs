// A small export in the structure of schema/qpdac.schema.json: two parts, three tools, two
// models. beta leaves the UI part out; gamma has no review.

const ropensci = (code, label, location) => ({ code, source: 'rOpenSci', label, location, family: null, statement: null, why: null, typical_fail: null, references: [] })

const qpda = (code, label, family) => ({ code, source: 'QPDA', label, location: null, family, statement: `${label}.`, why: 'Because.', typical_fail: 'Typically.', references: [] })

const verdict = (standard, value, disputed = false) => ({ standard, verdict: value, reason: `${standard} reason`, disputed })

const finding = (label, status, extra = {}) => ({
  label,
  status,
  proposed: false,
  name: status === 'found' ? 'normalise' : null,
  implementation: status === 'found' ? 'normalise(method = "median")' : '',
  evidence: status === 'found' ? 'https://example.org/code#L1' : '',
  documentation: '',
  note: status === 'unclear' ? 'two readings' : '',
  false_claim: false,
  ...extra
})

const run = (tool, part, label, verdicts, features = [], defects = []) => ({
  tool,
  part,
  label,
  harness: 'codex 0.1',
  effort: null,
  report: `reviews/${tool}/${part}/${label}/report.md`,
  verdicts,
  features,
  defects,
  adversaries: []
})

const score = (model, tool, part, ticks, votes) => ({
  model,
  tool,
  part,
  ticks,
  votes,
  percent: Math.floor(100 * ticks / votes + 0.5),
  level: Math.min(4, Math.floor(5 * ticks / votes))
})

const tool = (id, title, excluded = []) => ({
  id,
  title,
  excluded_parts: excluded,
  yaml: `tool: ${id}\n`,
  profiled_on: null,
  papers: [{ doi: `10.1/${id}`, cited_by: id === 'alpha' ? 12 : null }],
  components: [{ name: `${id}lib`, repository: `https://github.com/example/${id}.git`, version: 'v1.0.0', licence: 'MIT', language: 'R', parts: null, profile: null }]
})

export const DATA = {
  format: 3,
  title: 'QPDAC',
  repository: 'https://github.com/wolski/qpda-partlist-review',
  build: { commit: 'abcdef1234567', dirty: false, generated: '2026-12-10T17:00:00Z' },
  standards_source: { url: 'https://stats-devguide.ropensci.org/standards.html', repository: 'r', commit: 'c' },
  families: [
    { code: 'PRV', title: 'Provenance', description: 'What the output records.', status: 'agreed' },
    { code: 'REP', title: 'Reproducibility', description: 'Whether a run can be repeated.', status: 'candidate' }
  ],
  standards: [
    ropensci('NRM-DOC', 'Documentation', 'standards/general.md#L60'),
    qpda('NRM-TEST', 'Tests', 'PRV'),
    qpda('UI-EXPORT', 'Export of settings', 'REP')
  ],
  parts: [
    {
      id: 'normalisation',
      title: 'Normalisation',
      label: 'Normalisation',
      covers: 'Scaling samples.',
      standards: ['NRM-DOC', 'NRM-TEST'],
      features: [{ id: 'median', label: 'median centring', description: 'Centre on the median.', prepaired_row: null, class: 'disputed', caution: 'Assumes few changes.', references: ['10.1/x'], terms: [{ snapshot: 'psi', id: 'T1', relation: 'exact' }] }]
    },
    {
      id: 'ui',
      title: 'UI',
      label: 'UI',
      covers: 'Interactive use.',
      standards: ['UI-EXPORT'],
      features: []
    }
  ],
  tables: [
    { id: 'parts', path: 'config/parts.tsv', columns: ['id', 'title', 'short_title', 'covers'], rows: [['normalisation', 'Normalisation', '', 'Scaling samples.'], ['ui', 'UI', '', 'Interactive use.']] },
    { id: 'standards', path: 'config/standards.tsv', columns: ['code', 'source', 'label', 'location', 'family'], rows: [['NRM-DOC', 'rOpenSci', 'Documentation', 'standards/general.md#L60', ''], ['NRM-TEST', 'QPDA', 'Tests', '', 'PRV'], ['UI-EXPORT', 'QPDA', 'Export of settings', '', 'REP']] }
  ],
  vocabularies: [{
    id: 'psi',
    title: 'PSI snapshot',
    source_url: 'https://example.org/psi',
    path: 'config/vocabularies/psi.tsv',
    terms: [
      { id: 'T1', label: 'MedianNormalization', branch: 'Normalization', parents: '', synonyms: 'median scaling', definition: 'Scales by the median.', psi_ms_relation: 'novel', psi_ms_anchor_id: 'MS:1', psi_ms_anchor_label: 'normalization' },
      { id: 'T2', label: 'QuantileNormalization', branch: 'Normalization', parents: '', synonyms: '', definition: 'Matches quantiles.', psi_ms_relation: 'related', psi_ms_anchor_id: '', psi_ms_anchor_label: '' }
    ]
  }],
  models: [
    { label: 'codex-gpt', name: 'codex/gpt', model: 'gpt', short: 'gpt' },
    { label: 'pi-qwen', name: 'pi/local-qwen/Qwen', model: 'local-qwen/Qwen', short: 'Qwen' }
  ],
  tools: [tool('alpha', 'Alpha'), tool('beta', 'Beta', ['ui']), tool('gamma', 'gamma suite')],
  runs: [
    run('alpha', 'normalisation', 'codex-gpt', [verdict('NRM-DOC', 'Y'), verdict('NRM-TEST', 'N', true)],
      [finding('median centring', 'found'), finding('robust z-score', 'found', { proposed: true, name: 'robscale' })],
      [{ summary: 'Docs say mean.', evidence: 'https://example.org/code#L2' }]),
    run('alpha', 'normalisation', 'pi-qwen', [verdict('NRM-DOC', 'Y'), verdict('NRM-TEST', 'Y')], [finding('median centring', 'unclear')]),
    run('beta', 'normalisation', 'codex-gpt', [verdict('NRM-DOC', 'N'), verdict('NRM-TEST', 'NA')], [finding('median centring', 'not found')]),
    run('alpha', 'ui', 'codex-gpt', [verdict('UI-EXPORT', 'Y')])
  ],
  scores: [
    score(null, 'alpha', null, 4, 5),
    score(null, 'alpha', 'normalisation', 3, 4),
    score(null, 'alpha', 'ui', 1, 1),
    score(null, 'beta', null, 0, 2),
    score(null, 'beta', 'normalisation', 0, 2),
    score('codex-gpt', 'alpha', null, 2, 3),
    score('codex-gpt', 'alpha', 'normalisation', 1, 2),
    score('codex-gpt', 'alpha', 'ui', 1, 1),
    score('codex-gpt', 'beta', null, 0, 2),
    score('codex-gpt', 'beta', 'normalisation', 0, 2),
    score('pi-qwen', 'alpha', null, 2, 2),
    score('pi-qwen', 'alpha', 'normalisation', 2, 2)
  ]
}
