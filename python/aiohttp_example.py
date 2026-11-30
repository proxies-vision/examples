"""Residential proxies with aiohttp.

pip install aiohttp
export PV_USER=... PV_PASS=...
"""
import asyncio
import os

import aiohttp

PROXY = "http://via.proxies.vision:9000"
AUTH = aiohttp.BasicAuth(os.environ["PV_USER"] + "-country-fr", os.environ["PV_PASS"])


async def main() -> None:
    async with aiohttp.ClientSession() as session:
        async with session.get("https://ipinfo.io/json", proxy=PROXY, proxy_auth=AUTH) as r:
            print(await r.json())


asyncio.run(main())
