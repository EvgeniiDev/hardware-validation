"""Regression coverage for Kernel, Aura and release-pin staleness columns on board pages."""
import importlib.machinery
import importlib.util
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import infobase


def _load_hv():
    hv_path = Path(__file__).resolve().parent / "hv"
    loader = importlib.machinery.SourceFileLoader("hv_cli", str(hv_path))
    spec = importlib.util.spec_from_loader("hv_cli", loader)
    mod = importlib.util.module_from_spec(spec)
    loader.exec_module(mod)
    return mod


class BoardKernelTest(unittest.TestCase):
    def test_kernel_column(self):
        cases = [
            ("7.3.0-58.fc44.aurora.aarch64", "7.3.0-58.fc44.aurora.aarch64"),
            ("7.3.0-aurora-privv2-fbddb608", "7.3.0-aurora-privv2-fbddb608"),
            ("7.3.0-aurora-privv2-e6512b26", "7.3.0-aurora-privv2-e6512b26"),
            ("cff875630c61+4056+4057", "cff875630c61+4056+4057"),
            ("7.3.0+", "7.3.0+"),
            ("f5f6446c", "f5f6446c"),
            ("f5f6446c02653b0458d25d8f89b6d3977944c492", "f5f6446c0265"),
            ("7.3.0-58.fc44 | trial\nA", "7.3.0-58.fc44 &#124; trial A"),
            (r"a\|b", "a&#124;b"),
            (r"a\\|b", "a&#92;&#124;b"),
            ("7.3.0-aurora&#124;A", "7.3.0-aurora&amp;#124;A"),
            ("7.3.0-aurora`a|b`", "7.3.0-aurora&#96;a&#124;b&#96;"),
            (None, ""),
        ]
        board = {"id": "j700", "name": "MacBook Neo", "group": "A18 Pro"}
        features = [{"id": str(i), "name": f"Check {i}"} for i in range(len(cases))]
        status = {str(i): {"kernel": k} for i, (k, _) in enumerate(cases) if k is not None}
        with tempfile.TemporaryDirectory() as root, patch.object(infobase, "ROOT", root):
            infobase.render_boards([board], [], [], features, lambda _: status, {}, lambda _: "state")
            page = (Path(root) / "Boards/j700.md").read_text()
        rows = [line for line in page.splitlines() if line.startswith("| <a id=")]
        self.assertEqual(len(rows), len(cases))
        for i, (label, expected) in enumerate(cases):
            with self.subTest(kernel=label):
                self.assertEqual(rows[i], f"| <a id=\"{i}\"></a>Check {i} | state | {expected} |  |  |  |")

    def test_aura_column_and_stale_pin_visibility(self):
        board = {"id": "j713", "name": "MacBook Air 13\" M4", "group": "M4"}
        features = [
            {"id": "boot", "name": "Boot"},
            {"id": "gpu", "name": "GPU"},
            {"id": "usb", "name": "USB"},
            {"id": "wifi", "name": "Wi-Fi"},
            {"id": "sleep", "name": "Sleep"},
            {"id": "audio", "name": "Audio"},
            {"id": "hdcp", "name": "HDCP"},
        ]
        status = {
            "boot": {"state": "working", "kernel": "9259190d828f", "aura": "v1.0.0b21.1", "date": "2026-12-16"},
            "gpu": {"state": "working", "kernel": "9259190d", "aura": "1.0.0b21.1", "date": "2026-12-16"},
            "usb": {"state": "working", "kernel": "07adaadd88ab", "aura": "v1.0.0b21.1", "date": "2026-12-15"},
            "wifi": {"state": "working", "kernel": "9259190d828f", "aura": "dev-8785b07e4bf4", "date": "2026-12-16"},
            "sleep": {"state": "working", "kernel": "9259190d828f+trial", "aura": "v1.0.0b21.1", "date": "2026-12-16"},
            "audio": {"state": "working", "kernel": "9259190d828f", "date": "2026-12-16"},
            "hdcp": {"state": "partial", "kernel": "07adaadd88ab", "aura": "dev-8785b07e4bf4", "date": "2026-12-15"},
        }
        pin_yml = (
            "pin:\n"
            "  label: 27.2 stable gate\n"
            "  kernel: 9259190d828f8f123868fff6f5842888ac0b2f99\n"
            "  aura: v1.0.0b21.1\n"
            "  firmware: '27.2'\n"
        )
        with tempfile.TemporaryDirectory() as root, patch.object(infobase, "ROOT", root):
            (Path(root) / "pin.yml").write_text(pin_yml)
            infobase.render_boards([board], [], [], features, lambda _: status, {}, lambda e: e.get("state", "untested"))
            page = (Path(root) / "Boards/j713.md").read_text()
            index = (Path(root) / "Boards/README.md").read_text()

        self.assertIn("Target pin (27.2 stable gate):", page)
        self.assertIn("On target pin: **2/7** working · **4** stale working", page)
        self.assertIn("Recorded working kernel / Aura pins on this board:", page)
        self.assertIn("| Feature | State | Kernel | Aura | Date | Note |", page)
        self.assertIn("[2/7 on pin (4 stale)](../Series/M4.md)", index)

        by_id = {}
        for line in page.splitlines():
            if line.startswith("| <a id=\""):
                fid = line.split('id="', 1)[1].split('"', 1)[0]
                by_id[fid] = line

        # Exact SHA prefix + v/non-v Aura tag match -> current (not stale)
        self.assertEqual(by_id["boot"], '| <a id="boot"></a>Boot | working | 9259190d828f | v1.0.0b21.1 | 2026-12-16 |  |')
        self.assertEqual(by_id["gpu"], '| <a id="gpu"></a>GPU | working | 9259190d | 1.0.0b21.1 | 2026-12-16 |  |')
        # Older kernel, dev Aura, trial suffix, missing Aura -> stale working
        self.assertIn("| working ⏳ stale | 07adaadd88ab | v1.0.0b21.1 |", by_id["usb"])
        self.assertIn("| working ⏳ stale | 9259190d828f | dev-8785b07e4bf4 |", by_id["wifi"])
        self.assertIn("| working ⏳ stale | 9259190d828f+trial | v1.0.0b21.1 |", by_id["sleep"])
        self.assertIn("| working ⏳ stale | 9259190d828f |  |", by_id["audio"])
        # Partial row is not marked stale green, still displays kernel and aura
        self.assertEqual(by_id["hdcp"], '| <a id="hdcp"></a>HDCP | partial | 07adaadd88ab | dev-8785b07e4bf4 | 2026-12-15 |  |')

    def test_tbd_pin_marks_all_working_rows_stale_and_validates_pin_yml(self):
        pin = {"kernel": "TBD", "aura": "v1.0.0b21.1"}
        self.assertFalse(infobase.matches_pin({"state": "working", "kernel": "TBD", "aura": "v1.0.0b21.1"}, pin))
        self.assertTrue(infobase.is_stale_working({"state": "working", "kernel": "07adaadd88ab", "aura": "v1.0.0b21.1"}, pin))

        with tempfile.TemporaryDirectory() as root, patch.object(infobase, "ROOT", root):
            (Path(root) / "pin.yml").write_text("pin:\n  kernel: 07adaadd88ab\n  aura: v1.0.0b21.1\n  firmware: 27.2\n")
            errs = []
            infobase._validate_pin(errs)
            self.assertEqual(errs, [])

            (Path(root) / "pin.yml").write_text("pin:\n  bogus: 1\n  kernel: [a, b]\n")
            errs = []
            infobase._validate_pin(errs)
            self.assertEqual(len(errs), 2)

            (Path(root) / "pin.yml").write_text(
                "pin:\n  kernel: 07123456\n  aura: 1.2e+5\n  label: true\n  firmware: true\n"
            )
            errs = []
            infobase._validate_pin(errs)
            self.assertEqual(len(errs), 4)
            self.assertTrue(any("pin.kernel must be a quoted string" in e for e in errs))
            self.assertTrue(any("pin.aura must be a quoted string" in e for e in errs))
            self.assertTrue(any("pin.label must be a quoted string" in e for e in errs))
            self.assertTrue(any("pin.firmware must be a scalar string" in e for e in errs))

    def test_hv_series_cell_and_pin_banner(self):
        hv = _load_hv()
        pin = {"label": "stable", "kernel": "9259190d828f8f123868fff6f5842888ac0b2f99", "aura": "v1.0.0b21.1", "firmware": "27.2"}
        fresh = {"state": "working", "kernel": "9259190d828f", "aura": "v1.0.0b21.1", "evidence": "https://example.com/ok"}
        stale = {"state": "working", "kernel": "07adaadd88ab", "aura": "dev-8785b07e4bf4", "evidence": "https://example.com/old"}
        partial = {"state": "partial", "kernel": "07adaadd88ab", "issue": "https://example.com/iss"}
        self.assertEqual(hv.cell(fresh, pin), "[✅](https://example.com/ok)")
        self.assertEqual(hv.cell(stale, pin), "[✅⏳](https://example.com/old)")
        self.assertEqual(hv.cell(partial, pin), "[⚠️](https://example.com/iss)")
        banner = infobase.format_pin_banner(pin, "../")
        self.assertIn("https://github.com/aurora-silicon/linux/commit/9259190d828f8f123868fff6f5842888ac0b2f99", banner)
        self.assertIn("https://github.com/aurora-silicon/aura/releases/tag/v1.0.0b21.1", banner)


if __name__ == "__main__":
    unittest.main()
