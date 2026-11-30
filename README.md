# Lotus Emeya for Home Assistant

**v0.3.1 — native vehicle-only demo integration, experimental.** Charging is managed separately by Ohme. No real vehicle or charger commands. Not affiliated with Lotus.

## HACS custom repository
1. Repository must be public for normal HACS installation.
2. In Home Assistant, open HACS, then the three-dot menu > Custom repositories.
3. Add `https://github.com/dipteshr/lotus-emeya-ha` with category Integration.
4. Find Lotus Emeya and download the integration. If HACS offers the default branch rather than a release, select it.
5. Restart Home Assistant.
6. Settings > Devices & services > Add integration > Lotus Emeya. Submit the demo setup form.
7. Open the created device and add its entities to a new dashboard using the UI.

## Vehicle-only scope
The nine native demo entities cover battery percentage, range, mileage, editable simulated battery/full range, cabin target, simulated lock/climate switches and a simulated journey button. Values reset on reload. All controls are local simulations.

Charging targets, scheduling, rates, cost and duration estimates, boost, plug controls and charging status have been removed from the native integration. Existing Ohme entities and automations are untouched. On upgrade from v0.3.0 the integration removes its own obsolete entity registry entries. Remove any old charging cards or automation references to those entities manually.

## Earlier prototypes (historical, not installed by HACS)
- [Standalone YAML demo](demo/README.md): archived earlier prototype containing obsolete charging features; do not install alongside the native integration.
- [Experimental Lotus2MQTT bridge](live/README.md): historical read-only prototype, not verified on Emeya; contains a charge-limit reading that is outside the current native integration scope.

## Roadmap
Native dashboard, live authentication and telemetry, GPS, tyre pressures, and verified remote vehicle controls. No duplicate charging management.

Do not commit credentials, VIN, private vehicle location, or tokens. Live mode, dashboard auto-installation, HACS runtime validation and official Lotus connectivity are not implemented or verified.
