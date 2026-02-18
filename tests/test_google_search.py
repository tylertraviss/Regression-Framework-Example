"""Regression tests for Google.com search."""

import allure
import pytest

from pages.google_search_page import GoogleSearchPage


@allure.epic("Google.com")
@allure.feature("Search")
class TestGoogleSearch:
    """Regression suite for Google search."""

    @allure.title("Search via Enter key returns results page")
    @allure.story("Search submission")
    def test_search_via_enter_returns_results(self, driver):
        """Search with Enter key and verify results page loads."""
        page = GoogleSearchPage(driver)
        page.open().search("selenium python", submit_with_enter=True)
        page.wait_for_results_page()
        assert "search" in driver.current_url, "Expected to be on search results page"

    @allure.title("Search via button returns results page")
    @allure.story("Search submission")
    def test_search_via_button_returns_results(self, driver):
        """Search using Google search button and verify results."""
        page = GoogleSearchPage(driver)
        page.open().search("pytest", submit_with_enter=False)
        page.wait_for_results_page()
        assert "search" in driver.current_url, "Expected to be on search results page"

    @allure.title("Typed query appears in search input before submit")
    @allure.story("Search input")
    def test_search_query_appears_in_input_before_submit(self, driver):
        """Verify typed query appears in search box before submitting."""
        query = "regression testing"
        page = GoogleSearchPage(driver)
        page.open()
        page.driver.find_element(*page.SEARCH_INPUT).send_keys(query)
        assert page.get_search_input_value() == query
