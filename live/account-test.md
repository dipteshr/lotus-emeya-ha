# Lotus account authentication test (v0.4.2)

This is a one-time test in the integration configuration flow. No car, mutual TLS client certificate, signing key or MQTT is required. The account API is distinct from the vehicle API.

1. Update the integration through HACS and restart Home Assistant.
2. Settings > Devices & services > Add integration > Lotus Emeya.
3. Select **Test Lotus account (email code)**.
4. Complete a legitimate CAPTCHA challenge. The reference [Lotus2MQTT browser helper](https://zivillian.github.io/lotus2mqtt/) is documented in its [source](https://github.com/zivillian/lotus2mqtt/blob/gh-pages/index.html). It is third-party, not operated by Lotus or this project. Its current availability and challenge acceptance have not been verified. Review it before use. It should only display the challenge and provide a copy-result button; never enter your email, password, session token or verification code there.
5. Copy the completed CAPTCHA result JSON into the Home Assistant form, enter your Lotus account email, leave country GB and calling code 44 for a UK account, and submit.
6. If the Lotus endpoint accepts the challenge, enter the emailed one-time code in Home Assistant only.
7. The flow checks account info and vehicle discovery. If the account profile is verified, the flow reports a linked vehicle count (including zero) or states that discovery returned no usable list. A discovery failure is not counted as zero or treated as a failed account login. The result closes the configuration flow without creating an entry or saving the token; Home Assistant may label the dialog as aborted even when the test succeeded.

If the CAPTCHA helper is unavailable, the challenge is rejected, the code does not arrive or the region is rejected, stop and report only the stage and redacted error message. Do not repeatedly request verification codes or share the CAPTCHA, OTP, token or VIN. A successful account test does not validate the separate vehicle API. The current unofficial endpoints and UK settings are experimental and untested against an actual account.
