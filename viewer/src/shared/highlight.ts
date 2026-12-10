// YAML coloured without an editor: the Lezer YAML parser and the class highlighter, so tokens
// carry `tok-*` classes and each viewer's stylesheet colours them.

import { classHighlighter, highlightCode } from '@lezer/highlight'
import { parser } from '@lezer/yaml'

/** Fill `element` with `code`, coloured by its YAML syntax. */
export function highlightedYaml (code: string, element: HTMLElement): void {
  element.replaceChildren()
  highlightCode(code, parser.parse(code), classHighlighter, (text, classes) => {
    if (classes === '') {
      element.append(text)
      return
    }
    const span = document.createElement('span')
    span.className = classes
    span.textContent = text
    element.append(span)
  }, () => { element.append('\n') })
}
