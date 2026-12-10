import './app.css'
import type { Tabulator } from '../shared/tabulator.js'
import { exportUrl, loadExport } from './data.js'
import { reviewRows } from './projections/reviews.js'
import { toolList } from './projections/tools.js'
import { mountReviews } from './render/tabulator.js'
import './render/yaml-block.js'
import { parseRoute } from './routes.js'
import './shell/qpdac-app.js'
import '../shared/attribution.js'

// Load the export once. The address names the view; the shell renders it, and the review table
// is mounted the first time the Reviews view is shown and again when its host is new.

async function main (): Promise<void> {
  const app = document.querySelector('qpdac-app')
  if (!app) throw new Error('QPDAC viewer shell is missing')
  try {
    const data = await loadExport(exportUrl())
    const defaults = { part: data.parts[0]?.id ?? '', tool: toolList(data)[0]?.id ?? '' }
    let table: { host: HTMLElement; table: Tabulator } | null = null

    const mount = async (): Promise<void> => {
      await app.updateComplete
      if (app.route.view !== 'reviews') {
        table?.table.destroy()
        table = null
        return
      }
      const host = app.hostFor('reviews')
      if (table?.host === host) return
      table?.table.destroy()
      table = { host, table: await mountReviews(host, reviewRows(data)) }
    }
    const report = (error: unknown): void => { app.error = String(error) }
    const navigate = (): void => {
      const before = app.route.view
      app.route = parseRoute(window.location.hash, defaults)
      if (app.route.view !== before) window.scrollTo(0, 0)
      void mount().catch(report)
    }

    app.data = data
    app.route = parseRoute(window.location.hash, defaults)
    window.addEventListener('hashchange', navigate)
    await mount()
  } catch (error) {
    app.error = String(error)
    throw error
  }
}

void main()
