"""Run the ExecCondition against synthetic PCI functions without loading drivers."""
from pathlib import Path
import shlex
import subprocess
import tempfile

here = Path(__file__).resolve().parent
unit = (here / "50-pci-presence.conf").read_text()
condition, = [s for s in unit.splitlines() if s.startswith("ExecCondition=")]
shell, switch, command = shlex.split(condition.split("=", 1)[1])
assert (shell, switch) == ("/usr/bin/bash", "-c")
command = command.replace("$$", "$").replace("/sys/bus/pci/devices/", "./")
for name, functions, expected in [
    ("empty", [], 1),
    ("audio", [("10de", "040300")], 1),
    ("other vendor", [("1002", "030000")], 1),
    ("display other", [("10de", "038000")], 1),
    ("VGA", [("10de", "030000")], 0),
    ("3D after audio", [("10de", "040300"), ("10de", "030200")], 0),
]:
    with tempfile.TemporaryDirectory() as root:
        for index, (vendor, cls) in enumerate(functions):
            device = Path(root) / str(index)
            device.mkdir()
            (device / "vendor").write_text(f"0x{vendor}\n")
            (device / "class").write_text(f"0x{cls}\n")
        run = subprocess.run([shell, switch, command], cwd=root, capture_output=True)
        if run.returncode != expected:
            raise SystemExit(f"{name} returned {run.returncode}, expected {expected}")
        print(name, expected)
