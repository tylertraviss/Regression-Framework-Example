# Google.com Regression Testing Framework

Python Selenium regression tests for Google.com search, using pytest and the Page Object Model.

## Structure

```
TestingGoogle/
├── config/
│   ├── __init__.py
│   └── settings.py          # BASE_URL, timeouts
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
