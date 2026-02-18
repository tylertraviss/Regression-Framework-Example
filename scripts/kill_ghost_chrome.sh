#!/usr/bin/env bash
# Kill chromedriver and headless Chrome processes left by Selenium tests.
# Does NOT kill your normal Chrome browser.

set -e

echo "Looking for chromedriver and headless Chrome processes..."

KILLED=0

# Kill chromedriver (Selenium's driver process)
if pkill -f chromedriver 2>/dev/null; then
  echo "Killed chromedriver process(es)."
  ((KILLED++)) || true
fi

# Kill only Chrome processes with --headless (from Selenium)
if pgrep -f "Google Chrome.*--headless" >/dev/null 2>&1; then
  pkill -f "Google Chrome.*--headless" 2>/dev/null || true
  echo "Killed headless Google Chrome process(es)."
  ((KILLED++)) || true
fi

if [ "$KILLED" -eq 0 ]; then
  echo "No chromedriver or headless Chrome processes found."
else
  echo "Done."
fi
