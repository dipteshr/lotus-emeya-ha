"""In-memory simulation."""
class DemoVehicle:
    def __init__(self):
        self.values = dict(battery=64.0,target=90.0,capacity=100.0,power=7.0,
                           efficiency=90.0,rate=8.0,window=6.0,full_range=310.0,
                           odometer=4826.0,cabin_target=21.0,locked=True,
                           climate=False,plugged=True,boost="Idle")
        self.listeners = set()

    def subscribe(self, listener):
        self.listeners.add(listener)
        return lambda: self.listeners.discard(listener)

    def set(self, key, value):
        self.values[key] = value
        if not self.values["plugged"] or self.values["battery"] >= self.values["target"]:
            self.values["boost"] = "Idle"
        for listener in tuple(self.listeners):
            listener()

    def get(self, key):
        v = self.values
        energy = max(0, v["target"] - v["battery"]) * v["capacity"] / v["efficiency"]
        hours = energy / v["power"]
        gain = v["power"] * v["window"] * v["efficiency"] / v["capacity"]
        derived = dict(range=round(v["full_range"]*v["battery"]/100,1),
                       energy=round(energy,2),hours=round(hours,2),
                       cost=round(energy*v["rate"]/100,2),
                       overnight=round(max(v["battery"],min(v["target"],v["battery"]+gain)),1),
                       achievable=hours<=v["window"],charging=v["boost"]=="Active")
        return derived[key] if key in derived else v[key]

    def command(self, key):
        v = self.values
        if key == "stop":
            self.set("boost","Idle")
        elif key in ("start","schedule") and v["plugged"] and v["battery"] < v["target"]:
            self.set("boost","Active" if key=="start" else "Scheduled")
        elif key == "advance" and v["boost"]=="Active" and v["plugged"]:
            self.set("battery",min(v["target"],v["battery"]+v["power"]*v["efficiency"]/v["capacity"]))
        elif key == "drive" and not v["plugged"]:
            use = 2000/v["full_range"]
            if v["battery"] >= use:
                self.set("battery",v["battery"]-use)
                self.set("odometer",v["odometer"]+20)
