"""Cleanup applied once after extraction. Each fix is listed so it can be reviewed."""
import re, yaml
p = '_data/publications.yml'
head = ''.join(l for l in open(p, encoding='utf-8') if l.startswith('#'))
d = yaml.safe_load(open(p, encoding='utf-8'))
MISSING = ['JEAL13', 'Labphon10', 'Language80', 'NALS11', 'OUP2013TOC', 'Phonology17', 'Turkish_clitics', 'yu_stability_2014']
log = []
def fix(s, e):
    o = s
    s = s.replace('http://ayluna.github.io/images/', 'images/')
    s = re.sub(r'\{(target|style)=[^}]*\}', '', s)
    for m in MISSING:  # unlink dead local PDFs, keep the text
        s, n = re.subn(r'\[([^\]]+)\]\(images/' + m + r'\.pdf\)', r'\1', s)
        if n: e.setdefault('missing_pdf', []).append(f'images/{m}.pdf')
    # retired UChicago blog: links now redirect to the home page
    s, n = re.subn(r'\[([^\]]+)\]\(https?://lucian\.uchicago\.edu/[^)]+\)', r'\1', s)
    if n: e['dead_links_removed'] = n
    s = s.replace('http://10.17605/OSF.IO/HEV8P', 'https://doi.org/10.17605/OSF.IO/HEV8P')
    s = s.replace('https://doi-org.proxy.uchicago.edu/10.1075/dia.31.2.07sam', 'https://doi.org/10.1075/dia.31.2.07sam')
    s = re.sub(r'\?fbclid=[^)\s]+', '', s)
    s = s.replace('Halbertsam', 'Halberstam').replace('*PLOSONE*', '*PLOS ONE*').replace('Annual Review in Linguistics', 'Annual Review of Linguistics')
    s = s.replace('coarticulation](http://doi.org/10.5334/labphon.97).” 2019. *', 'coarticulation](http://doi.org/10.5334/labphon.97).” *')
    s = s.replace('perspective](images/jasa2016.pdf).” 2016, *', 'perspective](images/jasa2016.pdf).” *')
    s = s.replace('2014.”The stability', '2014. “The stability').replace('study.” (with Hyunjung Lee) 2014. *', 'study.” *')
    s = s.replace(',” (with Jeff Good), ed. by', ',” ed. by')
    s = s.replace('*Language, Cognition and Neuroscience*. https://doi.org/10.1080/23273798.2021.1980594 \\[[Preprint\\]](https://osf.io/u79hg/)',
                  '*Language, Cognition and Neuroscience*. <https://doi.org/10.1080/23273798.2021.1980594> \\[[Preprint](https://osf.io/u79hg/)\\]')
    s = re.sub(r'\s+', ' ', s).strip()
    if s != o: log.append(o[:70])
    return s
for e in d:
    for k in ('cite', 'note'):
        if k in e: e[k] = fix(e[k], e)
    if e.get('url'): e['url'] = e['url'].replace('http://ayluna.github.io/images/', 'images/')
    if e['type'] == 'book' and e.get('year') is None and 'Linguistics Vanguard' in e['cite']: e['year'] = 2022
with open(p, 'w', encoding='utf-8') as f:
    f.write(head); yaml.safe_dump(d, f, allow_unicode=True, sort_keys=False, width=10000)
print(len(log), 'entries changed'); print(sum('missing_pdf' in e for e in d), 'with missing PDFs unlinked')
