"""Regression tests for Google.com search."""

import allure
import logging

import pytest
from selenium.common.exceptions import TimeoutException

from pages.google_search_page import GoogleSearchPage

logger = logging.getLogger(__name__)


@allure.epic("Google.com")
@allure.feature("Search")
class TestGoogleSearch:
    """Regression suite for Google search."""

    # ---------- Search submission (positive) ----------

    @allure.title("Search via Enter key returns results page")
    @allure.story("Search submission")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_search_via_enter_returns_results(self, driver):
        """Search with Enter key and verify results page loads."""
        logger.info("TEST START: test_search_via_enter_returns_results")
        page = GoogleSearchPage(driver)
        page.open().search("selenium python", submit_with_enter=True)
        page.wait_for_results_page()
        url = driver.current_url
        logger.debug("Current URL: %s", url)
        assert "search" in url, "Expected to be on search results page"
        logger.info("TEST PASSED: results page URL confirmed")

    @allure.title("Search via button returns results page")
    @allure.story("Search submission")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_search_via_button_returns_results(self, driver):
        """Search using Google search button and verify results."""
        logger.info("TEST START: test_search_via_button_returns_results")
        page = GoogleSearchPage(driver)
        page.open().search("pytest", submit_with_enter=False)
        page.wait_for_results_page()
        url = driver.current_url
        logger.debug("Current URL: %s", url)
        assert "search" in url, "Expected to be on search results page"
        logger.info("TEST PASSED: results page URL confirmed")

    @allure.title("Search with special characters returns results page")
    @allure.story("Search submission")
    @allure.severity(allure.severity_level.NORMAL)
    def test_search_with_special_characters(self, driver):
        """Query with symbols and special chars still reaches results."""
        page = GoogleSearchPage(driver)
        page.open().search("python @ 3.12 & pytest", submit_with_enter=True)
        page.wait_for_results_page()
        assert "search" in driver.current_url

    @allure.title("Search with numbers returns results page")
    @allure.story("Search submission")
    @allure.severity(allure.severity_level.NORMAL)
    def test_search_with_numbers(self, driver):
        """Numeric query returns results page."""
        page = GoogleSearchPage(driver)
        page.open().search("42 3.14 2024", submit_with_enter=True)
        page.wait_for_results_page()
        assert "search" in driver.current_url

    @allure.title("Search with long query returns results page")
    @allure.story("Search submission")
    @allure.severity(allure.severity_level.MINOR)
    def test_search_with_long_query(self, driver):
        """Long search string still submits and shows results."""
        long_query = "how to write selenium pytest regression tests for web applications " * 2
        page = GoogleSearchPage(driver)
        page.open().search(long_query.strip(), submit_with_enter=True)
        page.wait_for_results_page()
        assert "search" in driver.current_url

    # ---------- Search input (positive) ----------

    @allure.title("Typed query appears in search input before submit")
    @allure.story("Search input")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_search_query_appears_in_input_before_submit(self, driver):
        """Verify typed query appears in search box before submitting."""
        query = "regression testing"
        logger.info("TEST START: test_search_query_appears_in_input_before_submit (query=%r)", query)
        page = GoogleSearchPage(driver)
        page.open()
        page.driver.find_element(*page.SEARCH_INPUT).send_keys(query)
        value = page.get_search_input_value()
        logger.debug("Input value for assertion: %r", value)
        assert value == query, f"Expected input {query!r}, got {value!r}"
        logger.info("TEST PASSED: search input value matches query")

    @allure.title("Search input is empty on fresh homepage load")
    @allure.story("Search input")
    @allure.severity(allure.severity_level.NORMAL)
    def test_search_input_empty_on_fresh_load(self, driver):
        """Homepage loads with empty search box."""
        page = GoogleSearchPage(driver)
        page.open()
        value = page.get_search_input_value()
        assert value == "", f"Expected empty input, got {value!r}"

    # ---------- Homepage / navigation (positive) ----------

    @allure.title("Homepage loads and page title contains Google")
    @allure.story("Homepage")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_homepage_title_contains_google(self, driver):
        """Opening Google sets title containing 'Google'."""
        page = GoogleSearchPage(driver)
        page.open()
        title = driver.title
        assert "Google" in title, f"Expected title to contain 'Google', got {title!r}"

    @allure.title("Homepage URL is Google")
    @allure.story("Homepage")
    @allure.severity(allure.severity_level.NORMAL)
    def test_homepage_url_is_google(self, driver):
        """After open(), current URL is Google homepage."""
        page = GoogleSearchPage(driver)
        page.open()
        url = driver.current_url
        assert "google.com" in url, f"Expected google.com in URL, got {url!r}"

    # ---------- Negative: timeout / no search ----------

    @allure.title("Wait for results page without searching times out (negative)")
    @allure.story("Negative")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.description("Calling wait_for_results_page without submitting a search must raise TimeoutException.")
    def test_wait_for_results_without_searching_times_out(self, driver):
        """On homepage, waiting for results URL should timeout."""
        page = GoogleSearchPage(driver)
        page.open()
        with pytest.raises(TimeoutException):
            page.wait_for_results_page(timeout=2)

    @allure.title("Get result links without searching times out (negative)")
    @allure.story("Negative")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.description("get_result_links waits for results page; from homepage it must timeout.")
    def test_get_result_links_without_search_times_out(self, driver):
        """From homepage, get_result_links should timeout (no results page)."""
        page = GoogleSearchPage(driver)
        page.open()
        with pytest.raises(TimeoutException):
            page.get_result_links(timeout=2)

    # ---------- Negative: empty / edge input ----------

    @allure.title("Empty search submitted still leads to valid page (negative)")
    @allure.story("Negative")
    @allure.severity(allure.severity_level.MINOR)
    @allure.description("Submitting empty query should not crash; we get either homepage or search URL.")
    def test_empty_search_submission_does_not_break(self, driver):
        """Empty string search: page should still be Google (home or search)."""
        page = GoogleSearchPage(driver)
        page.open().search("", submit_with_enter=True)
        url = driver.current_url
        assert "google" in url, f"Expected Google page after empty search, got {url!r}"

    # ---------- Parametrized (more tests for Allure) ----------

    @pytest.mark.parametrize("query", ["allure report", "pytest selenium", "google"])
    @allure.title("Search for '{query}' returns results page")
    @allure.story("Search submission")
    @allure.severity(allure.severity_level.NORMAL)
    def test_parametrized_search_returns_results(self, driver, query):
        """Multiple queries all reach results page."""
        page = GoogleSearchPage(driver)
        page.open().search(query, submit_with_enter=True)
        page.wait_for_results_page()
        assert "search" in driver.current_url


