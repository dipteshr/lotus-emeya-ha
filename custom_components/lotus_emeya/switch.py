from homeassistant.components.switch import SwitchEntity
from .entity import EmeyaEntity

async def async_setup_entry(hass, entry, async_add_entities):
    model = hass.data["lotus_emeya"][entry.entry_id]
    async_add_entities([DemoSwitch(entry,model,key,name,"switch") for key,name in
                        [("locked","Locked (demo)"),("climate","Climate (demo)"),("plugged","Plugged in (demo)")]])

class DemoSwitch(EmeyaEntity, SwitchEntity):
    @property
    def is_on(self):
        return self.model.get(self.key)

    async def async_turn_on(self, **kwargs):
        self.model.set(self.key,True)

    async def async_turn_off(self, **kwargs):
        self.model.set(self.key,False)
