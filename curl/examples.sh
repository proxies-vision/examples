#!/usr/bin/env bash
# Residential proxy examples with curl.
# export PV_USER=your-username PV_PASS=your-password
set -euo pipefail
: "${PV_USER:?set PV_USER}" "${PV_PASS:?set PV_PASS}"
HOST=via.proxies.vision

echo "Rotating exit, any country (new IP per connection):"
curl -s -x "http://$HOST:9000" --proxy-user "$PV_USER:$PV_PASS" https://ipinfo.io/json; echo

echo "Exit in Germany:"
curl -s -x "http://$HOST:9000" --proxy-user "$PV_USER-country-de:$PV_PASS" https://ipinfo.io/json; echo

echo "Sticky session, same exit for 30 minutes (sticky port 10000):"
curl -s -x "http://$HOST:10000" --proxy-user "$PV_USER-country-us-session-job1-lifetime-30:$PV_PASS" https://ipinfo.io/json; echo

echo "SOCKS5, DNS resolved by the proxy (socks5h):"
curl -s -x "socks5h://$HOST:11000" --proxy-user "$PV_USER:$PV_PASS" https://ipinfo.io/json; echo
