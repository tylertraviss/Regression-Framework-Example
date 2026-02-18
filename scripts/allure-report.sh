#!/usr/bin/env bash
# Generate Allure report from allure-results and open it in the browser.
# Requires: pytest tests/ -v --alluredir=allure-results (run first)
# Requires: Allure CLI (brew install allure on macOS)

set -e
cd "$(dirname "$0")/.."

if ! command -v allure &>/dev/null; then
  echo "Allure CLI is not installed."
  echo "Install it with: brew install allure"
  echo "See: https://allure.qameta.io/docs/latest/#_installing_a_commandline"
  exit 1
fi

if [ ! -d "allure-results" ] || [ -z "$(ls -A allure-results 2>/dev/null)" ]; then
  echo "No Allure results found. Run tests first:"
  echo "  pytest tests/ -v --alluredir=allure-results"
  exit 1
fi

allure generate allure-results -o allure-report --clean
echo "Report generated at allure-report/index.html"
open allure-report/index.html 2>/dev/null || xdg-open allure-report/index.html 2>/dev/null || echo "Open allure-report/index.html in your browser."
