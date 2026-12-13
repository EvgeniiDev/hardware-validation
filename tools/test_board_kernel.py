"""Regression coverage for the Kernel column of generated validation pages."""
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import infobase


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
                self.assertEqual(rows[i], f"| <a id=\"{i}\"></a>Check {i} | state | {expected} |  |  |")


if __name__ == "__main__":
    unittest.main()
