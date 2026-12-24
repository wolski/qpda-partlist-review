import { routeHash } from '../routes.js'
import type { Export, Route } from '../types.js'
import { presentation } from '../directory.js'
import type { Directory, Label } from '../directory.js'
import { toolList } from './tools.js'

export interface Tab { label: string; route: Route; current?: boolean; result?: boolean }
interface Subnav { label: string; tabs: Tab[] }

interface ComparisonTab { set: Label; label: string; href: string; current: boolean }

/** A release can supply content to a global page without selecting its comparison tab. */
export function isSiteView (route: Route): boolean {
  return ['home', 'editor', 'chapters', 'downloads'].includes(route.view)
}

/** Enter a comparison at its Summary, or keep the current view when switching sets. */
export function comparisonTabs (data: Directory, route: Route): ComparisonTab[] {
  const global = isSiteView(route)
  const destination: Route = global ? { view: 'overview', model: null } : route
  return data.sets.map(set => ({
    set,
    label: presentation.get(set.id)?.label ?? set.title,
    href: routeHash(destination, set.id),
    current: !global && set.id === data.comparison.id
  }))
}

/** Group existing destinations without changing bookmarked addresses. */
export function navigation (data: Export, route: Route): { primary: Tab[]; subnav: Subnav | null } {
  const chapter = data.chapters[0]?.id ?? ''
  const summary: Route = route.view === 'overview' ? route : { view: 'overview', model: null }
  const overview: Tab[] = [
    { label: 'Summary', route: summary },
    { label: 'Repositories', route: { view: 'repositories' } }
  ]
  const configuration: Tab[] = [
    { label: 'Tool configurations', route: { view: 'tools', tool: toolList(data)[0]?.id ?? '' } },
    { label: 'Prompts', route: { view: 'prompts', run: data.runs[0]?.id ?? '', tool: null, model: null } },
    { label: 'Tables', route: { view: 'tables', table: data.tables[0]?.id ?? '' } },
    { label: 'Disagreements', route: { view: 'disagreements' } }
  ]
  const inOverview = overview.some(tab => tab.route.view === route.view)
  const inConfiguration = configuration.some(tab => tab.route.view === route.view)
  let subnav: Subnav | null = null
  if (inOverview) subnav = { label: 'Overview', tabs: overview }
  if (inConfiguration) subnav = { label: 'Configuration', tabs: configuration }
  return {
    primary: [
      { label: 'Overview', route: summary, current: inOverview, result: true },
      { label: 'Comparison', route: { view: 'comparison', chapter, section: null, tool: null }, result: true },
      { label: 'Features', route: { view: 'catalog', mode: 'matrix', term: null }, result: true },
      { label: 'Reviews', route: { view: 'reviews' } },
      { label: 'Configuration', route: inConfiguration ? route : configuration[0].route }
    ],
    subnav
  }
}
