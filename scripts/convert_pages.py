"""One-time conversion of about/advising/research HTML into .qmd pages."""
import re, sys, os, subprocess, html
site = sys.argv[1]
def md(frag):
    out = subprocess.run(['quarto', 'pandoc', '-f', 'html', '-t', 'markdown-smart-raw_html-native_divs-native_spans-bracketed_spans-link_attributes', '--wrap=none'],
                         input=frag, capture_output=True, text=True, check=True).stdout.strip()
    return re.sub(r'[ \t]+', ' ', out)
def main(f):
    t = open(os.path.join(site, f), encoding='utf-8').read()
    return t[t.index('<main'):t.index('</main>')]
def lead(m): return html.unescape(re.sub(r'<[^>]+>', '', re.search(r'<p class="lead">(.*?)</p>', m, re.S).group(1)))

# ---- research ----
m = main('research.html')
out = ['---', 'title: Research', 'toc: true', 'toc-title: Research areas', '---', '',
       '```{r}', 'source("_pubs.R")', '```', '', '::: {.lead}', lead(m), ':::', '']
for sec in re.findall(r'<section class="research-area" id="[\w-]+">.*?</section>', m, re.S):
    sid = re.search(r'id="([\w-]+)"', sec).group(1)
    num = re.search(r'area-number">(\d+)<', sec).group(1)
    h2 = html.unescape(re.search(r'<h2>(.*?)</h2>', sec).group(1))
    body = sec[sec.index('</div>') + 6: sec.index('<div class="selected-work">')]
    out += [f'## {h2} {{#{sid} .research-area}}', '', f'[{num}]{{.area-number}}', '', md(body), '',
            '::: {.selected-work}', '### Selected work', '', '```{r}', '#| results: asis', f'selected("{sid}")', '```', ':::', '']
    aw = re.search(r'<div class="research-award">(.*?)</div>', sec, re.S)
    if aw:
        out += ['::: {.research-award}', md(aw.group(1)), ':::', '']
    for summ, pb in re.findall(r'<details class="research-project" id="[\w-]+"><summary>(.*?)</summary><div class="project-body">(.*?)</div></details>', sec, re.S):
        out += [f'::: {{.callout-note collapse="true" appearance="simple" icon="false"}}', f'## {html.unescape(summ)}', '', md(pb), ':::', '']
open('research.qmd', 'w', encoding='utf-8').write('\n'.join(out))

# ---- about ----
m = main('about.html')
body = m[m.index('<div class="prose intro">'):]
out = ['---', 'title: About', '---', '', '::: {.lead}', lead(m), ':::', '', md(body)]
open('about.qmd', 'w', encoding='utf-8').write('\n'.join(out) + '\n')

# ---- advising ----
m = main('advising.html')
out = ['---', 'title: Advising', 'toc: true', 'toc-title: By institution', '---', '', '::: {.lead}', lead(m), ':::', '']
for sec in re.findall(r'<section class="institution" id="[\w-]+">.*?</section>', m, re.S):
    sid = re.search(r'id="([\w-]+)"', sec).group(1)
    eb = re.search(r'<p class="eyebrow">(.*?)</p>', sec).group(1)
    h2 = html.unescape(re.search(r'<h2>(.*?)</h2>', sec).group(1))
    body = sec[sec.index('</h2>') + 5:]
    out += [f'## {h2} {{#{sid}}}', '', f'[{eb}]{{.eyebrow}}', '', md(body), '']
open('advising.qmd', 'w', encoding='utf-8').write('\n'.join(out))
print('ok')
