"""Test configuration and constants."""

import os

BASE_URL = "https://www.google.com"
DEFAULT_IMPLICIT_WAIT = 10
DEFAULT_PAGE_LOAD_TIMEOUT = 30

# Logging
LOG_LEVEL = os.environ.get("TEST_LOG_LEVEL", "DEBUG")
LOG_FORMAT = "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"
LOG_DATE_FORMAT = "%Y-%m-%d %H:%M:%S"
LOG_DIR = "logs"
LOG_FILE = os.path.join(LOG_DIR, "test_run.log")
