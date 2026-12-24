import MarkdownIt from 'markdown-it'
import { chapterLine, repositoryFile } from '../links.js'
import type { Chapter, Standard } from '../types.js'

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

/** Markdown, HTML and Pandoc spans of a line, reduced to its text. */
function plain (line: string): string {
  return line
    .replace(/\[\*\*([^*\]]+)\*\*\]\{#[^}]+\}/g, '$1')
    .replace(/\s*\(\[original\]\([^)]*\)\)/g, '')
    .replace(/\[([^\]]*)\]\([^)]*\)/g, '$1')
    .replace(/\{#[^}]+\}/g, '')
    .replace(/<[^>]+>/g, '')
    .replace(/[*`]/g, '')
    .trim()
}

/** The plain text of the entry at `line` of a chapter document, for a hover: a section heading
 * with its introduction, or a standard with its wrapped lines and notes (Why, Typical, References),
 * without the standards nested under it. Each list item starts a line with "• ". */
export function entryText (text: string, line: number): string {
  const lines = text.split('\n')
  const first = lines[line - 1]
  if (first === undefined) throw new Error(`No line ${line}`)
  const heading = /^#+\s/.test(first)
  const indent = first.search(/\S/)
  const kept = [first.replace(/^#+\s*/, '').replace(/^\s*- /, '')]
  for (const next of lines.slice(line)) {
    if (/^\s*- \[\*\*/.test(next) || /^#/.test(next)) break
    if (heading) {
      kept.push(next)
      continue
    }
    if (next.trim() === '' || next.search(/\S/) <= indent) break
    kept.push(next)
  }
  // Wrapped lines join their paragraph or item before the markup goes, so a link may span lines.
  const parts: string[] = []
  for (const item of kept.map(part => part.trim())) {
    if (item === '') parts.push('')
    else if (item.startsWith('- ') || parts.length === 0 || parts.at(-1) === '') parts.push(item)
    else parts[parts.length - 1] += ` ${item}`
  }
  return parts.map(part => plain(part.replace(/^- /, '• '))).join('\n').replace(/\n{3,}/g, '\n\n').trim()
}

/** The hover text of a standard or section: its entry in its chapter's document. */
export function sourceText (chapters: Array<Pick<Chapter, 'location' | 'text'>>, item: Pick<Standard, 'location'>): string {
  const { chapter, line } = chapterLine(chapters, item)
  return entryText(chapter.text, line)
}

/** The HTML of a chapter document whose path is `config/standards/<name>.md`. */
export function chapterHtml (text: string, repository: string, commit: string | null): string {
  const source = text
    // The viewer already supplies a line anchor for each bookdown heading.
    .replace(/^(#{2,3} .+?) +\{#[\w.-]+\}$/gm, '$1')
    // Pandoc spans such as [**G1.3**]{#G1_3}: the line ids replace their anchors.
    .replace(/\[\*\*([^*\]]+)\*\*\]\{#[^}]+\}/g, '**$1**')
    // Links relative to config/standards/, e.g. ../../standards/general.md#L199.
    .replace(/\]\(\.\.\/\.\.\/([^)]+)\)/g, (_, path: string) => `](${repositoryFile(repository, commit, path)})`)
  return markdown.render(source)
}
