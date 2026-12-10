# Site generator (v6)

The core pages (home, services, ScaleOS, how we work, work, about, book, AI readiness check, 404) are generated from these two files. Edit the copy in `nx_pages.py` or the styles and scripts in `nx_core.py`, then run:

```
python3 scripts/site/nx_pages.py
```

It rewrites the HTML pages, `css/nx.css`, `js/nx.js` and `sitemap.xml`. No dependencies beyond Python 3.

## Placeholder images

`nx_art.py` draws the animated placeholder illustrations in `images/placeholders/` (industries, problems, case studies without photos, the film poster and one scene per service). Re-run it with `python3 scripts/site/nx_art.py`. To use a real photo, replace the file (or change the path in `nx_pages.py`) with one of the same aspect ratio.
