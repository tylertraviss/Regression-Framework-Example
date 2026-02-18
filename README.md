# Google.com Regression Testing Framework

Python Selenium regression tests for Google.com search, using pytest and the Page Object Model.

## Structure

```
TestingGoogle/
├── config/
│   ├── __init__.py
│   ├── settings.py          # BASE_URL, timeouts, logging
│   └── logging_config.py    # Logging setup
├── pages/
│   ├── __init__.py
│   └── google_search_page.py   # Page Object for Google search
├── tests/
│   ├── __init__.py
│   └── test_google_search.py   # Regression tests
├── conftest.py                  # Pytest fixtures (driver)
├── requirements.txt
└── README.md
```

## Setup

1. Create a virtual environment (recommended):

   ```bash
   python -m venv .venv
   source .venv/bin/activate   # Windows: .venv\Scripts\activate
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Install Chrome and ensure ChromeDriver is on your PATH, or use `webdriver-manager` (add to `requirements.txt` and use in `conftest.py`) for automatic driver management.

## Run tests

From the project root:

```bash
pytest tests/ -v
```

Headless Chrome is used by default. To run with a visible browser, remove or comment out the `--headless` option in `conftest.py`.

## Allure reporting

Tests are instrumented for [Allure](https://allure.qameta.io/). To view reports you need the **Allure CLI** (separate from the Python package).

**Install Allure CLI (required once)**

- **macOS (Homebrew):** `brew install allure`
- **Other:** See [Install Allure CLI](https://allure.qameta.io/docs/latest/#_installing_a_commandline)

**1. Run tests and collect Allure results**

```bash
pytest tests/ -v --alluredir=allure-results
```

**2. View the report**

- **Quick (opens in browser):**  
  `allure serve allure-results`

- **Or generate static HTML then open:**  
  `allure generate allure-results -o allure-report --clean`  
  Then run: `open allure-report/index.html` (macOS) or open the file in your browser.

- **Helper script:** `./scripts/allure-report.sh` — generates the report and opens it (checks for Allure CLI).

The report includes steps (from the page object), epic/feature/story, and a screenshot attachment when a test fails.
## Logging

Logging is configured at session start and writes to:

- **Console** – same format as file (pytest may capture it; use `pytest -s` to see live).
- **File** – `logs/test_run.log` (created automatically).

Format: `timestamp | level | logger_name | message`. Loggers used: `conftest`, `pages.google_search_page`, `tests.test_google_search`.

- **Level**: set `TEST_LOG_LEVEL` (e.g. `DEBUG`, `INFO`, `WARNING`). Default is `DEBUG`.
- **Example**: `TEST_LOG_LEVEL=INFO pytest tests/ -v -s`
