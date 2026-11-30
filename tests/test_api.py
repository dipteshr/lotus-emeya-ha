"""Parser tests independent of Home Assistant."""
import importlib.util
from pathlib import Path
import unittest
spec=importlib.util.spec_from_file_location("lotus_api",Path(__file__).resolve().parents[1]/"custom_components/lotus_emeya/api.py")
api=importlib.util.module_from_spec(spec)
spec.loader.exec_module(api)

class TestTelemetry(unittest.TestCase):
    def test_values(self):
        result=api.parse_telemetry({"vehicleStatus":{"additionalVehicleStatus":{
            "electricVehicleStatus":{"chargeLevel":"64","distanceToEmptyOnBatteryOnly":"300"},
            "maintenanceStatus":{"odometer":"1000"}}}})
        self.assertEqual(result,{"battery":64.0,"range":186.4,"odometer":621.4})
    def test_missing(self):
        self.assertEqual(api.parse_telemetry({}),{"battery":None,"range":None,"odometer":None})
    def test_invalid(self):
        for value in (True,-1,"nan","inf",101):
            self.assertIsNone(api.metric(value,100))
    def test_zero(self):
        self.assertEqual(api.metric(0,100),0)

if __name__=="__main__":
    unittest.main()
