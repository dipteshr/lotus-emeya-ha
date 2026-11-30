"""In-memory vehicle simulation. Charging is handled separately."""
class DemoVehicle:
    def __init__(self):
        self.values = dict(battery=64.0, full_range=310.0, odometer=4826.0,
                           cabin_target=21.0, locked=True, climate=False)
        self.listeners = set()

    def subscribe(self, listener):
        self.listeners.add(listener)
        return lambda: self.listeners.discard(listener)

    def set(self, key, value):
        self.values[key] = value
        for listener in tuple(self.listeners):
            listener()

    def get(self, key):
        v = self.values
        if key == "range":
            return round(v["full_range"] * v["battery"] / 100, 1)
        return v[key]

    def command(self, key):
        if key == "drive":
            v = self.values
            use = 2000 / v["full_range"]
            if v["battery"] >= use:
                self.set("battery", v["battery"] - use)
                self.set("odometer", v["odometer"] + 20)
