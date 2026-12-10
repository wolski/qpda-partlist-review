import type { CellComponent, ColumnDefinition, Options, Tabulator } from '../../shared/tabulator.js'
import { TabulatorFull } from '../../shared/tabulator.js'
import { reportPage } from '../links.js'
import type { ReviewRow } from '../projections/reviews.js'

// The table boundary follows the apb-studio viewers: TabulatorFull is pinned behind one
// module, construction waits for tableBuilt, and the caller owns the handle.

const DEFAULTS: Options = {
  layout: 'fitDataFill',
  placeholder: 'No reviews',
  maxHeight: '75vh',
  columnDefaults: { headerHozAlign: 'left', resizable: true }
}

const listFilter = { headerFilter: 'list', headerFilterParams: { valuesLookup: 'all', clearable: true } } as const

const COLUMNS: ColumnDefinition[] = [
  { title: 'Tool', field: 'tool', ...listFilter },
  { title: 'Part', field: 'part', ...listFilter },
  { title: 'Model', field: 'model', ...listFilter },
  { title: 'Harness', field: 'harness', headerFilter: 'input', maxWidth: 240, tooltip: true },
  { title: '✓', field: 'met', hozAlign: 'right', headerTooltip: 'Criteria met' },
  { title: '✗', field: 'unmet', hozAlign: 'right', headerTooltip: 'Criteria not met' },
  { title: 'n/c', field: 'notClaimed', hozAlign: 'right', headerTooltip: 'Not claimed: the tool does not offer this' },
  { title: 'Checked by', field: 'checkedBy', headerFilter: 'input', maxWidth: 420, tooltip: true },
  {
    title: 'Report',
    field: 'report',
    headerSort: false,
    formatter: 'link',
    formatterParams: { label: 'report', url: (cell: CellComponent) => reportPage(String(cell.getValue())), target: '_blank' }
  }
]

/** Mount the review list in `host`. */
export async function mountReviews (host: HTMLElement, rows: ReviewRow[]): Promise<Tabulator> {
  const table = new TabulatorFull(host, { ...DEFAULTS, data: rows, columns: COLUMNS })
  await new Promise<void>(resolve => table.on('tableBuilt', resolve))
  return table
}
