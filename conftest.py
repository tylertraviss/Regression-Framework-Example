"""Pytest fixtures for Selenium driver and test setup."""

import logging

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

from config.settings import DEFAULT_IMPLICIT_WAIT, DEFAULT_PAGE_LOAD_TIMEOUT
from config.logging_config import setup_logging

logger = logging.getLogger(__name__)


def pytest_configure(config):
    """Configure logging once at session start."""
    setup_logging()


def pytest_runtest_logreport(report):
    """Log test outcome (pass/fail/skip) and failure details."""
    if report.when != "call":
        return
    name = report.nodeid.split("::")[-1]
    if report.passed:
        logger.info("OUTCOME: %s PASSED", name)
    elif report.failed:
        logger.error("OUTCOME: %s FAILED", name)
        if report.longrepr:
            logger.error("Failure details:\n%s", report.longrepr)
    elif report.skipped:
        logger.warning("OUTCOME: %s SKIPPED: %s", name, getattr(report, "longrepr", report))


@pytest.fixture(scope="function")
def driver():
    """Create and yield a Chrome WebDriver; quit after test (always, even on failure/Ctrl+C)."""
    logger.info("Starting Chrome WebDriver (headless)")
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    service = Service()
    browser = webdriver.Chrome(service=service, options=options)
    browser.implicitly_wait(DEFAULT_IMPLICIT_WAIT)
    browser.set_page_load_timeout(DEFAULT_PAGE_LOAD_TIMEOUT)
    logger.debug("Driver ready: implicit_wait=%ss, page_load_timeout=%ss", DEFAULT_IMPLICIT_WAIT, DEFAULT_PAGE_LOAD_TIMEOUT)
    try:
        yield browser
    finally:
        logger.info("Quitting WebDriver")
        try:
            browser.quit()
        except Exception as e:
            logger.warning("During driver quit: %s", e)
