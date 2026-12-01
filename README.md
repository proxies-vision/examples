# Residential proxy examples

Copy-paste code for using rotating and sticky residential proxies from curl, Python, Node.js, Go and PHP.
Every example was run against the live gateway before it was committed.

The examples use the [Proxies.Vision](https://proxies.vision/?utm_source=github&utm_medium=examples&utm_campaign=examples-repo) gateway, but the patterns (proxy URLs, auth,
sticky sessions, browser auth) work the same with most residential proxy providers.

## Setup

```bash
export PV_USER=your-username
export PV_PASS=your-password
```

| | Host | Port |
|---|---|---|
| HTTP, new exit per connection | `via.proxies.vision` | `9000` |
| HTTP, sticky session | `via.proxies.vision` | `10000` |
| SOCKS5, new exit per connection | `via.proxies.vision` | `11000` |
| SOCKS5, sticky session | `via.proxies.vision` | `12000` |

Targeting goes into the username:

| Username | Result |
|---|---|
| `USER` | any country |
| `USER-country-de` | Germany |
| `USER-country-us-city-newyork` | one city |
| `USER-country-gb-asn-2856` | one network (AS number) |
| `USER-country-fr-session-job1-lifetime-30` | same exit for 30 minutes (use a sticky port) |

## Examples

| Language | File | When it breaks |
|---|---|---|
| curl | [curl/examples.sh](curl/examples.sh) | [CONNECT tunnel failed, 407](https://proxies.vision/blog/curl-connect-tunnel-failed-response-407?utm_source=github&utm_medium=examples&utm_campaign=examples-repo) |
| Python requests | [python/requests_example.py](python/requests_example.py) | [Tunnel connection failed](https://proxies.vision/blog/python-requests-tunnel-connection-failed?utm_source=github&utm_medium=examples&utm_campaign=examples-repo) |
| Python httpx (async) | [python/httpx_async.py](python/httpx_async.py) | [unexpected keyword argument 'proxies'](https://proxies.vision/blog/httpx-unexpected-keyword-argument-proxies?utm_source=github&utm_medium=examples&utm_campaign=examples-repo) |
| Python aiohttp | [python/aiohttp_example.py](python/aiohttp_example.py) | [aiohttp proxy errors](https://proxies.vision/blog/aiohttp-proxy-errors?utm_source=github&utm_medium=examples&utm_campaign=examples-repo) |
| Playwright (Python) | [python/playwright_example.py](python/playwright_example.py) | [Playwright proxy errors](https://proxies.vision/blog/playwright-proxy-errors?utm_source=github&utm_medium=examples&utm_campaign=examples-repo) |
| Scrapy | [python/scrapy_settings.py](python/scrapy_settings.py) | [Scrapy proxy errors](https://proxies.vision/blog/scrapy-proxy-errors?utm_source=github&utm_medium=examples&utm_campaign=examples-repo) |
| Node.js fetch (undici) | [node/fetch-undici.mjs](node/fetch-undici.mjs) | [Node fetch and proxies](https://proxies.vision/blog/node-fetch-proxy?utm_source=github&utm_medium=examples&utm_campaign=examples-repo) |
| axios | [node/axios.mjs](node/axios.mjs) | [axios HTTPS proxy not working](https://proxies.vision/blog/axios-https-proxy-not-working?utm_source=github&utm_medium=examples&utm_campaign=examples-repo) |
| Puppeteer | [node/puppeteer.mjs](node/puppeteer.mjs) | [ERR_TUNNEL_CONNECTION_FAILED](https://proxies.vision/blog/puppeteer-err-tunnel-connection-failed?utm_source=github&utm_medium=examples&utm_campaign=examples-repo) |
| Go net/http | [go/main.go](go/main.go) | [Go proxy authentication](https://proxies.vision/blog/go-proxy-authentication?utm_source=github&utm_medium=examples&utm_campaign=examples-repo) |
| PHP cURL | [php/curl.php](php/curl.php) | [PHP cURL proxy authentication](https://proxies.vision/blog/php-curl-proxy-authentication?utm_source=github&utm_medium=examples&utm_campaign=examples-repo) |

## Common pitfalls

- **Special characters in the password.** `@`, `:` and `/` must be URL-encoded inside a proxy URL. [Details](https://proxies.vision/blog/proxy-password-special-characters?utm_source=github&utm_medium=examples&utm_campaign=examples-repo)
- **`https://` as proxy scheme.** The gateway speaks plain HTTP CONNECT. Use `http://` even for HTTPS sites.
- **Sticky session on a rotating port.** Session flags need port 10000 (HTTP) or 12000 (SOCKS5).
- **SOCKS5 and DNS.** Use `socks5h://` so the proxy resolves hostnames. [SOCKS5 vs HTTP](https://proxies.vision/blog/socks5-vs-http-proxy?utm_source=github&utm_medium=examples&utm_campaign=examples-repo)
- **Rotating with keep-alive.** A new exit comes with a new connection. Clients that reuse connections keep the same exit.

To check a proxy and get a plain explanation when it fails, use [proxy-probe](https://github.com/proxies-vision/proxy-probe).

More fixes: [proxy error guides](https://proxies.vision/blog?utm_source=github&utm_medium=examples&utm_campaign=examples-repo) and [help](https://proxies.vision/help?utm_source=github&utm_medium=examples&utm_campaign=examples-repo).

## License

MIT
