# Playwright Scraper Template (Python)

Minimal, production-ready Playwright scraping template with tests and CI.

## Features
- Async Playwright with Chromium (Firefox/WebKit ready)
- Simple example `fetch_title(url)`
- Pytest, Ruff, Black, GitHub Actions CI

## Quickstart
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m playwright install --with-deps
pytest
```

## Lint
```bash
ruff check . && black --check .
```

## Notes
- Replace `fetch_title` with your scraping logic.
- For headful debug: change `launch(headless=False)`.
