import { commitUrl, repositoryFile, repositoryUrl } from '../links.js'
import type { Component, Export, Tool } from '../types.js'
import { citations } from './overview.js'
import type { Citation } from './overview.js'

// One tool's configuration: the chapters it is reviewed in, what is reviewed at which pin, the
// sections left out of its scores, its papers and repository statistics, and the entry's YAML.
// The Repositories view puts every tool's statistics and citations in one table.

export interface Link { text: string; href: string | null }

export interface ComponentRow {
  name: string
  repository: string
  version: string
  /** The sections the component is read for, or "All runs". */
  sections: string
  licence: string
  language: string
}

export interface StatsRow {
  name: string
  repository: string
  first: Link
  last: Link
  commits: string
  contributors: string
  tags: string
  ai: Link
  lines: string
  ci: string
  coverage: Link
}

export interface ToolPage {
  tool: Tool
  /** Titles of the chapters the tool is reviewed in. */
  chapters: string[]
  /** Sections left out of its scores, as `QP2 · UI`. */
  excluded: string[]
  components: ComponentRow[]
  stats: StatsRow[]
  profiledOn: string | null
  yamlFile: string
  yamlUrl: string
}

const MISSING = '—'

function sectionTitles (data: Pick<Export, 'sections'>, ids: string[]): string[] {
  return ids.map(id => {
    const section = data.sections.find(item => item.id === id)
    if (!section) throw new Error(`No section ${id}`)
    return `${section.id} · ${section.title}`
  })
}

function chapterTitles (data: Export, ids: string[]): string[] {
  return ids.map(id => {
    const chapter = data.chapters.find(item => item.id === id)
    if (!chapter) throw new Error(`No chapter ${id}`)
    return chapter.title
  })
}

function revision (repository: string, text: string, revision: string | undefined): Link {
  return { text, href: revision ? commitUrl(repository, revision) : null }
}

function statsRow (component: Component): StatsRow {
  const repository = repositoryUrl(component.repository)
  const profile = component.profile
  const stats = profile?.stats ?? null
  const coverage: Link = stats === null
    ? { text: MISSING, href: null }
    : stats.coverage_percent !== null
      ? {
          text: `${stats.coverage_percent}%`,
          href: stats.coverage_source === null
            ? null
            : stats.coverage_source.startsWith('https://')
              ? stats.coverage_source
              : repository.startsWith('https://github.com/') ? `${repository}/blob/${stats.revision}/${stats.coverage_source}` : null
        }
      : { text: stats.coverage_configured ? 'Configured, no report' : 'Unavailable', href: null }
  return {
    name: component.name,
    repository,
    first: profile ? revision(repository, profile.first_commit, stats?.first_revision) : { text: MISSING, href: null },
    last: profile ? revision(repository, profile.last_commit, stats?.last_revision) : { text: MISSING, href: null },
    commits: profile ? profile.commits.toLocaleString('en') : MISSING,
    contributors: profile ? profile.contributors.toLocaleString('en') : MISSING,
    tags: profile ? profile.tags.toLocaleString('en') : MISSING,
    ai: stats === null
      ? { text: MISSING, href: null }
      : stats.first_ai_date && stats.first_ai_revision
        ? { text: `${stats.first_ai_date} (${stats.ai_commits} attributed)`, href: commitUrl(repository, stats.first_ai_revision) }
        : { text: 'None found', href: null },
    lines: stats ? stats.source_lines.toLocaleString('en') : MISSING,
    ci: stats ? String(stats.ci_configs) : MISSING,
    coverage
  }
}

/** The configuration page of `toolId`. */
export function toolPage (data: Export, toolId: string, sections = data.sections): ToolPage {
  const tool = data.tools.find(item => item.id === toolId)
  if (!tool) throw new Error(`No tool ${toolId}`)
  const yamlFile = `tools/${tool.id}.yaml`
  return {
    tool,
    chapters: chapterTitles(data, tool.chapters),
    excluded: sectionTitles(data, tool.excluded_sections),
    components: tool.components.map(component => ({
      name: component.name,
      repository: repositoryUrl(component.repository),
      version: component.version,
      sections: component.sections === null ? 'All runs' : sectionTitles({ sections }, component.sections).join(', '),
      licence: component.licence,
      language: component.language
    })),
    stats: tool.components.map(statsRow),
    profiledOn: tool.profiled_on,
    yamlFile,
    yamlUrl: repositoryFile(data.repository, data.build.commit, yamlFile)
  }
}

/** A tool in the Repositories view: its citations and one statistics row per repository. */
export interface RepositoryGroup { tool: Tool; profiledOn: string | null; citations: Citation[]; stats: StatsRow[] }

/** Every tool's repositories with their statistics, tools in the tool list's order. */
export function repositoryGroups (data: Export): RepositoryGroup[] {
  return toolList(data).map(tool => ({ tool, profiledOn: tool.profiled_on, citations: citations(tool), stats: tool.components.map(statsRow) }))
}

/** The tools in alphabetical order of their titles, for the tool list. */
export function toolList (data: Export): Tool[] {
  return [...data.tools].sort((a, b) => a.title.localeCompare(b.title, 'en', { sensitivity: 'base' }))
}
