# Lotus Emeya for Home Assistant

Version 0.2 — demo-first development.

- [Demo dashboard and simulation](demo/README.md): no car, Lotus account, MQTT or HACS required.
- [Experimental live bridge](live/README.md): read-only Lotus2MQTT prototype, not validated on Emeya.

The demo and live bridge use separate entity IDs. Never put Lotus credentials, VIN, MQTT credentials, tokens or configuration containing secrets into GitHub. The demo never sends commands to a vehicle or charger.

## Roadmap
1. Test the demo in Home Assistant.
2. On delivery, register the Emeya in Lotus Cars and verify live telemetry and authentication.
3. Map live sensors and verify units and freshness.
4. Validate supported vehicle controls individually.
5. Integrate Ohme charging, target calculation, overnight scheduling and notifications.
6. Evaluate HACS packaging and releases.

Live features and HACS support are not yet implemented or verified.
