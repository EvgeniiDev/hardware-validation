# J316s (MacBook Pro 16" M1 Pro, T6000) — Saved EDGE `07adaadd88ab` ANE, Lid Disconnect & USB Refresh

- **Date (UTC):** 2026-12-16T02:58:58Z
- **Board:** `j316s` (MacBook Pro 16" M1 Pro, `apple,t6000`)
- **Kernel:** `7.3.0+` (`#1 SMP PREEMPT_DYNAMIC Tue, 15 Dec 2026 10:03:53 +1100`, promoted EDGE `07adaadd88abfb8a267ce1dbe38487df10395319`; `/boot/vmlinuz-7.3.0+` SHA-256 `8797f741980601da87e34906928d8f6816f9b9b08d17d0440057944b9ecdfd37`, `/lib/modules/7.3.0+/modules.dep` SHA-256 `98948e038e357d3b53a07c09b97ecd8922ada053dd6c3a93fb0d2b599641138d`)
- **Aura Stage 2:** `dev-8785b07e4bf4`
- **Firmware:** OS FW `27.2`, system FW `27.2`
- **Boot / Health:** `boot_id=ee0617e4-52ee-44c6-b0fb-746af78ad7f2` (unchanged; zero reboots), `saved_entry=aurora-ref-7.3.0+`, `next_entry` empty, `boot_success=1`, SELinux `Enforcing`, `0` failed systemd units, `0` kernel Oops/BUG/SError before and after, zero audible playback.

## Results

| Feature | State | Measurement on `07adaadd88ab` / `dev-8785b07e4bf4` |
|---|---|---|
| `ane` | `working` | `/dev/accel/accel0` (`apple,t6000-ane`, generation `H13`, driver `ane` bound, `aurora-diag ane` PASS). `anerow.py bosize`: `{"16K": 0, "4G+16K": -7, "4G": -7, "2^46": -7, "u64max": -7}` (`rc=0`). `classify-model` single 20/20 `fails=0`, digest `d204a71ab8e044be`, `p50=3662 us`, `p90=3690 us` (`rc=0`). 2-client pair 2x10/10 `fails=0`, bit-identical digest `d204a71ab8e044be`, `p50=7430 / 7460 us`, `p90=13178 / 11429 us` (`rcs=[0, 0]`). |
| `touchid-lid-disable` | `working` | Inhibited `uinput` `SW_LID` (`systemd-inhibit --what=handle-lid-switch:sleep --mode=block`): before `fprintd GetDevices` -> `/net/reactivated/Fprint/Device/0`; `SW_LID=1` -> `[]` in `+1.1 s`; `SW_LID=0` -> `/net/reactivated/Fprint/Device/1` restored in `+1.1 s` (verified intact after emulated device destroyed). |
| `mic-lid-disconnect` | `working` | Same inhibited `uinput` `SW_LID` cycle: before `wpctl status` -> `sgv2.mic.j316` default source (`2` PipeWire nodes: `.in` + source); `SW_LID=1` -> `0` nodes in `+1.1 s`; `SW_LID=0` -> `sgv2.mic.j316` restored as default source (`2` nodes) in `+1.1 s` (verified intact after cleanup). |
| `usb` | `working` | `lsusb -t`: 2 xHCI root hubs (`Bus 001` 480M, `Bus 002` 10000M). 4 Type-C ports (`port0..port3`, PD rev 2.0, `port1-partner` active). 3 Thunderbolt 4 root domains authorized (`0-0=1`, `1-0=1`, `2-0=1`, peer link `0-1` present). |

## Notes

- Headless lab unit (physically broken internal panel, no external display attached): `sgv2.mic.j316` is default PipeWire source, and capture correctly fails closed with `-ENODEV` under `capture_privacy` when no display is present for the on-screen privacy indicator (matching `evidence/20261216-sgv2-silent-starts.md#j316s`); existing `mics` working receipt retained unchanged.
- Read-only hardware checks also confirmed `02:00.0` Genesys Logic `GL9755` (`17a0:9755`, `sdhci-pci` -> `mmc0`, no SD card inserted) and `AppleJ316` CS42L84 jack controls (`Headphone Jack`, `Headset Mic Jack`, `Jack Impedance`) present on `07adaadd88ab`.
