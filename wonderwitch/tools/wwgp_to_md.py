# WWGP reader (index.html + texts/*.html, from WWGP_Qute_EN_Reader.zip) -> Markdown cards
# python3 wwgp_to_md.py <unpacked reader folder> <output folder, e.g. wonderwitch/wwgp>
import sys, os, re
from bs4 import BeautifulSoup
SRC, OUT = sys.argv[1], sys.argv[2]

def esc(t):
    t = t.replace('\\', '\\\\')
    for c in '`*_[]<>|':
        t = t.replace(c, '\\' + c)
    t = re.sub(r'^(\s*)#', r'\1\\#', t, flags=re.M)
    t = re.sub(r'^(\s*)([-+=]{3,})', lambda m: m.group(1) + '\\' + m.group(2), t, flags=re.M)
    return t

def body(t):
    # plain text -> Markdown: blank lines kept, other line ends as hard breaks
    lines = [l.rstrip() for l in t.strip('\n').split('\n')]
    out = []
    for i, l in enumerate(lines):
        nxt = lines[i + 1] if i + 1 < len(lines) else ''
        l = esc(l)
        if l.startswith(' '):
            l = '&nbsp;' * (len(l) - len(l.lstrip(' '))) + l.lstrip(' ')
        out.append(l + ('  ' if l and nxt else ''))
    return '\n'.join(out)

def slug(s):
    s = re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')
    return s[:50].strip('-') or 'entry'

def text_page(fn):
    p = BeautifulSoup(open(os.path.join(SRC, 'texts', fn), encoding='utf-8').read(), 'html.parser')
    eyebrow = p.select_one('.eyebrow').get_text(' ', strip=True)
    orig = [a['href'] for a in p.select('nav a') if a['href'].startswith('http')]
    sheet = p.select_one('.sheet')
    notice = p.select_one('.notice')
    return eyebrow, (orig[0] if orig else None), notice.get_text(' ', strip=True) if notice else '', sheet.get_text() if sheet else ''

def link(a):
    return '[%s](%s)' % (esc(a.get_text(' ', strip=True).replace(' ↗', '')), a['href'])

idx = BeautifulSoup(open(os.path.join(SRC, 'index.html'), encoding='utf-8').read(), 'html.parser')
os.makedirs(os.path.join(OUT, 'entries'), exist_ok=True)
os.makedirs(os.path.join(OUT, 'events'), exist_ok=True)
rows = {}
used_texts = set()
for art in idx.select('article.recordcard'):
    year = art['data-year']
    num = art.select_one('.num').get_text(strip=True).replace('No. ', '')
    title = art.select_one('h2').get_text(strip=True)
    by = art.select_one('.by').get_text(' ', strip=True) if art.select_one('.by') else ''
    blurb = art.select_one('.blurb').get_text(' ', strip=True) if art.select_one('.blurb') else ''
    fname = '%s-%s-%s.md' % (year, num.replace('.', '_').zfill(3), slug(title))
    L = ['# %s' % esc(title), '', '**WonderWitch Grand Prix %s, entry No. %s**' % (year, num)]
    if by: L += ['', esc(by)]
    if blurb: L += ['', '> ' + esc(blurb)]
    panel = art.select_one('details.extra .panel')
    main_dl = None
    if panel:
        fact = panel.select_one('.fact')
        if fact: L += ['', '*' + esc(' · '.join(s.get_text(' ', strip=True) for s in fact.find_all('span'))) + '*']
        for h3 in panel.find_all('h3'):
            L += ['', '## ' + esc(h3.get_text(strip=True)) + ' (original archive)', '']
            ul = h3.find_next_sibling('ul')
            for li in ul.find_all('li'):
                a = li.find('a'); sm = li.find('small')
                if main_dl is None: main_dl = a['href']
                L.append('- %s%s' % (link(a), ' — ' + esc(sm.get_text(' ', strip=True)) if sm else ''))
        for det in panel.select('details.more'):
            summ = det.find('summary').get_text(' ', strip=True)
            if summ.startswith('English reading copies'):
                continue
            L += ['', '### ' + esc(summ), '']
            hint = det.find('p', class_='hint')
            if hint: L += [esc(hint.get_text(' ', strip=True)), '']
            if summ.startswith('File checksums'):
                L += ['| File | SHA-256 |', '| --- | --- |']
                for h, c in zip(det.find_all('div', class_='hint'), det.find_all('code')):
                    L.append('| %s | `%s` |' % (esc(h.get_text(strip=True)), c.get_text(strip=True)))
                continue
            for li in det.select('ul li'):
                a = li.find('a'); sm = li.find('small')
                L.append('- %s%s' % (link(a), ' — ' + esc(sm.get_text(' ', strip=True)) if sm else ''))
        crumbs = [a for a in panel.select('.links a') if a['href'].startswith('http')]
        if crumbs:
            L += ['', '## Qute', ''] + ['- ' + link(a) for a in crumbs]
        texts = []
        for det in panel.select('details.more'):
            if det.find('summary').get_text(' ', strip=True).startswith('English reading copies'):
                texts = [(a.get_text(strip=True), a['href']) for a in det.select('a')]
    else:
        texts = []
    if not texts:
        for a in art.select('.actions a'):
            if a['href'].startswith('texts/'):
                texts = [(a.get_text(strip=True), a['href'])]
    if not main_dl:
        L += ['', '*Qute lists no download for this entry.*']
    if texts:
        L += ['', '## English reading copies', '']
        L += ['- [%s](#%s)' % (esc(lbl), slug(lbl)) for lbl, _ in texts]
        for lbl, href in texts:
            fn = href.split('/', 1)[1]
            used_texts.add(fn)
            eyebrow, orig, notice, sheet = text_page(fn)
            L += ['', '<a id="%s"></a>' % slug(lbl), '', '### ' + esc(lbl), '']
            meta = []
            if orig: meta.append('[Original on Qute](%s)' % orig)
            L += [' · '.join(meta + ['*' + esc(notice) + '*']), '', body(sheet)]
    L += ['', '---', '', '[← WWGP catalogue](../README.md)', '']
    open(os.path.join(OUT, 'entries', fname), 'w', encoding='utf-8').write('\n'.join(L))
    rows.setdefault(year, []).append((num, title, by, blurb, fname, main_dl))

