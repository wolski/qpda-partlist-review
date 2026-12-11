import type { Chapter, Export, Feature, Section, Term, Vocabulary } from '../types.js'

// The features catalog: feature rows by section with their PSI term references, and the PSI
// terms, both filtered by a search. Each word of the search must occur somewhere in the entry.

export interface Reference { snapshot: string; term: Term | undefined; id: string; relation: string }

export interface CatalogFeature { feature: Feature; references: Reference[] }

export interface CatalogSection { section: Section; features: CatalogFeature[] }

export interface CatalogTerm { snapshot: Vocabulary; term: Term }

function key (snapshot: string, id: string): string {
  return `${snapshot}/${id}`
}

/** Search text: words split at lower-to-upper case changes, in lower case. */
export function searchText (value: string): string {
  return value.replace(/([a-z0-9])([A-Z])/g, '$1 $2').toLowerCase()
}

/** The words of a search. */
export function queryWords (query: string): string[] {
  return searchText(query.trim()).split(/\s+/).filter(Boolean)
}

function matches (words: string[], ...values: Array<string | null | undefined>): boolean {
  const haystack = searchText(values.filter(value => value).join(' '))
  return words.every(word => haystack.includes(word))
}

function termIndex (data: Export): Map<string, Term> {
  return new Map(data.vocabularies.flatMap(snapshot => snapshot.terms.map(term => [key(snapshot.id, term.id), term] as const)))
}

/** The feature rows matching `query`, by section; `sectionId` (empty: all) limits the sections. */
export function catalogFeatures (data: Export, query: string, sectionId: string): CatalogSection[] {
  const words = queryWords(query)
  const terms = termIndex(data)
  return data.sections
    .filter(section => !sectionId || section.id === sectionId)
    .map(section => ({
      section,
      features: section.features
        .map(feature => ({
          feature,
          references: feature.terms.map(ref => ({ snapshot: ref.snapshot, id: ref.id, relation: ref.relation, term: terms.get(key(ref.snapshot, ref.id)) }))
        }))
        .filter(({ feature, references }) => matches(words, section.title, section.id, feature.id, feature.label, feature.description, feature.prepaired_row,
          feature.class === 'standard' ? null : feature.class, feature.caution,
          ...references.flatMap(ref => [ref.id, ref.term?.label, ref.term?.synonyms, ref.term?.definition])))
    }))
    .filter(section => section.features.length > 0)
}

/** The sections with feature rows, by chapter, for the section filter; chapters without any are left out. */
export function featureSections (data: Export): Array<{ chapter: Chapter; sections: Section[] }> {
  return data.chapters
    .map(chapter => ({ chapter, sections: data.sections.filter(section => section.chapter === chapter.id && section.features.length > 0) }))
    .filter(group => group.sections.length > 0)
}

/** The PSI terms matching `query`. */
export function catalogTerms (data: Export, query: string): CatalogTerm[] {
  const words = queryWords(query)
  return data.vocabularies.flatMap(snapshot => snapshot.terms
    .filter(term => matches(words, term.id, term.label, term.branch, term.definition, term.parents, term.synonyms, term.psi_ms_anchor_id))
    .map(term => ({ snapshot, term })))
}
