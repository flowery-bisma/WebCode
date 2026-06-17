# Khaadi Website — Selenium Tests

Automated browser tests for the static Khaadi site using **pytest**, **Selenium 4**, and **Chrome** (via `webdriver-manager`).

## Prerequisites

- Python 3.10+
- Google Chrome installed

## Setup

From the project root (`Web Code`):

```bash
pip install -r requirements.txt
```

## Run tests

```bash
pytest
```

After each run, results are written to **`test-dashboard.html`** (open in your browser) and **`test-results/results.json`**.

```bash
python run_tests.py
```

Runs the suite and opens the dashboard automatically.

## Test results dashboard

Open `test-dashboard.html` in the project root to see every Selenium test on one page:

- Summary cards (total, passed, failed, duration)
- Pass-rate progress bar
- Tests grouped by module (Cart, Homepage, Navigation, etc.)
- Search and filter (All / Passed / Failed / Skipped)
- Error messages for failed tests

Useful options:

```bash
pytest -m smoke          # homepage and navigation only
pytest -m cart           # cart flows
pytest -m catalog        # products, search, filters
pytest tests/test_cart.py -v
set HEADLESS=0 && pytest # show the browser (Windows cmd)
$env:HEADLESS="0"; pytest  # PowerShell
```

The test suite starts a local HTTP server automatically (required for `localStorage` and correct page routing). You do not need to run `python -m http.server` yourself.

## Layout

| Path | Purpose |
|------|---------|
| `conftest.py` | Local server + Chrome WebDriver fixtures |
| `pages/` | Page Object helpers (home, catalog, cart, product detail) |
| `test_homepage.py` | Hero, new arrivals, category tiles |
| `test_navigation.py` | Header nav and footer links |
| `test_cart.py` | Add/remove items, cart icon |
| `test_product_detail.py` | Product page by `?id=` |
| `test_catalog.py` | Fabric, Pret, Sale, InstKhaadi listings |
| `test_search_filters.py` | Search bar and filters on Fabric page |

## Troubleshooting

- **Chrome/driver errors**: Update Chrome, then re-run `pytest` (driver is downloaded automatically).
- **Timeouts**: Increase waits in `pages/base_page.py` or run with `HEADLESS=0` to watch the UI.
- **Port in use**: Rare; restart pytest so a new port is chosen.
