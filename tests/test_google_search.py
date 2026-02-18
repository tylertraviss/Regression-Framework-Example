"""Regression tests for Google.com search."""

import allure
import logging

import pytest

from pages.google_search_page import GoogleSearchPage

logger = logging.getLogger(__name__)


@allure.epic("Google.com")
@allure.feature("Search")
class TestGoogleSearch:
    """Regression suite for Google search."""

    @allure.title("Search via Enter key returns results page")
    @allure.story("Search submission")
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

    @allure.title("Typed query appears in search input before submit")
    @allure.story("Search input")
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
