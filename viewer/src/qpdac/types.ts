// The export `qpda export` writes, as schema/qpdac.schema.json describes it. Projections and
// the shell take these types and never fetch, so their tests run on inline data.

export interface Build { commit: string | null; dirty: boolean | null; generated: string }

/** The pinned rOpenSci statistical software standards; our copy is in standards/ of this repository. */
export interface StandardsSource { url: string; repository: string; commit: string }

/** A family of QPDA's own standards; candidate ones are still under discussion. */
export interface Family { code: string; title: string; description: string; status: 'agreed' | 'candidate' }

/** A standard a review judges Y, N or NA: rOpenSci's, at `location` in our copy, or QPDA's own with its text. */
export interface Standard {
  code: string
  source: 'rOpenSci' | 'QPDA'
  label: string
  location: string | null
  family: string | null
  statement: string | null
  why: string | null
  typical_fail: string | null
  references: string[]
}

export interface TermReference { snapshot: string; id: string; relation: string }

/** A method's standing: established; valid only under assumptions that often fail; known to break the test's error control. */
export type FeatureClass = 'standard' | 'disputed' | 'unsafe'

export interface Feature {
  id: string | null
  label: string
  description: string | null
  prepaired_row: string | null
  class: FeatureClass
  /** Why the method is disputed or unsafe; null for standard rows. */
  caution: string | null
  /** DOIs behind the caution. */
  references: string[]
  terms: TermReference[]
}

/** A part-list table as its file in `config/` holds it: `rows[n]` is line n + 2 of `path`. */
export interface ConfigTable {
  id: string
  path: string
  columns: string[]
  rows: string[][]
}

export interface Part {
  id: string
  title: string
  label: string
  covers: string
  /** Codes of the standards the part is judged on, in review order. */
  standards: string[]
  features: Feature[]
}

export interface Term {
  id: string
  label: string
  branch: string
  parents: string
  synonyms: string
  definition: string
  psi_ms_relation: string
  psi_ms_anchor_id: string
  psi_ms_anchor_label: string
}

export interface Vocabulary { id: string; title: string; source_url: string; path: string; terms: Term[] }

/** A reviewer: its run folder name, `<harness>/<model>`, the model id and its short form. */
export interface Model { label: string; name: string; model: string; short: string }

export interface Stats {
  revision: string
  first_revision: string
  last_revision: string
  first_ai_date: string | null
  first_ai_revision: string | null
  ai_commits: number
  source_lines: number
  ci_configs: number
  coverage_configured: boolean
  coverage_percent: number | null
  coverage_source: string | null
}

export interface ComponentProfile {
  first_commit: string
  last_commit: string
  commits: number
  contributors: number
  tags: number
  stats: Stats | null
}

export interface Component {
  name: string
  repository: string
  version: string
  licence: string
  language: string
  parts: string[] | null
  profile: ComponentProfile | null
}

export interface Paper { doi: string; cited_by: number | null }

export interface Tool {
  id: string
  title: string
  excluded_parts: string[]
  yaml: string
  profiled_on: string | null
  papers: Paper[]
  components: Component[]
}

/** rOpenSci's srr verdicts: met, not met, not applicable. */
export type VerdictValue = 'Y' | 'N' | 'NA'

export interface Verdict { standard: string; verdict: VerdictValue; reason: string; disputed: boolean }

export type FindingStatus = 'found' | 'not found' | 'unclear'

export interface Finding {
  label: string
  status: FindingStatus
  proposed: boolean
  name: string | null
  implementation: string
  evidence: string
  documentation: string
  note: string
  false_claim: boolean
}

export interface Defect { summary: string; evidence: string }

export interface Adversary { label: string; model: string; report: string; findings: string[] }

export interface Run {
  tool: string
  part: string
  label: string
  harness: string
  effort: string | null
  report: string
  verdicts: Verdict[]
  features: Finding[]
  defects: Defect[]
  adversaries: Adversary[]
}

/** Share Y / (Y + N + NA) of verdicts for one model (null: all models), tool and part (null: every part). */
export interface Score {
  model: string | null
  tool: string
  part: string | null
  ticks: number
  votes: number
  percent: number
  level: number
}

export interface Export {
  format: number
  title: string
  repository: string
  build: Build
  standards_source: StandardsSource
  families: Family[]
  standards: Standard[]
  parts: Part[]
  tables: ConfigTable[]
  vocabularies: Vocabulary[]
  models: Model[]
  tools: Tool[]
  runs: Run[]
  scores: Score[]
}

export type ViewId = 'overview' | 'comparison' | 'reviews' | 'tools' | 'catalog' | 'tables'

/** What the address names: a view and its selection. */
export type Route =
  | { view: 'overview'; model: string | null }
  | { view: 'comparison'; part: string; tool: string | null }
  | { view: 'reviews' }
  | { view: 'tools'; tool: string }
  | { view: 'catalog'; mode: 'features' | 'terms'; term: { snapshot: string; id: string } | null }
  | { view: 'tables'; table: string }
