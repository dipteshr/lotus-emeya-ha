from datetime import timedelta
import logging
from homeassistant.exceptions import ConfigEntryAuthFailed
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed
from .api import LotusClient, LotusError, AuthError, load_material

def make_account_client(hass, token=""):
    return LotusClient(async_get_clientsession(hass),token)

async def make_client(hass, token=""):
    context,key = await hass.async_add_executor_job(load_material,hass.config.path("lotus_emeya_tls"))
    return LotusClient(async_get_clientsession(hass),token,context,key)

class LotusCoordinator(DataUpdateCoordinator):
    def __init__(self,hass,client,vin):
        super().__init__(hass,logging.getLogger(__name__),name="Lotus Emeya live",
                         update_interval=timedelta(minutes=5))
        self.client,self.vin=client,vin

    async def _async_update_data(self):
        try:
            return await self.client.telemetry(self.vin)
        except AuthError:
            raise ConfigEntryAuthFailed("Lotus session rejected") from None
        except LotusError:
            raise UpdateFailed("Lotus telemetry unavailable") from None
