#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-only
"""Collect USB keyboard initialization evidence from the running Linux boot.

Leave one wired keyboard attached from before power-on through collection.
Record the candidate revisions separately if the version strings omit them.
The U-Boot marker carries no device identity. Neither it nor Linux input
registration establishes that a key moved a boot menu selection.
"""
import argparse
import json
from pathlib import Path
import re


def keyboard_mark(bootstage):
    """U-Boot common/bootstage.c writes one big-endian cell per mark."""
    marks = []
    for node in bootstage.iterdir():
        if not node.name.isdecimal() or (node / "name").read_bytes() != b"usb_kbd\0":
            continue
        raw = (node / "mark").read_bytes()
        if len(raw) != 4 or not any(raw):
            raise ValueError("invalid usb_kbd mark")
        marks.append(int.from_bytes(raw, "big"))
    if len(marks) != 1:
        raise ValueError("expected one U-Boot usb_kbd mark")
    return marks[0]


def usb_keyboard(inputs):
    """Count physical USB devices, even when one exposes several event nodes."""
    ports = set()
    for event in inputs.glob("event[0-9]*"):
        device = (event / "device").resolve(strict=True)
        if (device / "id/bustype").read_text().strip() != "0003":  # BUS_USB
            continue
        # Linux prints the least significant word last. Require the standard
        # keyboard block KEY_ESC through KEY_S, as in udev's input_id check.
        words = (device / "capabilities/key").read_text().split()
        if not words or int(words[-1], 16) & 0xfffffffe != 0xfffffffe:
            continue
        for parent in device.parents:
            if re.fullmatch(r"\d+-\d+(?:\.\d+)*", parent.name) and (parent / "idVendor").is_file():
                ports.add(parent.name)
                break
    if len(ports) != 1:
        raise ValueError(f"expected one Linux USB keyboard, found {len(ports)}")
    return ports.pop()


def collect(connection, root=Path("/")):
    dt = root / "sys/firmware/devicetree/base"
    proc = root / "proc/sys/kernel"

    def field(path):
        value = path.read_text().rstrip("\0\n")
        if not value.strip() or "\0" in value:
            raise ValueError(f"invalid {path.name}")
        return value

    return {
        "model": field(dt / "model"),
        "boot_id": field(proc / "random/boot_id"),
        "kernel": field(proc / "osrelease"),
        "stage2": field(dt / "chosen/aurora,aura-stage2-version"),
        "u_boot": field(dt / "chosen/u-boot,version"),
        "usb_kbd_us": keyboard_mark(dt / "bootstage"),
        "linux_usb_port": usb_keyboard(root / "sys/class/input"),
        "connection_reported": connection,
        "menu_navigation": "untested",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("connection", choices=("direct", "dock"))
    args = parser.parse_args()
    try:
        print(json.dumps(collect(args.connection), indent=2))
    except (OSError, ValueError) as exc:
        parser.error(f"incomplete initialization evidence: {exc}")


if __name__ == "__main__":
    main()
