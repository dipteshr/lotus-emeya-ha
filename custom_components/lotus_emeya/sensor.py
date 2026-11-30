from homeassistant.components.sensor import SensorEntity
from .entity import EmeyaEntity

SPECS = [
    ("battery","Battery","%","battery"),("range","Remaining range","mi","distance"),
    ("odometer","Odometer","mi","distance"),("energy","Energy required","kWh","energy"),
    ("hours","Charge time","h","duration"),("cost","Charge cost","GBP","monetary"),
    ("overnight","Overnight battery","%",None),("boost","Boost status",None,None),
]

async def async_setup_entry(hass, entry, async_add_entities):
    model = hass.data["lotus_emeya"][entry.entry_id]
    async_add_entities([DemoSensor(entry,model,*spec) for spec in SPECS])

class DemoSensor(EmeyaEntity, SensorEntity):
    def __init__(self, entry, model, key, name, unit, device_class):
        super().__init__(entry,model,key,name,"sensor")
        self._attr_native_unit_of_measurement = unit
        self._attr_device_class = device_class

    @property
    def native_value(self):
        return self.model.get(self.key)
