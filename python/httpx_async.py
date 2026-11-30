"""Concurrent requests through rotating residential proxies with httpx.

pip install httpx
export PV_USER=... PV_PASS=...
Note: httpx 0.28 removed `proxies=`; use `proxy=` as below.
"""
import asyncio
import os
from urllib.parse import quote

import httpx

PROXY = f"http://{os.environ['PV_USER']}:{quote(os.environ['PV_PASS'], safe='')}@via.proxies.vision:9000"


async def main() -> None:
    async with httpx.AsyncClient(proxy=PROXY, timeout=30) as client:
        # each new connection gets a new exit; disable keep-alive reuse to rotate per request
        tasks = [client.get("https://ipinfo.io/ip", headers={"Connection": "close"}) for _ in range(5)]
        for r in await asyncio.gather(*tasks):
            print(r.text.strip())


asyncio.run(main())
