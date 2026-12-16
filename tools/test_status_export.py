"""Regression tests for data/status.json export in tools/infobase.py."""
import datetime
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import infobase


class StatusExportTest(unittest.TestCase):
    def test_resolve_link(self):
        cases = [
            ("https://github.com/aurora-silicon/linux/pull/123", "https://github.com/aurora-silicon/linux/pull/123"),
            ("http://example.com/log", "http://example.com/log"),
            ("evidence/j700/20261214.log", "https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214.log"),
            ("./evidence/j700/20261214.log", "https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214.log"),
            ("linux#4117", "https://github.com/aurora-silicon/linux/issues/4117"),
            ("mesa#2644", "https://github.com/aurora-silicon/mesa/issues/2644"),
            ("", None),
            (None, None),
        ]
        for raw, expected in cases:
            with self.subTest(raw=raw):
                self.assertEqual(infobase._resolve_link(raw), expected)

    def test_export_status_schema_counts_links_and_determinism(self):
        boards = [
            {"id": "j700", "name": "MacBook Neo", "group": "A18 Pro", "soc": "T8140"},
            {"id": "j273a", "name": "DTK", "group": "DTK", "soc": "T8027", "easter_egg": True},
        ]
        features = [
            {"id": "boot", "name": "Boot to desktop"},
            {"id": "hdmi-out", "name": "HDMI output", "boards": ["j473"]},
            {"id": "gpu", "name": "GPU"},
            {"id": "deep-sleep", "name": "Deep sleep"},
            {"id": "nvram", "name": "NVRAM"},
            {"id": "nfc", "name": "NFC"},
            {"id": "usb", "name": "USB"},
        ]
        statuses = {
            "j700": {
                "boot": {
                    "state": "working",
                    "date": datetime.date(2026, 12, 14),
                    "evidence": "evidence/j700/boot.log",
                    "kernel": "735485e60c8c",
                    "aura": "1.0.0b20",
                    "note": "Boots cleanly.",
                },
                "hdmi-out": {
                    "state": "working",
                    "evidence": "https://example.com/ignored-inapplicable",
                },
                "gpu": {
                    "state": "partial",
                    "date": "2026-12-13",
                    "evidence": "https://github.com/aurora-silicon/mesa/pull/10",
                    "issue": "mesa#99",
                    "note": "rayQuery missing",
                },
                "deep-sleep": {
                    "state": "broken",
                    "issue": "linux#4117",
                    "evidence": "evidence/j700/s2r.log",
                    "note": "Resets on resume",
                },
                "nvram": {
                    "state": "untested",
                    "note": "Pending test",
                },
                "nfc": {
                    "state": "na",
                    "note": "Not fitted",
                },
            }
        }
        with tempfile.TemporaryDirectory() as root, patch.object(infobase, "ROOT", root):
            infobase.export_status(boards, features, lambda bid: statuses.get(bid, {}))
            first = (Path(root) / "data/status.json").read_text()
            infobase.export_status(boards, features, lambda bid: statuses.get(bid, {}))
            second = (Path(root) / "data/status.json").read_text()

        self.assertEqual(first, second)
        data = json.loads(first)
        self.assertEqual(data["schema_version"], 1)
        self.assertNotIn("j273a", data["boards"])
        self.assertIn("j700", data["boards"])

        b = data["boards"]["j700"]
        # 6 applicable features on j700 (hdmi-out excluded), 1 na => 5 applicable
        self.assertEqual(b["applicable_features"], ["boot", "gpu", "deep-sleep", "nvram", "nfc", "usb"])
        self.assertEqual(b["counts"], {
            "working": 1,
            "partial": 1,
            "broken": 1,
            "untested": 2,  # nvram (explicit) + usb (absent)
            "na": 1,
            "applicable": 5,
        })
        self.assertNotIn("hdmi-out", b["features"])
        self.assertNotIn("usb", b["features"])

        boot = b["features"]["boot"]
        self.assertEqual(boot["date"], "2026-12-14")
        self.assertEqual(
            boot["page"],
            "https://github.com/aurora-silicon/hardware-validation/blob/main/Boards/j700.md#boot",
        )
        self.assertEqual(
            boot["evidence"],
            "https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/boot.log",
        )
        self.assertEqual(boot["url"], boot["evidence"])

        gpu = b["features"]["gpu"]
        self.assertEqual(gpu["url"], "https://github.com/aurora-silicon/mesa/pull/10")
        self.assertEqual(gpu["issue"], "https://github.com/aurora-silicon/mesa/issues/99")

        s2r = b["features"]["deep-sleep"]
        self.assertEqual(s2r["url"], "https://github.com/aurora-silicon/linux/issues/4117")
        self.assertEqual(
            s2r["evidence"],
            "https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/s2r.log",
        )
        self.assertEqual(data["feature_reports"], {})

    def test_feature_reports_export_and_validation(self):
        sample_yml = (
            "reports:\n"
            "  j700:\n"
            "    boot:\n"
            "      - date: 2026-12-14\n"
            "        title: Boot test\n"
            "        detail: Clean boot.\n"
            "        url: evidence/j700/boot.log\n"
        )
        with tempfile.TemporaryDirectory() as root, patch.object(infobase, "ROOT", root):
            (Path(root) / "feature-reports.yml").write_text(sample_yml)
            errs = []
            infobase._validate_feature_reports({"j700"}, errs)
            self.assertEqual(errs, [])

            infobase.export_feature_reports()
            exported = json.loads((Path(root) / "data/feature-reports.json").read_text())
            self.assertEqual(exported, {
                "j700": {
                    "boot": [{
                        "date": "2026-12-14",
                        "title": "Boot test",
                        "detail": "Clean boot.",
                        "url": "https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/boot.log",
                    }]
                }
            })

            # Reject unknown board and stale discussions URL
            bad_yml = (
                "reports:\n"
                "  j999:\n"
                "    wifi:\n"
                "      - date: 2026-12-14\n"
                "        title: Bad\n"
                "        detail: Bad\n"
                "        url: https://github.com/aurora-silicon/linux/discussions/99\n"
                "  j700:\n"
                "    wifi:\n"
                "      - date: 2026-12-14\n"
                "        title: Stale\n"
                "        detail: Stale\n"
                "        url: https://github.com/aurora-silicon/linux/discussions/129\n"
            )
            (Path(root) / "feature-reports.yml").write_text(bad_yml)
            errs = []
            infobase._validate_feature_reports({"j700"}, errs)
            self.assertEqual(len(errs), 2)
            self.assertTrue(any("unknown board j999" in e for e in errs))
            self.assertTrue(any("stale GitHub discussion URL" in e for e in errs))

    def test_export_status_includes_pin_and_matches_pin(self):
        boards = [{"id": "j700", "name": "MacBook Neo", "group": "A18 Pro", "soc": "T8140"}]
        features = [
            {"id": "boot", "name": "Boot"},
            {"id": "gpu", "name": "GPU"},
            {"id": "wifi", "name": "Wi-Fi"},
        ]
        statuses = {
            "j700": {
                "boot": {"state": "working", "evidence": "evidence/j700/b.log", "kernel": "9259190d828f", "aura": "v1.0.0b21.1"},
                "gpu": {"state": "working", "evidence": "evidence/j700/g.log", "kernel": "07adaadd88ab", "aura": "dev-8785b07e4bf4"},
                "wifi": {"state": "partial", "evidence": "evidence/j700/w.log", "kernel": "9259190d828f", "aura": "v1.0.0b21.1"},
            }
        }
        with tempfile.TemporaryDirectory() as root, patch.object(infobase, "ROOT", root):
            (Path(root) / "pin.yml").write_text(
                "pin:\n  label: stable\n  kernel: 9259190d828f8f123868fff6f5842888ac0b2f99\n  aura: v1.0.0b21.1\n  firmware: '27.2'\n"
            )
            infobase.export_status(boards, features, lambda bid: statuses.get(bid, {}))
            data = json.loads((Path(root) / "data/status.json").read_text())

        self.assertEqual(data["schema_version"], 1)
        self.assertEqual(data["pin"]["aura"], "v1.0.0b21.1")
        b = data["boards"]["j700"]
        self.assertEqual(b["counts"]["working"], 2)
        self.assertEqual(b["counts"]["working_on_pin"], 1)
        self.assertEqual(b["counts"]["stale_working"], 1)
        self.assertIs(b["features"]["boot"]["matches_pin"], True)
        self.assertIs(b["features"]["gpu"]["matches_pin"], False)
        self.assertIs(b["features"]["wifi"]["matches_pin"], True)


if __name__ == "__main__":
    unittest.main()