# events
ev_sections = []
for sec in idx.find_all('section'):
    links = [a for a in sec.find_all('a') if a.get('href', '').startswith('texts/event-')]
    if not links: continue
    year = sec.find(class_='year').get_text(strip=True) if sec.find(class_='year') else sec.get_text(' ', strip=True).split()[0]
    items = []
    for a in links:
        fn = a['href'].split('/', 1)[1]; used_texts.add(fn)
        eyebrow, orig, notice, sheet = text_page(fn)
        lbl = a.get_text(strip=True)
        mdn = '%s-%s.md' % (year, slug(lbl))
        E = ['# WWGP %s · %s' % (year, esc(lbl)), '']
        if orig: E += ['[Original on Qute](%s)' % orig, '']
        E += ['*' + esc(notice) + '*', '', body(sheet), '', '---', '', '[← WWGP catalogue](../README.md)', '']
        open(os.path.join(OUT, 'events', mdn), 'w', encoding='utf-8').write('\n'.join(E))
        items.append((lbl, mdn))
    ev_sections.append((year, items))

coll = []
for sec in idx.find_all('section'):
    a = [x for x in sec.find_all('a') if x.get('href', '').startswith('http') and ('.zip' in x['href'] or 'allworks' in x['href'] or 'entries/index' in x['href'])]
    if a and not sec.select('article'):
        coll.append((sec.get_text(' ', strip=True).split()[0], a))

names = {'2001': '2001', '2002': '2002', '2003': '2003'}
R = ['# WonderWitch Grand Prix 2001-2003', '',
     'An English catalogue of the %d entries of Qute\'s WonderWitch Grand Prix, one card per entry: credits, the original short description, the links to the original files on Qute\'s site (wwgp.qute.co.jp) and the English reading copies of its manuals. Entry numbers follow Qute\'s catalogues.' % sum(len(v) for v in rows.values()), '',
     'Titles are unofficial English renderings and some name readings are inferred. The reading copies are unofficial, machine-assisted translations with manual editing: they can contain mistakes, above all in technical instructions and conditions of use; in-game scripts, source listings and data tables are left out. Qute and the individual authors keep all their rights. No programs, source code, artwork or copies of Qute\'s archives are here: the downloads go to Qute\'s site, which uses plain HTTP (a browser may block the download: copy the link) and whose availability is not guaranteed. Not affiliated with Qute, Bandai or any entrant.', '',
     'Years: ' + ' · '.join('[%s](#wwgp-%s)' % (y, y) for y in sorted(rows)) + ' · [Official archives](#official-archives) · [Event pages](#event-pages)', '']
for y in sorted(rows):
    R += ['## WWGP %s' % y, '', '| No. | Title | Author · genre | Qute download |', '| --- | --- | --- | --- |']
    for num, title, by, blurb, fname, dl in sorted(rows[y], key=lambda r: float(r[0])):
        R.append('| %s | [%s](entries/%s) | %s | %s |' % (num, esc(title), fname, esc(by), '[%s](%s)' % (esc(dl.rsplit('/', 1)[1]), dl) if dl else '—'))
    R.append('')
R += ['## Official archives', '']
for y, links in sorted(coll):
    R.append('- **%s**: ' % y + ' · '.join(link(a) for a in links))
R += ['', '## Event pages', '']
for y, items in sorted(ev_sections):
    R.append('- **%s**: ' % y + ' · '.join('[%s](events/%s)' % (esc(l), m) for l, m in items))
R += ['', 'Converted from the offline reader [`WWGP_Qute_EN_Reader.zip`](../WWGP_Qute_EN_Reader.zip) (open its `index.html` to search the catalogue offline); see its `README.txt` for how it was made and for the dictionary credits (JMdict, EDRDG).', '']
open(os.path.join(OUT, 'README.md'), 'w', encoding='utf-8').write('\n'.join(R))
all_texts = set(os.listdir(os.path.join(SRC, 'texts'))) - {'reader.css'}
print('entries', sum(len(v) for v in rows.values()), 'texts used', len(used_texts), 'of', len([t for t in all_texts if t.endswith('.html')]))
print('unused', sorted(t for t in all_texts if t.endswith('.html') and t not in used_texts)[:20])
