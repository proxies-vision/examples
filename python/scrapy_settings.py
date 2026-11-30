"""Scrapy: route every request through rotating residential proxies.

Add to your project's settings.py (or use it as a spider's custom_settings).
Scrapy's built-in HttpProxyMiddleware reads credentials from the proxy URL.
"""
import os
from urllib.parse import quote

PV_PROXY = f"http://{os.environ['PV_USER']}:{quote(os.environ['PV_PASS'], safe='')}@via.proxies.vision:9000"


# In your spider:
#
# class MySpider(scrapy.Spider):
#     def start_requests(self):
#         yield scrapy.Request(url, meta={"proxy": PV_PROXY})
#
# Or for all requests, a tiny downloader middleware:
class ProxyMiddleware:
    def process_request(self, request, spider):
        request.meta.setdefault("proxy", PV_PROXY)

# DOWNLOADER_MIDDLEWARES = {"myproject.middlewares.ProxyMiddleware": 350}
