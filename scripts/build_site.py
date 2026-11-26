"""Build a static homepage using only the Python standard library."""
from pathlib import Path
import html,json,re
ROOT=Path(__file__).resolve().parents[1]
papers=json.loads((ROOT/'content/publications.json').read_text())
esc=html.escape
rows=[]
for p in papers:
 title=esc(p['title']);url=esc(p['links'][0]['url'],quote=True)
 authors=esc(p.get('display_authors', p['authors'])).replace('Yuming Du','<span class="author-self">Yuming Du</span>')
 for name in p.get('strikethrough_authors', []):
  authors=authors.replace(esc(name), f'<s>{esc(name)}</s>')
 links=''.join(f'<a href="{esc(a["url"],quote=True)}" target="_blank" rel="noopener noreferrer">{esc(a["label"])}</a>' for a in p['links'])
 badge=f'<span class="badge">{esc(p["badge"])}</span>' if p['badge'] else ''
 rows.append(f'''<article class="publication" data-id="{p['id']}" aria-labelledby="paper-{p['id']}">
<div class="pub-year">{p['year']}<span>{esc(p['venue'])}</span></div>
<a class="pub-image" href="{url}" target="_blank" rel="noopener noreferrer" tabindex="-1" aria-hidden="true"><img src="{p['image']}" alt="" width="190" height="119" loading="lazy"></a>
<div class="pub-info"><h3 class="pub-title" id="paper-{p['id']}"><a href="{url}" target="_blank" rel="noopener noreferrer">{title}</a></h3><p class="pub-authors">{authors}</p><p class="pub-summary">{esc(p['summary'])}</p><div class="pub-links">{links}<button class="cite-btn" data-cite="{p['id']}" aria-label="Show BibTeX citation for {title}">Cite</button>{badge}</div></div>
</article>''')
s=(ROOT/'src/index.template.html').read_text().replace('{{TOTAL}}',str(len(papers))).replace('{{PUBLICATIONS}}','\n'.join(rows)).replace('{{PUBLICATION_DATA}}',json.dumps(papers,ensure_ascii=False).replace('</','<\\/'))
(ROOT/'index.html').write_text(s)
print('Built index.html:',len(papers),'publication entries;',len(s.encode()),'bytes')
