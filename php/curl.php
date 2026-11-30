<?php
// Residential proxy with PHP cURL.
// PV_USER=... PV_PASS=... php curl.php
$ch = curl_init('https://ipinfo.io/json');
curl_setopt_array($ch, [
    CURLOPT_PROXY => 'http://via.proxies.vision:9000',
    CURLOPT_PROXYUSERPWD => getenv('PV_USER') . '-country-es:' . getenv('PV_PASS'),
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_TIMEOUT => 30,
]);
$body = curl_exec($ch);
if ($body === false) {
    fwrite(STDERR, curl_error($ch) . PHP_EOL);
    exit(1);
}
echo $body . PHP_EOL;
