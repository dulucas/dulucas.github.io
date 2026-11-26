# Yuming Du — personal homepage

A static, responsive research homepage. Open `index.html` directly, or serve this directory with any static web server. The existing AGRoL and GBOpt project pages remain in place.

## Edit and build

- `src/index.template.html`: biography, MAI Image updates, page structure and contact links.
- `content/publications.json`: publication metadata, links and categories. All publications are shown by default.
- `assets/site.css`: layout, typography and responsive styles.
- `assets/site.js`: publication filtering, search and citation dialog.
- `CONTENT_SOURCES.md`: public references and asset attribution.

Build the static page with the Python standard library:

```sh
python3 scripts/build_site.py
```

No JavaScript build step or runtime framework is required. Images and fonts are local. Research links remain usable without JavaScript; filtering and citation dialogs are enhancements.

## Local preview

Export an independent, single-file HTML with embedded fonts, images, styles and scripts:

```sh
python3 scripts/export_preview.py
```

The preview is written to `~/Downloads/Yuming_Du_Homepage_Preview.html`.

For this Mac, render and check the page using Playwright and Microsoft Edge:

```sh
uv run --offline --no-project --with playwright python scripts/render_preview.py
```

Screenshots and QA results are stored locally under `preview/` and are not committed. All scripts work on local files; none pushes or deploys the site.
