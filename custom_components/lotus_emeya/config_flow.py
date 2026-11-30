"""Set up a simulated vehicle."""
import voluptuous as vol
from homeassistant import config_entries

class LotusEmeyaConfigFlow(config_entries.ConfigFlow, domain="lotus_emeya"):
    VERSION = 1

    async def async_step_user(self, user_input=None):
        await self.async_set_unique_id("lotus_emeya_demo")
        self._abort_if_unique_id_configured()
        if user_input is not None:
            return self.async_create_entry(title="Lotus Emeya Demo", data={})
        return self.async_show_form(step_id="user", data_schema=vol.Schema({}))
