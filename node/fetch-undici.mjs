// Node's built-in fetch ignores HTTP_PROXY. Pass an undici ProxyAgent as dispatcher.
// npm i undici ; PV_USER=... PV_PASS=... node fetch-undici.mjs
import { ProxyAgent, fetch } from "undici";

const user = process.env.PV_USER + "-country-de";
const token = "Basic " + Buffer.from(`${user}:${process.env.PV_PASS}`).toString("base64");
const dispatcher = new ProxyAgent({ uri: "http://via.proxies.vision:9000", token });

const res = await fetch("https://ipinfo.io/json", { dispatcher });
console.log(await res.json());
