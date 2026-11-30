"""Experimental read-only EU API. Protocol reference: zivillian/lotus2mqtt.
Only locally supplied, authorized client credentials are supported.
"""
import asyncio
import base64
import hashlib
import hmac
import json
import math
import ssl
import time
from pathlib import Path
from urllib.parse import quote, urlencode
from uuid import uuid4
import aiohttp

ACCOUNT = "https://access-app-global.lotuscars.link"
VEHICLE = "https://apis-l.ecloudeu.com"

class LotusError(Exception):
    pass

class AuthError(LotusError):
    pass

class MaterialError(LotusError):
    pass

def load_material(folder):
    folder = Path(folder)
    try:
        context = ssl.create_default_context()
        ca = folder / "ca.pem"
        if ca.exists():
            context.load_verify_locations(cafile=str(ca))
        context.load_cert_chain(str(folder / "client.pem"), str(folder / "client.key"))
        key = (folder / "signing.key").read_bytes().strip()
        if not key:
            raise ValueError()
    except (OSError, ssl.SSLError, ValueError):
        raise MaterialError("Local authorized credentials missing or invalid") from None
    return context, key

def metric(value, maximum=None):
    if isinstance(value, bool):
        return None
    try:
        n = float(value)
    except (TypeError, ValueError, OverflowError):
        return None
    return n if math.isfinite(n) and n >= 0 and (maximum is None or n <= maximum) else None

def parse_telemetry(data):
    def obj(value):
        return value if isinstance(value, dict) else {}
    extra = obj(obj(obj(data).get("vehicleStatus")).get("additionalVehicleStatus"))
    ev = obj(extra.get("electricVehicleStatus"))
    maint = obj(extra.get("maintenanceStatus"))
    distance = metric(ev.get("distanceToEmptyOnBatteryOnly"))
    odometer = metric(maint.get("odometer"))
    return {"battery": metric(ev.get("chargeLevel"), 100),
            "range": round(distance * 0.621371, 1) if distance is not None else None,
            "odometer": round(odometer * 0.621371, 1) if odometer is not None else None}

