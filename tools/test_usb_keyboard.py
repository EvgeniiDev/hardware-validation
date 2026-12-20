# SPDX-License-Identifier: GPL-2.0-only
import tempfile
import unittest
from pathlib import Path

from usb_keyboard import collect


class KeyboardTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.dt = self.root / "sys/firmware/devicetree/base"
        self.stage = self.dt / "bootstage"
        self.write(self.dt / "model", b"Apple Mac mini (M2)\0")
        self.write(self.dt / "chosen/u-boot,version", b"2026.07-gab9e32232fdf\0")
        self.write(self.dt / "chosen/aurora,aura-stage2-version", b"1.0.0b22.1\0")
        self.write(self.root / "proc/sys/kernel/random/boot_id", b"test-boot\n")
        self.write(self.root / "proc/sys/kernel/osrelease", b"7.3.0-test\n")
        self.mark(3, "usb_start", 11851715)
        self.mark(2, "usb_kbd", 17329932)
        self.mark(1, "efi_install_fdt", 18275725)

    def write(self, path, data):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)

    def mark(self, number, name, timestamp):
        self.write(self.stage / str(number) / "name", name.encode() + b"\0")
        self.write(self.stage / str(number) / "mark", timestamp.to_bytes(4, "big"))

    def event(self, number, port="7-1.2", bus="0003", keys="100 0 3fffffffffffffe"):
        usb = self.root / "sys/devices" / port
        self.write(usb / "idVendor", b"05ac\n")
        device = usb / f"{port}:1.0/input/input{number}"
        self.write(device / "id/bustype", bus.encode() + b"\n")
        self.write(device / "capabilities/key", keys.encode() + b"\n")
        event = self.root / f"sys/class/input/event{number}"
        event.mkdir(parents=True)
        (event / "device").symlink_to(device)

    def test_one_composite_keyboard(self):
        self.event(0)
        self.event(1)
        self.event(2, port="4-2", keys="100 0 0")  # mouse
        self.assertEqual(collect("dock", self.root), {
            "model": "Apple Mac mini (M2)",
            "boot_id": "test-boot", "kernel": "7.3.0-test",
            "u_boot": "2026.07-gab9e32232fdf", "stage2": "1.0.0b22.1",
            "usb_kbd_us": 17329932, "linux_usb_port": "7-1.2",
            "connection_reported": "dock", "menu_navigation": "untested",
        })

    def test_hubs_and_bluetooth_are_insufficient(self):
        self.event(0, bus="0005")
        self.event(1, keys="0")
        with self.assertRaisesRegex(ValueError, "found 0"):
            collect("direct", self.root)

    def test_virtual_input_cannot_claim_a_usb_port(self):
        self.event(0, port="virtual")
        with self.assertRaisesRegex(ValueError, "found 0"):
            collect("direct", self.root)

    def test_ambiguous_usb_devices(self):
        self.event(0)
        self.event(1, port="7-1.3")
        with self.assertRaisesRegex(ValueError, "found 2"):
            collect("direct", self.root)

    def test_usb_start_alone_or_similar_name_is_insufficient(self):
        self.event(0)
        for name in ("usb_start", "usb_kbd_fail", "usb_kbd\0extra"):
            self.mark(2, name, 1234)
            with self.subTest(name=name), self.assertRaisesRegex(ValueError, "usb_kbd"):
                collect("direct", self.root)

    def test_duplicate_mark(self):
        self.event(0)
        self.mark(4, "usb_kbd", 111)
        with self.assertRaisesRegex(ValueError, "usb_kbd"):
            collect("direct", self.root)

    def test_invalid_or_missing_mark(self):
        self.event(0)
        mark = self.stage / "2/mark"
        for raw in (b"", b"\0" * 4, b"123", b"12345"):
            mark.write_bytes(raw)
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                collect("direct", self.root)
        mark.rename(mark.with_name("accum"))
        with self.assertRaises(FileNotFoundError):
            collect("direct", self.root)

    def test_missing_version(self):
        self.event(0)
        (self.dt / "chosen/u-boot,version").unlink()
        with self.assertRaises(FileNotFoundError):
            collect("direct", self.root)
