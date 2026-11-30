from homeassistant.components.sensor import SensorEntity
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.update_coordinator import CoordinatorEntity
from .entity import EmeyaEntity

SPECS=[("battery","Battery","%","battery"),("range","Remaining range","mi","distance"),
       ("odometer","Odometer","mi","distance")]

async def async_setup_entry(hass,entry,async_add_entities):
    model=hass.data["lotus_emeya"][entry.entry_id]
    cls=LiveSensor if entry.data.get("mode")=="live" else DemoSensor
    async_add_entities([cls(entry,model,*spec) for spec in SPECS])

class DemoSensor(EmeyaEntity,SensorEntity):
    def __init__(self,entry,model,key,name,unit,device_class):
        super().__init__(entry,model,key,name,"sensor")
        self._attr_native_unit_of_measurement=unit
        self._attr_device_class=device_class
    @property
    def native_value(self):
        return self.model.get(self.key)

class LiveSensor(CoordinatorEntity,SensorEntity):
    _attr_has_entity_name=True
    def __init__(self,entry,model,key,name,unit,device_class):
        super().__init__(model)
        self.key=key
        self._attr_name=name
        self._attr_unique_id=f"{entry.entry_id}_sensor_{key}"
        self._attr_native_unit_of_measurement=unit
        self._attr_device_class=device_class
        self._attr_device_info=DeviceInfo(identifiers={("lotus_emeya",entry.entry_id)},
            name="Lotus Emeya Live",manufacturer="Lotus",model="Emeya")
    @property
    def native_value(self):
        return (self.coordinator.data or {}).get(self.key)
    @property
    def available(self):
        return super().available and self.native_value is not None
