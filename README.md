# Lotus Emeya for Home Assistant

**v0.4.0 — demo and experimental direct EU/UK API connection.** No live commands or charging management. Not affiliated with Lotus.

## Install
Add https://github.com/dipteshr/lotus-emeya-ha as an Integration in HACS > Custom repositories, download the default branch if no release exists, restart Home Assistant, then Settings > Devices & services > Add integration > Lotus Emeya.

Choose Demo or Live (experimental). Existing demo entries remain working. Live entries create a separate device with battery, remaining range and mileage sensors. No MQTT or Docker is required by the native mode.

**Live is not turnkey**: read [direct API requirements](live/direct-api.md) before selecting it. Authorized client certificate, private key, signing key and an authenticated account session or legitimate CAPTCHA result are required; no such credentials are supplied. No actual Emeya has been tested.

Historical [YAML demo](demo/README.md) and [external MQTT bridge](live/README.md) remain separate and are not installed by HACS. Ohme is untouched.
