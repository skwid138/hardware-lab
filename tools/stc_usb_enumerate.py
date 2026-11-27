#!/usr/bin/env python3
# /// script
# requires-python = ">=3.14"
# dependencies = ["hidapi==0.15.0"]
# ///
"""List metadata for HID interfaces matching the STC USB-ISP identifiers."""

import json
import os
import sys

VENDOR_ID = 0x34BF
PRODUCT_ID = 0x1001

METADATA_FIELDS = (
    "path",
    "vendor_id",
    "product_id",
    "serial_number",
    "release_number",
    "manufacturer_string",
    "product_string",
    "usage_page",
    "usage",
    "interface_number",
    "bus_type",
)


def _json_metadata(record):
    metadata = {field: record.get(field) for field in METADATA_FIELDS}
    if isinstance(metadata["path"], bytes):
        metadata["path"] = os.fsdecode(metadata["path"])
    return metadata


def enumerate_matching_devices(enumerator=None):
    """Return metadata for matching interfaces, without opening any device."""
    if enumerator is None:
        try:
            import hid
        except ImportError as exc:
            raise RuntimeError(
                "hidapi is required; run `uv run --python 3.14 "
                "tools/stc_usb_enumerate.py` to resolve its pinned dependency"
            ) from exc
        enumerator = hid.enumerate

    records = enumerator(VENDOR_ID, PRODUCT_ID)
    return [
        _json_metadata(record)
        for record in records
        if record.get("vendor_id") == VENDOR_ID
        and record.get("product_id") == PRODUCT_ID
    ]


def main(enumerator=None, *, stdout=None, stderr=None):
    """Print matching metadata as JSON; return a process exit code."""
    stdout = sys.stdout if stdout is None else stdout
    stderr = sys.stderr if stderr is None else stderr

    try:
        devices = enumerate_matching_devices(enumerator)
    except Exception as exc:
        print(f"HID enumeration failed: {exc}", file=stderr)
        return 1

    print(json.dumps(devices, ensure_ascii=False, indent=2), file=stdout)
    if not devices:
        print(
            "No matching HID interfaces found; this does not prove the device "
            "is absent or unsupported.",
            file=stderr,
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
