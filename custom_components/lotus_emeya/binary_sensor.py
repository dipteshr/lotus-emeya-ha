from homeassistant.components.binary_sensor import BinarySensorEntity
from .entity import EmeyaEntity

async def async_setup_entry(hass, entry, async_add_entities):
    model = hass.data["lotus_emeya"][entry.entry_id]
    async_add_entities([DemoBinarySensor(entry,model,key,name,"binary_sensor") for key,name in
                        [("achievable","Target achievable"),("charging","Charging (demo)")]])

class DemoBinarySensor(EmeyaEntity, BinarySensorEntity):
    @property
    def is_on(self):
        return self.model.get(self.key)
