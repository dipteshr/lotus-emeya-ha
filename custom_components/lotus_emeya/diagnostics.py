"""No tokens, VIN, location or raw payload."""
async def async_get_config_entry_diagnostics(hass,entry):
    mode=entry.data.get("mode","demo")
    result={"mode":mode}
    if mode=="live":
        model=hass.data.get("lotus_emeya",{}).get(entry.entry_id)
        if model is not None:
            result["last_update_success"]=model.last_update_success
            result["available_metrics"]=[k for k,v in (model.data or {}).items() if v is not None]
    return result
