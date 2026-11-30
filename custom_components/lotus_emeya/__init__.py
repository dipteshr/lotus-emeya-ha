"""Lotus Emeya integration."""
from homeassistant.helpers import entity_registry as er
from homeassistant.exceptions import ConfigEntryNotReady
from .model import DemoVehicle
from .coordinator import LotusCoordinator, make_client
from .api import MaterialError

DOMAIN = "lotus_emeya"
REMOVED_ENTITIES = {
    "sensor": ("energy", "hours", "cost", "overnight", "boost"),
    "number": ("target", "capacity", "power", "efficiency", "rate", "window"),
    "switch": ("plugged",),
    "button": ("start", "schedule", "stop", "advance"),
    "binary_sensor": ("achievable", "charging"),
}

def platforms(entry):
    return ["sensor"] if entry.data.get("mode") == "live" else ["sensor","number","switch","button"]

async def async_setup_entry(hass, entry):
    if entry.data.get("mode") == "live":
        try:
            client = await make_client(hass,entry.data["account_token"])
        except MaterialError:
            raise ConfigEntryNotReady("Authorized local Lotus credentials unavailable") from None
        model = LotusCoordinator(hass,client,entry.data["vin"])
        await model.async_config_entry_first_refresh()
    else:
        model = DemoVehicle()
    hass.data.setdefault(DOMAIN,{})[entry.entry_id] = model
    await hass.config_entries.async_forward_entry_setups(entry,platforms(entry))
    registry = er.async_get(hass)
    for platform,keys in REMOVED_ENTITIES.items():
        for key in keys:
            entity_id = registry.async_get_entity_id(platform,DOMAIN,f"{entry.entry_id}_{platform}_{key}")
            if entity_id:
                registry.async_remove(entity_id)
    return True

async def async_unload_entry(hass,entry):
    if await hass.config_entries.async_unload_platforms(entry,platforms(entry)):
        hass.data[DOMAIN].pop(entry.entry_id,None)
        return True
    return False
