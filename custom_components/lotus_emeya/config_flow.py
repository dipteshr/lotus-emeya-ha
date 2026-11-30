"""Demo and authorized live session setup."""
import json
import voluptuous as vol
from homeassistant import config_entries
from homeassistant.helpers.selector import TextSelector, TextSelectorConfig, TextSelectorType
from .api import LotusError, AuthError, MaterialError
from .coordinator import make_client, make_account_client

def token_schema():
    return vol.Schema({vol.Required("account_token"):TextSelector(TextSelectorConfig(type=TextSelectorType.PASSWORD))})

def error_key(exc):
    if isinstance(exc,MaterialError):
        return "missing_material"
    if isinstance(exc,AuthError):
        return "invalid_auth"
    return "cannot_connect"

class LotusEmeyaConfigFlow(config_entries.ConfigFlow,domain="lotus_emeya"):
    VERSION=1

    async def async_step_user(self,user_input=None):
        if user_input is not None:
            self._mode=user_input["mode"]
            if self._mode == "account":
                return await self.async_step_email()
            if self._mode == "live":
                return await self.async_step_method()
            await self.async_set_unique_id("lotus_emeya_demo")
            self._abort_if_unique_id_configured()
            return self.async_create_entry(title="Lotus Emeya Demo",data={"mode":"demo"})
        return self.async_show_form(step_id="user",data_schema=vol.Schema({
            vol.Required("mode",default="demo"):vol.In({"demo":"Demo","account":"Test Lotus account (email code)","live":"Live (experimental)"})}))

    async def async_step_method(self,user_input=None):
        if user_input is not None:
            return await (self.async_step_token() if user_input["method"]=="token" else self.async_step_email())
        return self.async_show_form(step_id="method",data_schema=vol.Schema({
            vol.Required("method",default="token"):vol.In({"token":"Authorized session token","email":"Email code (manual CAPTCHA result)"})}))

    async def async_step_token(self,user_input=None):
        errors={}
        if user_input is not None:
            try:
                self._client=await make_client(self.hass,user_input["account_token"].strip())
                self._cars=await self._client.cars()
                if self._cars:
                    return await self.async_step_vehicle()
                errors["base"]="no_vehicles"
            except LotusError as exc:
                errors["base"]=error_key(exc)
        return self.async_show_form(step_id="token",data_schema=token_schema(),errors=errors)

    async def async_step_email(self,user_input=None):
        errors={}
        if user_input is not None:
            try:
                challenge=json.loads(user_input["captcha_result"])
                keys=("lot_number","captcha_output","pass_token","gen_time")
                if not isinstance(challenge,dict) or not all(isinstance(challenge.get(k),str) and challenge[k] for k in keys):
                    raise ValueError()
                self._client=(make_account_client(self.hass) if self._mode=="account"
                              else await make_client(self.hass))
                self._email=user_input["email"]
                self._country=user_input["country"]
                self._area=user_input["area"]
                await self._client.send_code(self._email,challenge)
                return await self.async_step_code()
            except (ValueError,TypeError):
                errors["base"]="invalid_captcha"
            except LotusError as exc:
                errors["base"]=error_key(exc)
        return self.async_show_form(step_id="email",data_schema=vol.Schema({
            vol.Required("email"):str,vol.Required("country",default="GB"):str,
            vol.Required("area",default="44"):str,vol.Required("captcha_result"):TextSelector(
                TextSelectorConfig(type=TextSelectorType.PASSWORD))}),errors=errors)

    async def async_step_code(self,user_input=None):
        errors={}
        if user_input is not None:
            try:
                await self._client.login(self._email,user_input["code"].strip(),self._country,self._area)
                if self._mode=="account":
                    try:
                        count=await self._client.account_test()
                        if count is None:
                            return self.async_abort(reason="account_verified_discovery_unavailable")
                        if count == 0:
                            return self.async_abort(reason="account_verified_no_vehicles")
                        return self.async_abort(reason="account_test_success",description_placeholders={"count":str(count)})
                    finally:
                        self._client.token=""
                self._cars=await self._client.cars()
                if self._cars:
                    return await self.async_step_vehicle()
                errors["base"]="no_vehicles"
            except LotusError as exc:
                errors["base"]=error_key(exc)
        return self.async_show_form(step_id="code",data_schema=vol.Schema({
            vol.Required("code"):TextSelector(TextSelectorConfig(type=TextSelectorType.PASSWORD))}),errors=errors)

    async def async_step_vehicle(self,user_input=None):
        errors={}
        if user_input is not None:
            vin=user_input["vin"]
            if vin not in self._cars:
                errors["base"]="no_vehicles"
            else:
                await self.async_set_unique_id("lotus_emeya_"+vin)
                self._abort_if_unique_id_configured()
                try:
                    await self._client.telemetry(vin)
                    return self.async_create_entry(title="Lotus Emeya Live",
                        data={"mode":"live","vin":vin,"account_token":self._client.token})
                except LotusError as exc:
                    errors["base"]=error_key(exc)
        return self.async_show_form(step_id="vehicle",data_schema=vol.Schema({
            vol.Required("vin"):vol.In(self._cars)}),errors=errors)

    async def async_step_reauth(self,entry_data):
        return await self.async_step_reauth_confirm()

    async def async_step_reauth_confirm(self,user_input=None):
        errors={}
        entry=self._get_reauth_entry()
        if user_input is not None:
            try:
                token=user_input["account_token"].strip()
                client=await make_client(self.hass,token)
                if entry.data["vin"] not in await client.cars():
                    errors["base"]="no_vehicles"
                else:
                    await client.telemetry(entry.data["vin"])
                    return self.async_update_reload_and_abort(entry,data_updates={"account_token":token})
            except LotusError as exc:
                errors["base"]=error_key(exc)
        return self.async_show_form(step_id="reauth_confirm",data_schema=token_schema(),errors=errors)
