// Residential proxy with Go's net/http.
// PV_USER=... PV_PASS=... go run main.go
package main

import (
	"fmt"
	"io"
	"net/http"
	"net/url"
	"os"
	"time"
)

func main() {
	proxyURL := &url.URL{
		Scheme: "http", // the gateway speaks plain HTTP CONNECT, not https://
		User:   url.UserPassword(os.Getenv("PV_USER")+"-country-nl", os.Getenv("PV_PASS")),
		Host:   "via.proxies.vision:9000",
	}
	client := &http.Client{
		Transport: &http.Transport{Proxy: http.ProxyURL(proxyURL)},
		Timeout:   30 * time.Second,
	}
	resp, err := client.Get("https://ipinfo.io/json")
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	fmt.Println(string(body))
}
