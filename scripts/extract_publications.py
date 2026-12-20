"""One-time conversion: publications.html (+ research.html Selected work) -> _data/publications.yml.
Run: python3 -I scripts/extract_publications.py <path to ayluna.github.io>"""
import re, sys, subprocess, html, yaml, os
site = sys.argv[1]
pub = open(os.path.join(site, 'publications.html'), encoding='utf-8').read()
res = open(os.path.join(site, 'research.html'), encoding='utf-8').read()

def md(frag):
    out = subprocess.run(['quarto', 'pandoc', '-f', 'html', '-t', 'markdown-smart-raw_html-native_divs-native_spans-bracketed_spans', '--wrap=none'],
                         input=frag, capture_output=True, text=True, check=True).stdout.strip()
    return re.sub(r'\s+', ' ', out)

def section(sid):
    i = pub.index(f'<section id="{sid}"'); j = pub.index('</section>', i)
    return pub[i:j]

def year_of(text):
    m = re.search(r'\b(In press|19\d\d|20\d\d)\b', text)
    return 'in press' if m and m.group(1) == 'In press' else (int(m.group(1)) if m else None)

entries = []
# books
for b in re.findall(r'<div class="book-entry">(.*?)</div>\s*(?=<div class="book-entry">|</div></section>)', section('book'), flags=re.S):
    img = re.search(r'<img src="([^"]+)"', b).group(1)
    ps = re.findall(r'<p( class="book-note")?>(.*?)</p>', b, flags=re.S)
    main = [p for c, p in ps if not c][0]; note = [p for c, p in ps if c]
    e = {'type': 'book', 'cite': md(main), 'cover': img}
    if note: e['note'] = md(note[0])
    entries.append(e)
for sid, typ in [('journal', 'article'), ('chapter', 'chapter'), ('proceedings', 'other')]:
    for li in re.findall(r'<li>(.*?)</li>', section(sid), flags=re.S):
        entries.append({'type': typ, 'cite': md(li)})
for e in entries:
    e['year'] = year_of(re.sub(r'\[.*?\]\(.*?\)', lambda m: m.group(0).split('](')[0], e['cite']))
    m = re.search(r'\]\((https?://[^)\s]+|images/[^)\s]+)\)', e['cite'])
    if m: e['url'] = m.group(1)

# Selected work on research.html -> featured
for area in re.findall(r'<section class="research-area" id="([\w-]+)"', res):
    s = res.index(f'id="{area}"'); ul = res[res.index('<ul>', s):res.index('</ul>', s)]
    for href, label in re.findall(r'<li><a href="([^"]+)">(.*?)</a>', ul):
        label = html.unescape(re.sub(r'<[^>]+>', '', label))
        key = href.split('doi.org/')[-1].lower()
        hits = [e for e in entries if key in e['cite'].lower() or href in e['cite']]
        if not hits:  # match on title words
            words = re.sub(r'\s*\(.*$', '', label).lower()[:40]
            hits = [e for e in entries if words in re.sub(r'[*_]', '', e['cite']).lower()]
        if len(hits) != 1:
            print(f'UNMATCHED [{area}] {label} -> {len(hits)} hits', file=sys.stderr); continue
        e = hits[0]
        e.setdefault('featured', []).append(area)
        e['label'] = label; e['url'] = href

order = ['type', 'year', 'label', 'url', 'featured', 'cover', 'cite', 'note']
out = [{k: e[k] for k in order if k in e} for e in entries]
os.makedirs('_data', exist_ok=True)
with open('_data/publications.yml', 'w', encoding='utf-8') as f:
    f.write('# One entry per publication. Pages are built from this file.\n'
            '# type: book | article | chapter | other ; cite: Markdown citation as shown on the site\n'
            '# featured: research-area ids where the entry appears under "Selected work"; label: link text there\n')
    yaml.safe_dump(out, f, allow_unicode=True, sort_keys=False, width=10000)
from collections import Counter
print(Counter(e['type'] for e in out), 'featured:', sum('featured' in e for e in out), 'no year:', [e['cite'][:60] for e in out if e.get('year') is None])
