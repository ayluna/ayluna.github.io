# ayluna.github.io

Quarto website, converted from the hand-written site on 2026-12-20. The old pages are in
`../ayluna-old-site-backup-2026-12-20/` (not part of the repo).

## Edit and preview

- Pages: `index.qmd` (home), `about.qmd`, `research.qmd`, `publications.qmd`, `advising.qmd` (Markdown).
- Publications: `_data/publications.yml`, one entry per item. The Publications page, the home page's
  "Recent publications", and the Research page's "Selected work" are all built from it (`_pubs.R`).
  - To feature a paper under a research area, add the area id to `featured:` and give a `label:` (link text) and `url:`.
  - Area ids: sound-change, individual-differences, cantonese, autism-speech, social-voice, washo, phonology.
- Look: `theme.scss` (colors and fonts from the old site.css). Menu and footer: `_quarto.yml`.
- Preview while editing: `quarto preview` in this folder. Build: `quarto render` (writes `docs/`).

## Publishing (docs/ option)

1. `quarto render` (writes the site to `docs/`), then commit and push, including `docs/`.
2. First time only: on GitHub, Settings → Pages → Build and deployment → Deploy from a branch → `main`, folder `/docs`.
   Until this is switched, GitHub keeps serving the repo root, which no longer has an index.html.
   Meanwhile the root `404.html` forwards visitors to the same page under `/docs/`. After the switch it can be deleted.

## Open items

- Home page has no photo yet. The email address is obfuscated (email-obfuscation in _quarto.yml).
- About page: "Bluesky" had no link on the old site and was dropped; add it back with your handle.
- PDFs linked from the old site that do not exist (links removed, text kept):
  - images/yu_stability_2014.pdf
  - images/Language80.pdf
  - images/JEAL13.pdf
  - images/NALS11.pdf
  - images/Phonology17.pdf
  - images/OUP2013TOC.pdf
  - images/Labphon10.pdf
  - images/Turkish_clitics.pdf
- Old UChicago blog links (book reviews, 2019 Annual Review proofs) now redirect to the home page; links removed.
- Dead links kept as they were (need new URLs):
  - advising.qmd: home.uchicago.edu/~jkirby, home.uchicago.edu/~jbphillips, stanford.edu/~etking
  - publications.yml: home.uchicago.edu/~jkirby (2007 ICPhS entry), tjl.nccu.edu.tw (Yang & Yu 2019)

## scripts/

One-time conversion scripts kept for the record (`extract_publications.py`, `fix_publications.py`,
`convert_pages.py`). Do not rerun them: they would overwrite edits to the .yml and .qmd files.
