(() => {
  const root = document.getElementById('parts-catalog-app');
  const source = document.getElementById('parts-catalog-data');
  if (!root || !source) return;

  const { parts, vocabularies } = JSON.parse(source.textContent);
  const entries = vocabularies.flatMap(snapshot =>
    snapshot.terms.map(term => ({ snapshot, term })));
  const key = (snapshot, id) => `${snapshot}/${id}`;
  const terms = new Map(entries.map(({ snapshot, term }) => [key(snapshot.id, term.id), term]));
  let mode = 'features';

  root.innerHTML = `
    <div class="parts-catalog-toolbar">
      <div role="group" aria-label="Catalog views" class="parts-catalog-views">
        <button type="button" data-view="features" aria-pressed="true">Features</button>
        <button type="button" data-view="terms" aria-pressed="false">PSI terms</button>
      </div>
      <div class="parts-catalog-control">
        <label for="parts-catalog-search">Search</label>
        <input id="parts-catalog-search" type="search" placeholder="Method, definition or term ID">
      </div>
      <div class="parts-catalog-control" data-part-filter>
        <label for="parts-catalog-part">Part</label>
        <select id="parts-catalog-part"><option value="">All parts</option></select>
      </div>
    </div>
    <div class="parts-catalog-meta">
      <p role="status" aria-live="polite"></p>
      <div data-downloads></div>
    </div>
    <div data-results></div>`;

  const search = root.querySelector('input');
  const partsSelect = root.querySelector('select');
  const partFilter = root.querySelector('[data-part-filter]');
  const status = root.querySelector('[role="status"]');
  const downloads = root.querySelector('[data-downloads]');
  const results = root.querySelector('[data-results]');
  const views = [...root.querySelectorAll('[data-view]')];

  function element(tag, ...children) {
    const node = document.createElement(tag);
    node.append(...children);
    return node;
  }

  function link(label, url) {
    const anchor = element('a', label);
    anchor.href = url;
    return anchor;
  }

  function termHash(snapshot, id) {
    return `#${new URLSearchParams({ snapshot, term: id })}`;
  }

  function searchText(value) {
    return value.replace(/([a-z0-9])([A-Z])/g, '$1 $2').toLowerCase();
  }

  function matches(query, ...values) {
    const haystack = searchText(values.join(' '));
    return query.every(word => haystack.includes(word));
  }

  for (const part of parts) {
    partsSelect.add(new Option(part.title, part.id));
  }
  for (const snapshot of vocabularies) {
    const download = link('Download PSI TSV', snapshot.download);
    download.download = '';
    download.title = snapshot.title;
    downloads.append(download);
  }

  function featureRow(feature) {
    const title = element('th', feature.label);
    title.scope = 'row';
    if (feature.id) title.append(element('code', feature.id));
    const scope = element('td', feature.description || '');
    if (feature.prepaired_row) {
      scope.append(element('small', `PrePAIReD · ${feature.prepaired_row}`));
    }
    const references = element('td');
    if (feature.terms.length === 0) {
      references.append(element('span', '—'));
    }
    for (const ref of feature.terms) {
      const term = terms.get(key(ref.snapshot, ref.id));
      references.append(element('div', link(term.label, termHash(ref.snapshot, ref.id)),
        element('small', ref.relation === 'exact' ? 'Exact match' : `${ref.relation} term`)));
    }
    return element('tr', title, scope, references);
  }

  function renderFeatures(query) {
    let count = 0;
    const selectedPart = partsSelect.value;
    for (const part of parts) {
      if (selectedPart && part.id !== selectedPart) continue;
      const found = part.features.filter(feature => matches(query, part.title, part.id,
        feature.id, feature.label, feature.description, feature.prepaired_row,
        ...feature.terms.flatMap(ref => {
          const term = terms.get(key(ref.snapshot, ref.id));
          return [ref.id, term.label, term.synonyms, term.definition];
        })));
      if (found.length === 0) continue;
      count += found.length;
      const headings = ['Feature', 'What to look for', 'PSI references'].map(label => {
        const heading = element('th', label);
        heading.scope = 'col';
        return heading;
      });
      const table = element('table', element('thead', element('tr', ...headings)),
        element('tbody', ...found.map(featureRow)));
      table.className = 'parts-catalog-grid';
      const container = element('div', table);
      container.className = 'parts-catalog-table';
      const section = element('section', element('h2', part.title), element('p', part.covers),
        container);
      section.id = `part-${part.id}`;
      results.append(section);
    }
    return `${count} ${count === 1 ? 'feature' : 'features'}`;
  }

  function termDetails(snapshot, term) {
    const fields = element('dl');
    const add = (label, ...value) => fields.append(element('dt', label), element('dd', ...value));
    add('Draft term ID', element('code', term.id));
    add('Definition', term.definition || 'No definition in this snapshot.');
    if (term.parents) add('Parents', term.parents);
    if (term.synonyms) add('Synonyms', term.synonyms);
    if (term.psi_ms_anchor_id) {
      const purpose = term.psi_ms_relation === 'novel' ? 'Suggested PSI-MS parent' : 'PSI-MS term';
      const accession = term.psi_ms_anchor_id.replace(':', '_');
      add(purpose, link(term.psi_ms_anchor_id,
        `https://purl.obolibrary.org/obo/${encodeURIComponent(accession)}`),
      ` · ${term.psi_ms_anchor_label}`);
    }
    add('Overlap assessment', term.psi_ms_relation);
    add('Snapshot', link(snapshot.title, snapshot.source_url));
    const heading = element('summary', element('strong', term.label),
      element('span', term.branch));
    const row = element('details', heading, fields);
    row.id = key(snapshot.id, term.id);
    return row;
  }

  function renderTerms(query) {
    const found = entries.filter(({ term }) => matches(query, term.id, term.label,
      term.branch, term.definition, term.parents, term.synonyms, term.psi_ms_anchor_id));
    for (const { snapshot, term } of found) {
      results.append(termDetails(snapshot, term));
    }
    return `${found.length} ${found.length === 1 ? 'term' : 'terms'}`;
  }

  function render() {
    for (const button of views) {
      button.setAttribute('aria-pressed', String(button.dataset.view === mode));
    }
    partFilter.hidden = mode !== 'features';
    const query = searchText(search.value.trim()).split(/\s+/).filter(Boolean);
    results.replaceChildren();
    status.textContent = mode === 'features' ? renderFeatures(query) : renderTerms(query);
    if (!results.firstChild) results.append(element('p', 'No matches.'));
  }

  function openTerm() {
    const target = new URLSearchParams(location.hash.slice(1));
    const termId = target.get('term');
    const snapshot = target.get('snapshot');
    if (!termId || !snapshot || !terms.has(key(snapshot, termId))) return;
    mode = 'terms';
    search.value = termId;
    render();
    const row = document.getElementById(key(snapshot, termId));
    row.open = true;
    row.querySelector('summary').focus();
    row.scrollIntoView({ block: 'nearest' });
  }

  for (const button of views) {
    button.addEventListener('click', () => {
      mode = button.dataset.view;
      search.value = '';
      if (new URLSearchParams(location.hash.slice(1)).has('term')) {
        history.replaceState(null, '', location.pathname + location.search);
      }
      render();
    });
  }
  search.addEventListener('input', render);
  partsSelect.addEventListener('change', render);
  window.addEventListener('hashchange', () => {
    if (new URLSearchParams(location.hash.slice(1)).has('term')) {
      openTerm();
    } else {
      mode = 'features';
      search.value = '';
      render();
    }
  });
  render();
  openTerm();
})();
