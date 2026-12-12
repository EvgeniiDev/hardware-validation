# J714s startup without the external NVIDIA GPU

This M5 Pro has a local oneshot unit ordered before GDM. Its existing helper
polls lspci 30 times at 500 ms intervals while waiting for a Thunderbolt PCIe
tunnel. On the disconnected laptop that delayed GDM by 15.117 seconds.

The [drop-in](../../tools/j714s-egpu-boot/50-pci-presence.conf) checks
PCI vendor and display class before the helper starts. A missing controller
skips the helper. An already enumerated NVIDIA VGA or 3D function retains
the existing GDM ordering. The [udev rule](../../tools/j714s-egpu-boot/79-m5-nvidia-display.rules)
requests the same unit if a display controller enumerates later. Late
enumeration can happen after GDM. This does not guarantee display availability
at login. These files are specific to machines with the local service and a
compatible NVIDIA module and helper. They do not install a GPU driver.

## Hardware

J714s, Aura stage 2 `1.0.0b13-g981669e8`, AC, open lid, eGPU disconnected.
One boot per row. The clock is systemd-analyze time from kernel startup
through the graphical target. Firmware and desktop readiness are outside it.

| Linux | Condition | Kernel | Userspace | Total | eGPU service |
|---|---|---:|---:|---:|---|
| 9ee3121648c4, 7.3.0-m5-fast | original | 0.932 s | 17.583 s | 18.516 s | 15.117 s |
| 9fe3fa47c6fa, 7.3.0-m5-gta24u | installed | 0.925 s | 4.090 s | 5.016 s | skipped |

Baseline critical chain in userspace

```text
graphical.target @17.583s
└─gdm.service @17.539s +43ms
  └─m5-egpu-nvidia.service @2.420s +15.117s
```

The trial boot logged `Skipped due to 'exec-condition'` with exit 1
and no ExecStart PID. Its kernel differs from baseline.

## Reproduction on the configured host

Use only with the existing unit and helper. SHA-256 before installation

```text
e834a542327731ad228a23a809976e816eba805328fbd86e97673cb0d8891067  /etc/systemd/system/m5-egpu-nvidia.service
ab5135198b37a01fade6a2f79a6d70ac8daf78bd01cb8bfbe528f0edae554f23  /usr/local/sbin/m5-egpu-nvidia-up
```

From tools/j714s-egpu-boot, check that neither destination exists. Install
the rule in /etc/udev/rules.d/ and the drop-in in
/etc/systemd/system/m5-egpu-nvidia.service.d/ as root, both mode 0644.
Reload udev rules and the systemd manager. Verify before booting.

```sh
python3 -IB test.py
udevadm verify 79-m5-nvidia-display.rules
systemd-analyze verify m5-egpu-nvidia.service
systemd-analyze time
systemd-analyze critical-chain graphical.target
systemctl show m5-egpu-nvidia.service -p Result,ExecCondition,ExecStart
journalctl -b -u m5-egpu-nvidia.service
```

Repeat the last four checks after a guarded reboot. For rollback remove
only the two installed files, reload udev rules and run systemctl daemon-reload.
The original service and helper remain unchanged.

The synthetic test checks absent, audio-only, other vendor, other display
class, VGA and 3D after audio. Rule syntax and unit validation passed on
the M5. Physical attached boot, hotplug, repeated disconnect and external
display behavior remain untested. No graphics performance claim.
