import ast
import builtins
import importlib
import io
import json
import sys
import types
import unittest
from pathlib import Path
from unittest.mock import patch

from tools import stc_usb_enumerate
from tools.stc_usb_enumerate import (
    PRODUCT_ID,
    VENDOR_ID,
    enumerate_matching_devices,
    main,
)


class EnumerateMatchingDevicesTests(unittest.TestCase):
    def test_returns_json_serializable_metadata_for_the_target_ids(self):
        record = {
            "path": b"/dev/example-hid",
            "vendor_id": VENDOR_ID,
            "product_id": PRODUCT_ID,
            "serial_number": "",
            "release_number": 0x0100,
            "manufacturer_string": "STC",
            "product_string": "USB-ISP",
            "usage_page": 0x000C,
            "usage": 0x0001,
            "interface_number": 0,
            "bus_type": 1,
        }
        calls = []

        def enumerate_devices(vendor_id, product_id):
            calls.append((vendor_id, product_id))
            return [record, {**record, "vendor_id": 0x1234}]

        devices = enumerate_matching_devices(enumerate_devices)

        self.assertEqual(calls, [(0x34BF, 0x1001)])
        self.assertEqual(len(devices), 1)
        self.assertEqual(devices[0]["path"], "/dev/example-hid")
        self.assertEqual(devices[0]["product_string"], "USB-ISP")
        self.assertEqual(set(devices[0]), set(stc_usb_enumerate.METADATA_FIELDS))
        self.assertEqual(json.loads(json.dumps(devices)), devices)

    def test_no_matches_emits_an_empty_json_array_and_a_limited_warning(self):
        stdout = io.StringIO()
        stderr = io.StringIO()

        result = main(lambda vendor_id, product_id: [], stdout=stdout, stderr=stderr)

        self.assertEqual(result, 0)
        self.assertEqual(json.loads(stdout.getvalue()), [])
        self.assertIn("does not prove the device is absent or unsupported", stderr.getvalue())

    def test_enumeration_errors_fail_without_printing_partial_json(self):
        stdout = io.StringIO()
        stderr = io.StringIO()

        def fail_enumeration(vendor_id, product_id):
            raise OSError("enumeration unavailable")

        result = main(fail_enumeration, stdout=stdout, stderr=stderr)

        self.assertEqual(result, 1)
        self.assertEqual(stdout.getvalue(), "")
        self.assertIn("HID enumeration failed: enumeration unavailable", stderr.getvalue())

    def test_missing_hidapi_reports_the_uv_invocation(self):
        original_import = builtins.__import__
        stdout = io.StringIO()
        stderr = io.StringIO()

        def import_without_hid(name, *args, **kwargs):
            if name == "hid":
                raise ImportError("hidapi is unavailable")
            return original_import(name, *args, **kwargs)

        with patch.object(builtins, "__import__", side_effect=import_without_hid):
            result = main(stdout=stdout, stderr=stderr)

        self.assertEqual(result, 1)
        self.assertEqual(stdout.getvalue(), "")
        self.assertIn("uv run --python 3.14 tools/stc_usb_enumerate.py", stderr.getvalue())

    def test_import_does_not_import_hidapi(self):
        original_import = builtins.__import__

        def forbid_hid_import(name, *args, **kwargs):
            if name == "hid":
                raise AssertionError("module import attempted to load hidapi")
            return original_import(name, *args, **kwargs)

        with patch.object(builtins, "__import__", side_effect=forbid_hid_import):
            importlib.reload(stc_usb_enumerate)

    def test_enumeration_never_uses_device_or_report_operations(self):
        record = {
            "path": b"/dev/example-hid",
            "vendor_id": VENDOR_ID,
            "product_id": PRODUCT_ID,
        }

        class FakeHid(types.ModuleType):
            def __init__(self):
                super().__init__("hid")

            def enumerate(self, vendor_id, product_id):
                self.requested_ids = (vendor_id, product_id)
                return [record]

            def __getattr__(self, name):
                raise AssertionError(f"unexpected hidapi operation: {name}")

        fake_hid = FakeHid()
        stdout = io.StringIO()
        stderr = io.StringIO()

        with patch.dict(sys.modules, {"hid": fake_hid}):
            result = main(stdout=stdout, stderr=stderr)

        self.assertEqual(result, 0)
        self.assertEqual(fake_hid.requested_ids, (VENDOR_ID, PRODUCT_ID))
        self.assertEqual(json.loads(stdout.getvalue())[0]["path"], "/dev/example-hid")
        self.assertEqual(stderr.getvalue(), "")

    def test_source_has_no_device_or_report_operation_calls(self):
        source_path = Path(stc_usb_enumerate.__file__)
        syntax_tree = ast.parse(source_path.read_text(encoding="utf-8"))
        forbidden_calls = {
            "device",
            "open",
            "open_path",
            "read",
            "write",
            "send_feature_report",
            "get_feature_report",
            "get_input_report",
            "get_report_descriptor",
        }

        calls = [
            node.func.attr
            for node in ast.walk(syntax_tree)
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
        ]

        self.assertTrue(forbidden_calls.isdisjoint(calls))


if __name__ == "__main__":
    unittest.main()
