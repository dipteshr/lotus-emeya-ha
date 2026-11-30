from homeassistant.components.button import ButtonEntity
from .entity import EmeyaEntity

async def async_setup_entry(hass, entry, async_add_entities):
    model = hass.data["lotus_emeya"][entry.entry_id]
    async_add_entities([DemoButton(entry,model,"drive","Drive 20 miles (demo)","button")])

class DemoButton(EmeyaEntity, ButtonEntity):
    async def async_press(self):
        self.model.command(self.key)
