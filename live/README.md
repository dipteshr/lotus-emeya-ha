# Lotus Emeya Home Assistant — experimental v0.1

This local app wraps the third-party [Lotus2MQTT bridge](https://github.com/zivillian/lotus2mqtt) (AGPL-3.0), originally written for Eletre. Emeya compatibility, upstream login, Docker build and Home Assistant runtime have not been verified. Automatic token refresh is listed upstream as unfinished. The Docker image uses the upstream main tag, which is mutable. Review upstream code before granting account access. This is read-only.

## Prerequisites
Home Assistant OS or Supervised on amd64, configured MQTT integration and broker, working Lotus Cars account and vehicle, and a computer with Docker for initial configuration. Prefer a secondary account with minimum access if Lotus supports it.

## Test the bridge
In a private directory on Windows PowerShell:
```powershell
New-Item -ItemType Directory -Force lotus-setup | Out-Null
Set-Location lotus-setup
docker run --rm -it --mount "type=bind,source=$($PWD.Path),target=/config" zivillian/lotus2mqtt:main configure
docker run --rm -it --mount "type=bind,source=$($PWD.Path),target=/config" zivillian/lotus2mqtt:main run
```
Follow the upstream configure wizard; use the HA LAN IP and a dedicated MQTT login. Never expose MQTT to the internet or commit the generated lotus2mqtt.yml. In HA Settings > Devices & services > MQTT > Configure, listen to lotus/# and verify readings against the Lotus app. Stop the temporary container before running the local app.

## Install local app
Copy local_app/lotus_emeya into /addons/lotus_emeya, refresh the HA app store and install Lotus Emeya Bridge. Copy the generated lotus2mqtt.yml into its private configuration folder (typically addon_configs/local_lotus_emeya). Start and inspect logs. Enable start on boot only after verification. Reconfigure if token renewal fails; do not run two bridge instances simultaneously.

## Install sensors and dashboard
Replace all YOUR_VIN placeholders in homeassistant/packages/lotus_emeya.yaml locally, never in GitHub. Copy the package into /config/packages and enable packages if needed by merging packages: !include_dir_named packages into the existing homeassistant section. Check configuration and restart. Verify sensor IDs and units against the real car; km-to-mile conversion and charge-limit scaling need verification. One hour without an MQTT message marks the sensors unavailable, but cached or retained values may still be stale.

Create a new manual dashboard and paste homeassistant/dashboard.yaml into its raw configuration editor. Do not overwrite an existing dashboard.

Charging state, locks, climate, tyre pressures, GPS and commands are not mapped yet. Confirm payloads and car identity before connecting Ohme. Do not treat stale cloud data as a safety interlock. Do not share VIN, credentials, location or unredacted MQTT logs.

Original YAML syntax, shell syntax and dashboard entity references were checked locally; no live runtime or connectivity testing has been done.
