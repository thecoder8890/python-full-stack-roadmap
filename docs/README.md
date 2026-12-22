# Static Resource Finder & Progress Tracker

This static web page is generated from the same `data/*.json` files as the Markdown indexes (`docs/data/catalog.json`) and uses only relative paths so it works on GitHub Pages project subpaths as well as locally.

## Run Locally

```bash
python3 -m http.server 8090 --directory docs
```

Then open port `8090` in your browser.

## Features

- Filter by keyword, topic, type, level, and cost (`unknown` cost never matches the confirmed free filter).
- Shareable filter URLs (private learning progress is never placed in URLs).
- Browser-local progress tracking by stable task ID with JSON export, schema-validated import, and confirmation before clearing.
- Full fallback navigation via Markdown indexes when JavaScript is disabled.
