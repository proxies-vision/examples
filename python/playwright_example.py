"""Playwright (Python) through a residential proxy.

pip install playwright && playwright install chromium
export PV_USER=... PV_PASS=...
"""
import os

from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(proxy={
        "server": "http://via.proxies.vision:10000",  # sticky port: one exit for the whole page load
        "username": os.environ["PV_USER"] + "-country-us-session-pw1-lifetime-10",
        "password": os.environ["PV_PASS"],
    })
    page = browser.new_page()
    page.goto("https://ipinfo.io/json")
    print(page.inner_text("body"))
    browser.close()
