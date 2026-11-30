"""Residential proxies with requests: rotating, by country, sticky session.

pip install requests
export PV_USER=... PV_PASS=...
"""
import os
from urllib.parse import quote

import requests

USER = os.environ["PV_USER"]
PASS = quote(os.environ["PV_PASS"], safe="")  # passwords with @ : / must be URL-encoded
HOST = "via.proxies.vision"


def proxies(username: str, port: int = 9000) -> dict:
    url = f"http://{username}:{PASS}@{HOST}:{port}"
    return {"http": url, "https": url}


# New exit on every request
print(requests.get("https://ipinfo.io/json", proxies=proxies(USER), timeout=30).json())

# Exit in the United Kingdom
print(requests.get("https://ipinfo.io/json", proxies=proxies(f"{USER}-country-gb"), timeout=30).json())

# Same exit for 10 minutes: session flag + sticky port 10000
sticky = proxies(f"{USER}-country-us-session-abc123-lifetime-10", port=10000)
with requests.Session() as s:
    for _ in range(2):
        print(s.get("https://ipinfo.io/ip", proxies=sticky, timeout=30).text.strip())
