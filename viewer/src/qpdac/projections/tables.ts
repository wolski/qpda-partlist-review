import type { ConfigTable, Export } from '../types.js'

// The tables as configured in config/: one subtab each, rows as the files hold them.

/** The table with id `id`; undefined for an id the export does not have. */
export function configTable (data: Pick<Export, 'tables'>, id: string): ConfigTable | undefined {
  return data.tables.find(table => table.id === id)
}

/** Each row of `table` as an object from column name to cell, in file order. */
export function tableRows (table: ConfigTable): Array<Record<string, string>> {
  return table.rows.map(cells => Object.fromEntries(table.columns.map((column, index) => [column, cells[index] ?? ''])))
}

/** The file name a subtab shows, e.g. `config/standards.tsv` → `standards.tsv`. */
export function tableLabel (table: ConfigTable): string {
  return table.path.slice(table.path.lastIndexOf('/') + 1)
}
