# Experimental direct API mode

Protocol reference: [Lotus2MQTT](https://github.com/zivillian/lotus2mqtt). The earlier community client uses EU service endpoints, email verification with CAPTCHA, mutual TLS and request signatures. This project does not distribute its embedded client private key or signing credential, bypass CAPTCHA, or disable server certificate verification.

## Prerequisites
- Vehicle linked to the official Lotus Cars account.
- Independently obtained, authorized API client materials, stored ONLY on Home Assistant:
  - /config/lotus_emeya_tls/client.pem
  - /config/lotus_emeya_tls/client.key
  - /config/lotus_emeya_tls/signing.key (raw signing key text)
  - /config/lotus_emeya_tls/ca.pem (optional authorized CA if needed)
- An authorized Lotus account session token, or a legitimate completed CAPTCHA result JSON and email verification code.

There is no known supported public Lotus API credential provisioning process established by this project. If these materials cannot be obtained through an authorized channel, direct mode is blocked. Do not extract keys from the mobile app, copy leaked keys, or disable TLS verification. The email flow does not render or obtain CAPTCHA results itself; UK country/area defaults are inferred from the older German client, not verified. Token reauthentication requires a new authorized token. Config entry data is stored locally by Home Assistant; protect backups and do not post tokens or VINs.

## Setup
Install through HACS, add a new Lotus Emeya integration, select Live and choose an authentication method. Choose the linked vehicle. The flow validates a telemetry request before saving the entry. Five-minute polling re-exchanges the vehicle session hourly or once on explicit rejection. Account-session renewal is manual. Failures mark live readings unavailable; missing values are not fabricated. Cloud readings may be cached. Distance inputs are assumed km and converted to miles; verify against car. The integration does not distinguish Eletre from Emeya in the linked vehicle list.

## Validation
No actual Lotus account, authorized credentials, Emeya or HA runtime was available for validation. Live commands, automatic CAPTCHA, refresh-token grant, GPS, tyre pressures, automatic dashboard and charging integration are not implemented. Keep demo mode until a real vehicle can be tested. Historical MQTT bridge is an alternative experiment only; review its security and compatibility before using it.
