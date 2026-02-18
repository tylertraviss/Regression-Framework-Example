"""Pytest fixtures for Selenium driver and test setup."""

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

from config.settings import BASE_URL, DEFAULT_IMPLICIT_WAIT, DEFAULT_PAGE_LOAD_TIMEOUT


@pytest.fixture(scope="function")
def driver():
    """Create and yield a Chrome WebDriver; quit after test."""
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    service = Service()
    browser = webdriver.Chrome(service=service, options=options)
    browser.implicitly_wait(DEFAULT_IMPLICIT_WAIT)
    browser.set_page_load_timeout(DEFAULT_PAGE_LOAD_TIMEOUT)
    yield browser
    browser.quit()
