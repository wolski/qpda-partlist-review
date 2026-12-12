import MarkdownIt from 'markdown-it'
import { repositoryFile } from '../links.js'

// A chapter document as HTML: every block gets the id of its first source line (`L60`), so a
// location such as `config/standards/general.md#L60` lands on its standard; links into this
// repository open its files on GitHub. The documents are this repository's own configuration.

const markdown = new MarkdownIt({ html: true })

markdown.core.ruler.push('source_lines', state => {
  const seen = new Set<number>()
  for (const token of state.tokens) {
    // A list shares its first item's line; the item carries the id.
    if (token.nesting !== 1 || !token.map || token.type === 'bullet_list_open' || token.type === 'ordered_list_open') continue
    const line = token.map[0] + 1
    if (seen.has(line)) continue
    seen.add(line)
    token.attrSet('id', `L${line}`)
  }
})

/** The HTML of a chapter document whose path is `config/standards/<name>.md`. */
export function chapterHtml (text: string, repository: string, commit: string | null): string {
  const source = text
    // Pandoc spans such as [**G1.3**]{#G1_3}: the line ids replace their anchors.
    .replace(/\[\*\*([^*\]]+)\*\*\]\{#[^}]+\}/g, '**$1**')
    // Links relative to config/standards/, e.g. ../../standards/general.md#L199.
    .replace(/\]\(\.\.\/\.\.\/([^)]+)\)/g, (_, path: string) => `](${repositoryFile(repository, commit, path)})`)
  return markdown.render(source)
}
