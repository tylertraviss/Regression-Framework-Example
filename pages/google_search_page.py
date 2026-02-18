"""Page Object for Google search page."""

import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from config.settings import BASE_URL, DEFAULT_IMPLICIT_WAIT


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
        self.driver.get(self.URL)
        return self

    @allure.step("Search for '{query}' (submit_with_enter={submit_with_enter})")
    def search(self, query: str, submit_with_enter: bool = True) -> "GoogleSearchPage":
        """Type query into search box and submit (Enter or button)."""
        search_box = self.wait.until(EC.presence_of_element_located(self.SEARCH_INPUT))
        search_box.clear()
        search_box.send_keys(query)
        if submit_with_enter:
            search_box.send_keys(Keys.RETURN)
        else:
            self.wait.until(EC.element_to_be_clickable(self.SEARCH_BUTTON)).click()
        return self

    @allure.step("Get search input value")
    def get_search_input_value(self) -> str:
        """Return current value in search box (e.g. for assertions)."""
        el = self.wait.until(EC.presence_of_element_located(self.SEARCH_INPUT))
        return el.get_attribute("value") or ""

    @allure.step("Wait for search results page (timeout={timeout}s)")
    def wait_for_results_page(self, timeout: int = 15) -> "GoogleSearchPage":
        """Wait until we're on the search results page (URL contains 'search')."""
        WebDriverWait(self.driver, timeout).until(lambda d: "search" in d.current_url)
        return self

    def get_result_links(self, timeout: int = 15) -> list[str]:
        """Return hrefs of visible result links on results page."""
        self.wait_for_results_page(timeout)
        for selector in (self.RESULT_LINKS, self.RESULT_LINKS_FALLBACK):
            links = self.driver.find_elements(*selector)
            hrefs = [ln.get_attribute("href") for ln in links if ln.get_attribute("href")]
            if hrefs:
                return hrefs
        return []
