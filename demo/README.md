# Lotus Emeya for Home Assistant — v0.2 DEMO

A standalone, built-in Home Assistant dashboard with local simulation helpers. No HACS, Lotus account, MQTT, external integration, or real Ohme commands are required. This is not a working Lotus cloud integration. The previous v0.1 bridge is separate and remains experimental.

## Installation
1. Copy `lotus_emeya_demo.yaml` to `/config/packages/lotus_emeya_demo.yaml` (create the packages directory if needed).
2. If packages are not already enabled, merge `packages: !include_dir_named packages` into your existing `homeassistant:` section of `/config/configuration.yaml`. Do not create a duplicate `homeassistant:` section.
3. In Developer tools > YAML, check configuration; restart Home Assistant if the check passes.
4. In Settings > Dashboards, create a new manual dashboard. Open it, enable editing, open the Raw configuration editor, and replace the NEW dashboard's content with `dashboard.yaml`. Do not overwrite an existing dashboard.
5. If a sensor receives a different entity ID because of a collision, update its references in both YAML files. Everything uses the `emeya_demo` prefix and is separate from the live bridge.

## Try it
- Starts at 64% and a 90% target. Default estimates assume 100 kWh usable capacity, 7 kW wall power, 90% efficiency, 8p/kWh and 6 hours; these are editable illustrative values, not verified vehicle specs or tariff.
- Tap the lock, climate and plug tiles to toggle their simulated status. These are NOT actual vehicle commands.
- Schedule boost sets a simulated status only. It does not start at a particular clock time. Tap Start now with the plug connected; tap Advance 1 hour to simulate a charge increment. Stop/cancel resets the simulated boost. Reaching target or unplugging stops the simulated charging. Unplug before simulating a 20-mile journey.
- Estimates assume constant charging power, efficiency and tariff, and do not include standing charges, thermal management, charge taper, or interruptions. Charging increments are rounded to whole percentage points. Inputs reset to their initial values when Home Assistant restarts.
- There is no timed simulated charging or live schedule execution. The 6-hour window is a planning input only.

## After delivery
Register and confirm the Emeya in the official Lotus Cars app. Verify the experimental Lotus2MQTT bridge against the actual account and payloads, including authentication longevity, units and update cadence. Map real telemetry separately, then switch the dashboard to real entities. Validate each actual vehicle command individually, require explicit confirmations where appropriate, and verify returned vehicle status. Only integrate the existing Ohme automation after confirming actual entity IDs, car identity and the relevant charger state. Keep manual fallback; stale cloud SOC is not a safety interlock. Do not share credentials or unredacted location or VIN in chat.

## Validation
YAML parsing and entity references were checked locally for the original demo. Home Assistant runtime and actual Lotus/Ohme connectivity are not available here; use HA's configuration check before restarting.
