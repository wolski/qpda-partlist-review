import { highlightedYaml } from '../../shared/highlight.js'

/** A YAML source shown read-only and coloured, in the light DOM so the app stylesheet applies. */
export class YamlBlock extends HTMLElement {
  #source = ''

  get source (): string { return this.#source }

  set source (text: string) {
    this.#source = text
    const code = document.createElement('code')
    highlightedYaml(text, code)
    const pre = document.createElement('pre')
    pre.className = 'yaml'
    pre.append(code)
    this.replaceChildren(pre)
  }
}

customElements.define('yaml-block', YamlBlock)

declare global {
  interface HTMLElementTagNameMap { 'yaml-block': YamlBlock }
}
