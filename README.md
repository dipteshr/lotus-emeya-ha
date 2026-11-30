# Lotus Emeya for Home Assistant

**v0.3.0 — native demo integration, experimental.** No real vehicle or charger commands. Not affiliated with Lotus.

## HACS custom repository
1. Repository must be public for normal HACS installation.
2. In Home Assistant, open HACS, then the three-dot menu > Custom repositories.
3. Add `https://github.com/dipteshr/lotus-emeya-ha` with category Integration.
4. Find Lotus Emeya and download the integration. If HACS offers the default branch rather than a release, select it.
5. Restart Home Assistant.
6. Settings > Devices & services > Add integration > Lotus Emeya. Submit the demo setup form.
7. Open the created device and add its entities to a new dashboard using the UI.

The simulation exposes battery, range, mileage, charging target and estimates, simulated lock/climate/plug switches, charge/drive buttons and a target-achievable indicator. Values reset on reload. Scheduled boost is a status only; advance-hour is manual. All controls are local simulations.

## Earlier prototypes
- [Standalone YAML demo](demo/README.md): optional separate implementation; not needed for native demo. Its dashboard YAML targets its own entity IDs, not the HACS integration.
- [Experimental Lotus2MQTT bridge](live/README.md): separate read-only prototype, not verified on Emeya.

## Roadmap
Native dashboard, live authentication and telemetry, verified remote controls, Ohme integration and releases.

Do not commit credentials, VIN, private vehicle location, or tokens. Live mode, dashboard auto-installation, HACS runtime validation and official Lotus connectivity are not implemented or verified. 
