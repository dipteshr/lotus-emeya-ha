"""Offline test of account-only API behavior."""
import asyncio
import importlib.util
from pathlib import Path
import unittest
from unittest.mock import AsyncMock
spec=importlib.util.spec_from_file_location("lotus_api",Path(__file__).resolve().parents[1]/"custom_components/lotus_emeya/api.py")
api=importlib.util.module_from_spec(spec)
spec.loader.exec_module(api)

class AccountTest(unittest.IsolatedAsyncioTestCase):
    async def test_account_without_vehicle_credentials(self):
        client=api.LotusClient(None,"example-test-token")
        client.request=AsyncMock(side_effect=[{},[]])
        self.assertEqual(await client.check_account(),[])
        self.assertEqual(client.request.await_count,2)
    async def test_vehicle_requires_material(self):
        client=api.LotusClient(None)
        with self.assertRaises(api.MaterialError):
            await client.request("GET","/test",vehicle=True)

    async def test_verified_empty_list(self):
        client=api.LotusClient(None,"example-test-token")
        client.request=AsyncMock(side_effect=[{},[]])
        self.assertEqual(await client.account_test(),0)

    async def test_verified_discovery_error(self):
        client=api.LotusClient(None,"example-test-token")
        client.request=AsyncMock(side_effect=[{},api.LotusError("No vehicle")])
        self.assertIsNone(await client.account_test())

    async def test_verified_discovery_null(self):
        client=api.LotusClient(None,"example-test-token")
        client.request=AsyncMock(side_effect=[{},None])
        self.assertIsNone(await client.account_test())

    async def test_failed_profile_not_success(self):
        client=api.LotusClient(None,"example-test-token")
        client.request=AsyncMock(side_effect=api.AuthError("Rejected"))
        with self.assertRaises(api.AuthError):
            await client.account_test()
