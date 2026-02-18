"""Page Object for Google search page."""

import allure
import logging

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from config.settings import BASE_URL, DEFAULT_IMPLICIT_WAIT

logger = logging.getLogger(__name__)


class GoogleSearchPage:
    """Encapsulates Google.com search page elements and actions."""

    URL = BASE_URL

    # Locators
    SEARCH_INPUT = (By.NAME, "q")
    SEARCH_BUTTON = (By.NAME, "btnK")
    FEELING_LUCKY = (By.NAME, "btnI")
    # Result page (Google may use #search or #rso; fallback to any result-area link)
    RESULT_LINKS = (By.CSS_SELECTOR, "div#search a[href^='http']")
    RESULT_LINKS_FALLBACK = (By.CSS_SELECTOR, "div#rso a[href^='http']")

    def __init__(self, driver, wait_timeout: int = DEFAULT_IMPLICIT_WAIT):
        self.driver = driver
        self.wait = WebDriverWait(driver, wait_timeout)

    @allure.step("Open Google homepage")
    def open(self) -> "GoogleSearchPage":
        """Navigate to Google."""
        logger.info("Opening URL: %s", self.URL)
        self.driver.get(self.URL)
        logger.debug("Page loaded, current URL: %s", self.driver.current_url)
        return self

    @allure.step("Search for '{query}' (submit_with_enter={submit_with_enter})")
    def search(self, query: str, submit_with_enter: bool = True) -> "GoogleSearchPage":
        """Type query into search box and submit (Enter or button)."""
        logger.info("Searching for query=%r, submit_with_enter=%s", query, submit_with_enter)
        search_box = self.wait.until(EC.presence_of_element_located(self.SEARCH_INPUT))
        logger.debug("Search input located, clearing and typing")
        search_box.clear()
        search_box.send_keys(query)
        if submit_with_enter:
            search_box.send_keys(Keys.RETURN)
            logger.debug("Submitted search with Enter")
        else:
            self.wait.until(EC.element_to_be_clickable(self.SEARCH_BUTTON)).click()
            logger.debug("Submitted search via button")
        return self

    @allure.step("Get search input value")
    def get_search_input_value(self) -> str:
        """Return current value in search box (e.g. for assertions)."""
        logger.debug("Getting search input value")
        el = self.wait.until(EC.presence_of_element_located(self.SEARCH_INPUT))
        value = el.get_attribute("value") or ""
        logger.debug("Search input value=%r", value)
        return value

    @allure.step("Wait for search results page (timeout={timeout}s)")
    def wait_for_results_page(self, timeout: int = 15) -> "GoogleSearchPage":
        """Wait until we're on the search results page (URL contains 'search')."""
        logger.info("Waiting for results page (timeout=%ss)", timeout)
        WebDriverWait(self.driver, timeout).until(lambda d: "search" in d.current_url)
        logger.debug("Results page loaded: %s", self.driver.current_url)
        return self

    def get_result_links(self, timeout: int = 15) -> list[str]:
        """Return hrefs of visible result links on results page."""
        self.wait_for_results_page(timeout)
        for name, selector in (("RESULT_LINKS", self.RESULT_LINKS), ("RESULT_LINKS_FALLBACK", self.RESULT_LINKS_FALLBACK)):
            links = self.driver.find_elements(*selector)
            hrefs = [ln.get_attribute("href") for ln in links if ln.get_attribute("href")]
            logger.debug("Selector %s: found %d links", name, len(hrefs))
            if hrefs:
                logger.info("get_result_links: %d links found", len(hrefs))
                return hrefs
        logger.warning("get_result_links: no links found with any selector")
        return []
