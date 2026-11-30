"""Local demo integration. No external communication."""
from .model import DemoVehicle

DOMAIN = "lotus_emeya"
PLATFORMS = ["sensor", "number", "switch", "button", "binary_sensor"]

async def async_setup_entry(hass, entry):
    hass.data.setdefault(DOMAIN, {})[entry.entry_id] = DemoVehicle()
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True

async def async_unload_entry(hass, entry):
    if await hass.config_entries.async_unload_platforms(entry, PLATFORMS):
        hass.data[DOMAIN].pop(entry.entry_id)
        return True
    return False
