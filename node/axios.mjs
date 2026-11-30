// axios' own `proxy` option breaks on HTTPS targets. Use an agent and set proxy: false.
// npm i axios https-proxy-agent ; PV_USER=... PV_PASS=... node axios.mjs
import axios from "axios";
import { HttpsProxyAgent } from "https-proxy-agent";

const user = encodeURIComponent(process.env.PV_USER);
const pass = encodeURIComponent(process.env.PV_PASS);
const httpsAgent = new HttpsProxyAgent(`http://${user}:${pass}@via.proxies.vision:9000`);

const { data } = await axios.get("https://ipinfo.io/json", { httpsAgent, proxy: false });
console.log(data);
