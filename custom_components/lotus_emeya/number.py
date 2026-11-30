from homeassistant.components.number import NumberEntity
from .entity import EmeyaEntity

SPECS = [
    ("battery","Set battery",0,100,1,"%"),("target","Charge target",0,100,1,"%"),
    ("capacity","Usable battery capacity",50,150,1,"kWh"),
    ("power","Charger power",1,22,0.1,"kW"),("efficiency","Charging efficiency",50,100,1,"%"),
    ("rate","Electricity rate",0,100,0.1,"p/kWh"),("window","Overnight window",1,12,0.5,"h"),
    ("full_range","Full battery range",100,500,1,"mi"),("cabin_target","Cabin target",16,30,0.5,"°C"),
]

async def async_setup_entry(hass, entry, async_add_entities):
    model = hass.data["lotus_emeya"][entry.entry_id]
    async_add_entities([DemoNumber(entry,model,*spec) for spec in SPECS])

class DemoNumber(EmeyaEntity, NumberEntity):
    def __init__(self, entry, model, key, name, low, high, step, unit):
        super().__init__(entry,model,key,name,"number")
        self._attr_native_min_value = low
        self._attr_native_max_value = high
        self._attr_native_step = step
        self._attr_native_unit_of_measurement = unit

    @property
    def native_value(self):
        return self.model.get(self.key)

    async def async_set_native_value(self,value):
        self.model.set(self.key,value)
