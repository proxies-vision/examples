// Chrome does not take credentials in --proxy-server; authenticate per page instead.
// npm i puppeteer ; PV_USER=... PV_PASS=... node puppeteer.mjs
import puppeteer from "puppeteer";

const browser = await puppeteer.launch({ args: ["--proxy-server=http://via.proxies.vision:10000"] });
const page = await browser.newPage();
await page.authenticate({
  username: process.env.PV_USER + "-country-us-session-pp1-lifetime-10", // sticky: one exit per page load
  password: process.env.PV_PASS,
});
await page.goto("https://ipinfo.io/json");
console.log(await page.evaluate(() => document.body.innerText));
await browser.close();
