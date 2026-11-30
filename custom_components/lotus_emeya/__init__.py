"""Local demo integration. No external communication."""
from homeassistant.helpers import entity_registry as er
from .model import DemoVehicle

DOMAIN = "lotus_emeya"
PLATFORMS = ["sensor", "number", "switch", "button"]
REMOVED_ENTITIES = {
    "sensor": ("energy", "hours", "cost", "overnight", "boost"),
    "number": ("target", "capacity", "power", "efficiency", "rate", "window"),
    "switch": ("plugged",),
    "button": ("start", "schedule", "stop", "advance"),
    "binary_sensor": ("achievable", "charging"),
}

async def async_setup_entry(hass, entry):
    hass.data.setdefault(DOMAIN, {})[entry.entry_id] = DemoVehicle()
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    # Remove obsolete entities created by v0.3.0, without touching Ohme.
    registry = er.async_get(hass)
    for platform, keys in REMOVED_ENTITIES.items():
        for key in keys:
            entity_id = registry.async_get_entity_id(
                platform, DOMAIN, f"{entry.entry_id}_{platform}_{key}"
            )
            if entity_id:
                registry.async_remove(entity_id)
    return True

async def async_unload_entry(hass, entry):
    if await hass.config_entries.async_unload_platforms(entry, PLATFORMS):
        hass.data[DOMAIN].pop(entry.entry_id)
        return True
    return False
