"""Common demo entity."""
from homeassistant.helpers.entity import Entity
from homeassistant.helpers.device_registry import DeviceInfo

class EmeyaEntity(Entity):
    _attr_has_entity_name = True
    _attr_should_poll = False

    def __init__(self, entry, model, key, name, platform):
        self.model = model
        self.key = key
        self._attr_name = name
        self._attr_unique_id = f"{entry.entry_id}_{platform}_{key}"
        self._attr_device_info = DeviceInfo(identifiers={("lotus_emeya",entry.entry_id)},
            name="Lotus Emeya Demo", manufacturer="Lotus", model="Emeya (simulation)")

    async def async_added_to_hass(self):
        await super().async_added_to_hass()
        self.async_on_remove(self.model.subscribe(self.async_write_ha_state))
