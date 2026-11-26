(() => {
  'use strict';
  const papers = JSON.parse(document.getElementById('publication-data').textContent);
  const papersById = new Map(papers.map(paper => [paper.id, paper]));
  const rows = [...document.querySelectorAll('.publication')];
  const filters = [...document.querySelectorAll('[data-filter]')];
  const search = document.getElementById('publication-search');
  const count = document.getElementById('publication-count');
  const showAll = document.getElementById('show-all');
  let activeFilter = 'all';

  function updatePublications() {
    const query = search.value.trim().toLocaleLowerCase();
    let visible = 0;
    for (const row of rows) {
      const paper = papersById.get(row.dataset.id);
      let inCategory = paper.category === activeFilter;
      if (activeFilter === 'all') inCategory = true;
      const matches = `${paper.title} ${paper.authors} ${paper.year} ${paper.venue}`.toLocaleLowerCase().includes(query);
      row.hidden = !(inCategory && matches);
      if (!row.hidden) visible++;
    }
    count.textContent = `${visible} ${visible === 1 ? 'publication' : 'publications'}${query ? ' matching your search' : ' · newest first'}`;
    document.getElementById('empty-state').hidden = visible !== 0;
    showAll.hidden = activeFilter === 'all' && !query;
    filters.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.filter === activeFilter)));
  }
  filters.forEach(button => button.addEventListener('click', () => {
    activeFilter = button.dataset.filter;
    updatePublications();
  }));
  search.addEventListener('input', updatePublications);
  showAll.addEventListener('click', () => {
    activeFilter = 'all';
    search.value = '';
    updatePublications();
  });
  updatePublications();

  const dialog = document.getElementById('citation-dialog');
  const code = document.getElementById('citation-code');
  const copyStatus = document.getElementById('copy-status');
  let citationTrigger;
  function bibtex(paper) {
    const paperLink = paper.links.find(link => /arxiv\.org\/abs\//.test(link.url));
    const id = paperLink ? paperLink.url.split('/abs/')[1] : null;
    const authors = paper.authors.replace(/\*/g, '').split(', ').join(' and ');
    const key = `${paper.id.replace(/-/g, '')}${paper.year}`;
    return `@misc{${key},\n  title = {${paper.title}},\n  author = {${authors}},\n  year = {${paper.year}},${id ? `\n  eprint = {${id}},\n  archivePrefix = {arXiv},` : ''}\n  url = {${paperLink ? paperLink.url : paper.links[0].url}}\n}`;
  }
  document.querySelectorAll('.cite-btn').forEach(button => button.addEventListener('click', () => {
    const paper = papersById.get(button.dataset.cite);
    citationTrigger = button;
    document.getElementById('citation-title').textContent = paper.title;
    code.textContent = bibtex(paper);
    copyStatus.textContent = '';
    dialog.showModal();
    document.body.classList.add('dialog-open');
  }));
  document.getElementById('close-dialog').addEventListener('click', () => dialog.close());
  dialog.addEventListener('click', event => {
    const rect = dialog.getBoundingClientRect();
    if (event.clientX < rect.left || event.clientX > rect.right || event.clientY < rect.top || event.clientY > rect.bottom) dialog.close();
  });
  dialog.addEventListener('close', () => {
    document.body.classList.remove('dialog-open');
    citationTrigger?.focus();
  });
  document.getElementById('copy-citation').addEventListener('click', async () => {
    copyStatus.textContent = 'Copying…';
    try {
      if (navigator.clipboard?.writeText) await navigator.clipboard.writeText(code.textContent);
      else {
        const field = document.createElement('textarea');
        field.value = code.textContent;
        dialog.appendChild(field);
        field.select();
        const copied = document.execCommand('copy');
        field.remove();
        if (!copied) throw new Error('Clipboard unavailable');
      }
      copyStatus.textContent = 'Copied to clipboard.';
    } catch {
      copyStatus.textContent = 'Select the citation above to copy it manually.';
    }
  });
})();
