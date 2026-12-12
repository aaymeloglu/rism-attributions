/* Filter within a field with OR, across fields with AND. No dependencies. */
(() => {
  const table = document.getElementById('results');
  const rows = Array.from(table.tBodies[0].rows);
  const groups = Array.from(document.querySelectorAll('[data-filter]'));
  const defaults = new Map(groups.flatMap(group => Array.from(group.querySelectorAll('[data-value]'))
    .map(button => [button, button.getAttribute('aria-pressed')])));
  const leads = new Map(rows.map(row => [row, JSON.parse(row.dataset.leads)]));
  const count = document.getElementById('result-count');
  const empty = document.getElementById('no-results');
  const moreSummary = document.querySelector('.more-filters > summary');
  // Long explanations are cut to three lines until opened. Hidden rows have no height, so each note
  // is measured the first time its row is shown.
  function fitNotes() {
    const fresh = rows.filter(row => !row.hidden && !row.dataset.fitted).map(row => row.querySelector('.note')).filter(Boolean);
    const long = fresh.filter(note => note.scrollHeight > note.clientHeight + 2);
    fresh.forEach(note => { note.closest('tr').dataset.fitted = '1'; });
    long.forEach(note => {
      const button = document.createElement('button');
      button.type = 'button';
      button.className = 'note-toggle';
      // The visible text is the same in every row, so the accessible name adds which copy it is.
      const row = note.closest('tr');
      const copy = `${row.querySelector('.copy-link').textContent}, RISM ${row.querySelector('.rism-id').textContent.trim()}`;
      const label = openNow => {
        const text = openNow ? 'Show less' : 'Show all';
        button.textContent = text;
        button.setAttribute('aria-label', `${text} of the explanation for ${copy}`);
        button.setAttribute('aria-expanded', String(openNow));
      };
      label(false);
      button.addEventListener('click', () => label(note.classList.toggle('open')));
      note.after(button);
    });
  }
  table.classList.add('clamped');
  function applyFilters() {
    const selected = Object.fromEntries(groups.map(group => [group.dataset.filter,
      new Set(Array.from(group.querySelectorAll('[data-value][aria-pressed="true"]')).map(button => button.dataset.value))]));
    groups.forEach(group => {
      const allSelected = selected[group.dataset.filter].size === group.querySelectorAll('[data-value]').length;
      const action = allSelected ? 'Clear' : 'All';
      const button = group.querySelector('.filter-all');
      button.textContent = action;
      button.setAttribute('aria-label', `${allSelected ? 'Clear' : 'Select'} all ${group.querySelector('legend').textContent} filters`);
    });
    // A field with every bubble selected does not constrain rows, so copies the field was never
    // assessed for (rejected leads) stay in until someone narrows it.
    const open = Object.fromEntries(groups.map(group => [group.dataset.filter,
      selected[group.dataset.filter].size === group.querySelectorAll('[data-value]').length]));
    const allows = (field, value) => open[field] || selected[field].has(value);
    const narrowed = groups.filter(group => group.closest('.more-filters') && !open[group.dataset.filter]).length;
    if (moreSummary) moreSummary.textContent = narrowed ? `More filters (${narrowed} in use)` : 'More filters';
    let visible = 0;
    rows.forEach(row => {
      const matches = selected.verdict.has(row.dataset.verdict) && selected.genre.has(row.dataset.genre)
        && leads.get(row).some(lead => allows('attribution', lead.attribution) && allows('prior', lead.prior)
          && allows('evidence', lead.evidence));
      row.hidden = !matches;
      if (matches) visible++;
    });
    count.textContent = `Showing ${visible} of ${rows.length} copies. Filter counts are for the whole table.`;
    empty.hidden = visible !== 0;
    fitNotes();
  }
  groups.forEach(group => {
    group.addEventListener('click', event => {
      const button = event.target.closest('button');
      if (!button) return;
      if (button.classList.contains('filter-all')) {
        const options = Array.from(group.querySelectorAll('[data-value]'));
        const allSelected = options.every(option => option.getAttribute('aria-pressed') === 'true');
        options.forEach(option => option.setAttribute('aria-pressed', String(!allSelected)));
      } else if (button.hasAttribute('data-value')) {
        button.setAttribute('aria-pressed', String(button.getAttribute('aria-pressed') !== 'true'));
      }
      applyFilters();
    });
  });
  document.getElementById('reset-filters').addEventListener('click', () => {
    defaults.forEach((value, button) => button.setAttribute('aria-pressed', value));
    applyFilters();
  });
  applyFilters();
  document.getElementById('filters').hidden = false;
  document.getElementById('reset-filters').hidden = false;

  document.querySelectorAll('table.sortable th[data-col]').forEach(th => {
    const button = document.createElement('button');
    button.type = 'button';
    button.className = 'sort-button';
    button.textContent = th.textContent;
    button.setAttribute('aria-label', `Sort by ${th.textContent}`);
    th.replaceChildren(button);
    button.addEventListener('click', () => {
      const owner = th.closest('table'), body = owner.tBodies[0], column = Number(th.dataset.col);
      const ascending = th.getAttribute('aria-sort') !== 'ascending';
      owner.querySelectorAll('[aria-sort]').forEach(header => header.removeAttribute('aria-sort'));
      th.setAttribute('aria-sort', ascending ? 'ascending' : 'descending');
      const value = row => row.cells[column].dataset.sort ?? row.cells[column].textContent.trim();
      const ordered = Array.from(body.rows).sort((a, b) => {
        const x = value(a), y = value(b);
        if ((x === '') !== (y === '')) return x === '' ? 1 : -1; // blanks last either way
        const comparison = th.dataset.type === 'number' ? Number(x) - Number(y) : x.localeCompare(y, undefined, {numeric:true});
        return comparison * (ascending ? 1 : -1);
      });
      ordered.forEach(row => body.appendChild(row));
    });
  });
})();
