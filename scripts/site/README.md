# Site generator (v6)

The core pages (home, services, ScaleOS, how we work, work, about, book, AI readiness check, 404) are generated from these two files. Edit the copy in `nx_pages.py` or the styles and scripts in `nx_core.py`, then run:

```
python3 scripts/site/nx_pages.py
```

It rewrites the HTML pages, `css/nx.css`, `js/nx.js` and `sitemap.xml`. No dependencies beyond Python 3.
