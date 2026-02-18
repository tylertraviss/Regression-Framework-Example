"""Pytest fixtures for Selenium driver and test setup."""

import pytest
import allure
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

from config.settings import DEFAULT_IMPLICIT_WAIT, DEFAULT_PAGE_LOAD_TIMEOUT


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Store test report on the item so fixtures can use it (e.g. screenshot on failure)."""
    outcome = yield
    report = outcome.get_result()
    setattr(item, "rep_" + report.when, report)


@pytest.fixture(scope="function")
def driver(request):
    """Create and yield a Chrome WebDriver; quit after test. Screenshot attached to Allure on failure."""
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
    # Attach screenshot to Allure on test failure (before quitting driver)
    rep = getattr(request.node, "rep_call", None)
    if rep and rep.failed:
        try:
            allure.attach(
                browser.get_screenshot_as_png(),
                name="screenshot_on_failure",
                attachment_type=allure.attachment_type.PNG,
            )
        except Exception:
            pass
    browser.quit()