class LotusClient:
    def __init__(self, session, token="", context=None, key=None):
        self.session, self.token, self.context, self.key = session, token, context, key
        self.access_token = self.user_id = None
        self.expires = 0
        self.lock = asyncio.Lock()

    async def request(self, method, path, *, vehicle=False, params=None, payload=None, anonymous=False):
        query = urlencode(sorted((params or {}).items()), quote_via=quote, safe="~")
        body = json.dumps(payload, separators=(",", ":")).encode() if payload is not None else b""
        url = (VEHICLE if vehicle else ACCOUNT) + path + ("?" + query if query else "")
        headers = {"Content-Type": "application/json"} if payload is not None else {}
        if vehicle:
            if self.context is None or not self.key:
                raise MaterialError("Authorized vehicle API credentials required")
            nonce, timestamp = str(uuid4()), str(time.time_ns() // 1000000)
            accept = "application/json;responseformat=3"
            checksum = base64.b64encode(hashlib.md5(body, usedforsecurity=False).digest()).decode()
            canonical = "\n".join((accept, "x-api-signature-nonce:"+nonce,
                "x-api-signature-version:1.0", "", query, checksum, timestamp, method, path))
            signature = base64.b64encode(hmac.new(self.key, canonical.encode(), hashlib.sha1).digest()).decode()
            headers.update({"Accept":accept, "x-api-signature-nonce":nonce,
                "x-api-signature-version":"1.0", "x-signature":signature, "x-timestamp":timestamp,
                "x-app-id":"com.geely.lotusInternational", "x-operator-code":"LOTUS"})
            if self.access_token:
                headers["Authorization"] = self.access_token
        elif not anonymous:
            headers["token"] = self.token
        try:
            async with self.session.request(method, url, headers=headers,
                    data=body if payload is not None else None,
                    ssl=self.context if vehicle else True,
                    timeout=aiohttp.ClientTimeout(total=25), allow_redirects=False) as response:
                if response.status in (401, 403):
                    raise AuthError("Session rejected")
                if response.status != 200:
                    raise LotusError("Unexpected HTTP response")
                result = await response.json(content_type=None)
        except (aiohttp.ClientError, asyncio.TimeoutError, ValueError):
            raise LotusError("Lotus connection failed") from None
        if not isinstance(result, dict):
            raise LotusError("Unexpected response")
        if result.get("success") is not True:
            if str(result.get("code")) == "1402":
                raise AuthError("Session rejected")
            raise LotusError("Lotus rejected request")
        return result.get("data")

    async def send_code(self, email, challenge):
        fields = {dest: challenge[src] for src,dest in (
            ("lot_number","lotNumber"),("captcha_output","captchaOutput"),
            ("pass_token","passToken"),("gen_time","genTime"))}
        await self.request("POST", "/cidpsso/captcha/v3/getCaptcha", anonymous=True,
            payload=dict(fields,email=email,captchaType="2",captchaScene="101",platform="web-login"))

    async def login(self, email, code, country, area):
        data = await self.request("POST", "/cidpsso/user/v3/login", anonymous=True,
            payload={"registerSource":"102","mobileAreaCode":area,"code":code,
                "loginType":"3","countryCode":country,"accountType":"2","account":email})
        if not isinstance(data, dict) or not isinstance(data.get("token"), str):
            raise AuthError("No account session")
        self.token = data["token"]
        return self.token

    async def verify_account(self):
        await self.request("GET", "/cidpsso/user/v3/info")

    async def check_account(self):
        await self.verify_account()
        return await self.cars()

    async def account_test(self):
        """Separate verified account access from optional vehicle discovery."""
        await self.verify_account()
        try:
            return len(set(await self.cars()))
        except LotusError:
            # The profile endpoint succeeded. Do not infer zero vehicles
            # from an error or an unexpected discovery response.
            return None

    async def cars(self):
        data = await self.request("GET", "/cidpcar/vehicleOwner/v3/controlCars")
        if not isinstance(data, list):
            raise LotusError("Invalid vehicle list")
        return [x["vin"] for x in data if isinstance(x,dict) and isinstance(x.get("vin"),str)
                and len(x["vin"]) == 17 and x["vin"].isascii() and x["vin"].isalnum()]

    async def exchange(self):
        self.access_token = self.user_id = None
        state = str(uuid4())
        data = await self.request("POST", "/cidpsso/oauth2/v1/getCode", payload={"state":state})
        if not isinstance(data,dict) or not data.get("accessCode"):
            raise AuthError("Authorization code missing")
        if data.get("state") is not None and data["state"] != state:
            raise AuthError("Authorization state mismatch")
        result = await self.request("POST", "/auth/account/session/secure", vehicle=True,
            params={"identity_type":"lotus"}, payload={"authCode":data["accessCode"]})
        if not isinstance(result,dict) or not result.get("accessToken") or not result.get("userId"):
            raise AuthError("Vehicle session missing")
        self.access_token = result["accessToken"]
        self.user_id = str(result["userId"])
        # Expiry units unverified; conservative re-exchange and one retry on rejection.
        self.expires = time.monotonic() + 3600

    async def telemetry(self, vin):
        async with self.lock:
            if not self.access_token or time.monotonic() >= self.expires:
                await self.exchange()
            for attempt in range(2):
                try:
                    data = await self.request("GET", "/remote-control/vehicle/status/"+quote(vin,safe=""),
                        vehicle=True, params={"userId":self.user_id,"latest":"true"})
                    values = parse_telemetry(data)
                    if all(v is None for v in values.values()):
                        raise LotusError("No recognized telemetry")
                    return values
                except AuthError:
                    if attempt:
                        raise
                    await self.exchange()
