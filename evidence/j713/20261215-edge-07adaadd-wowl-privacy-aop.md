# J713 (`apple,j713`, T8132) — Promoted EDGE `07adaadd88ab` WoL, Privacy Indicator, Camera 3-Resume, and AOP Mic Verification (2026-12-15)

- **Machine:** MacBook Air 13" M4 (`apple,j713`, `T8132`)
- **Saved default boot:** `7.3.0+` (`07adaadd88abfb8a267ce1dbe38487df10395319`, `/boot/vmlinuz-7.3.0+` SHA-256 `8797f741980601da87e34906928d8f6816f9b9b08d17d0440057944b9ecdfd37`)
- **Stage 2 / Firmware:** Aura `dev-8785b07e4bf4`, `aurora,os-fw-version=27.2`, `aurora,system-fw-version=27.2`
- **Boot ID:** `5872d247-e8f1-4aa2-b364-a98a930d68c9` (unmodified default cmdline, SELinux `Enforcing`, `0` failed units, `boot_success=1`, `next_entry` empty)

## 1. Wake-on-LAN (`wake-on-lan` — `#6046` / `#6041`)

- `wld0`: `iw phy phy0 wowlan show` reports `wake up on magic packet`, `0000:01:00.0/power/wakeup=enabled`, `mem_sleep=s2idle [deep]`.
- Kernel log confirms platform relay active: `brcmfmac 0000:01:00.0: WoWLAN armed for a firmware sleep: the platform relays the wake`.
- **20 s no-packet deep-sleep control (`rtcwake -d rtc1 -m mem -s 20`):** Woke on RTC alarm (`apple-sleep 380700000.sleep-controller: wake source: NUB.SPMI0.SW3`, `brcmfmac 0000:01:00.0: WoWLAN firmware sleep: firmware kept, hot resume`, `control_elapsed=29s`).
- **Magic-packet deep-sleep wake (`rtcwake -d rtc1 -m mem -s 60` fallback, 2/2 trials):**
  - Trial 1: Woke immediately on UDP magic packet (`apple-sleep: wake source: SMC.OutboxNotEmpty`, `macsmc: wake record: MBSE 0x10050, MBSW 00 20 00 00 00 00 00 00: wifibt`, `brcmfmac: WoWLAN firmware sleep: firmware kept, hot resume`, `total=29s`).
  - Trial 2: Woke immediately on UDP magic packet (`apple-sleep: wake source: SMC.OutboxNotEmpty`, `macsmc: wake record: MBSE 0x10050, MBSW 00 20 00 00 00 00 00 00: wifibt`, `brcmfmac: WoWLAN firmware sleep: firmware kept, hot resume`, `total=30s`).

## 2. Camera Privacy Indicator (`cam-privacy-led` — `#5295`)

- Merged `#5295` is live on promoted default `07adaadd88ab`: `capture_privacy: mode 1 (strict), style auto, panel off: revoke, camera: auto`, `uncovered=0`.
- Live DT carries `/proc/device-tree/soc/isp@48c000000/apple,camera-indicator`.
- Sysfs indicator policy: `card1-eDP-1/capture_privacy_indicator=kernel`; `video0` and `video1` `capture_privacy_indicator=none` (hardware LED ungated in `auto`).
- Discarded `/dev/video0` capture (`v4l2-ctl --stream-mmap --stream-count=10 --stream-to=/dev/null`): 10/10 frames PASS.
- Combined with prior visual eye confirmation of the hardware green camera LED and software red microphone dot in [evidence/2026-12-10-linux5295-privacy-v2-j713-camera-light.md](../2026-12-10-linux5295-privacy-v2-j713-camera-light.md).

## 3. Camera 3-Resume Gate (`camera`)

- Executed `saved-indicator.sh` immediately after each wake across `s2idle #1 -> s2idle #2 -> deep #1` on the same saved boot `5872d247-e8f1-4aa2-b364-a98a930d68c9`:
  - Wake 1 (`s2idle`): `v4l2-ctl (/dev/video0) rc=0`, `CAMERA-GATE PASS dev=/dev/video0 frames=20`, `boot_grub_flags_panel_unchanged=1`, `failed_units=0`.
  - Wake 2 (`s2idle`): `v4l2-ctl (/dev/video0) rc=0`, `CAMERA-GATE PASS dev=/dev/video0 frames=20`, `boot_grub_flags_panel_unchanged=1`, `failed_units=0`.
  - Wake 3 (`deep`): `v4l2-ctl (/dev/video0) rc=0`, `CAMERA-GATE PASS dev=/dev/video0 frames=20`, `boot_grub_flags_panel_unchanged=1`, `failed_units=0`.
- `camera_gate.py j713` returned exit 0 with `0` `ENODEV`/stream errors and exact `s2idle -> s2idle -> deep` scoped journal sequence.

## 4. AOP Microphone Array after `s2idle` (`mics` — `#5141` / `#5770`)

- 5/5 silent `s2idle` cycles (`rtcwake -d rtc1 -m freeze -s 8`), each followed by a fresh 1 s `arecord -D hw:0,0 -f FLOAT_LE -c 3 -r 48000 -d 1 -t raw` capture: `576000` bytes on every cycle (`5/5 PASS`).

## 5. Health & Thermal/Power Zones (`#6048` / `#6050` / `#6065`)

- 15 `hwmon` devices online (`nvme`, `apple_aon_ptd`, `apple_pmp`, `apple_pmp_power`, `macsmc_hwmon`, `macsmc_battery`, `macsmc_soc_die` 15/15 temperature keys, `macsmc_ac`, `tps6598x_source_psy_1_{08,0a,0c}`, 4x `tas2764`).
- Post-check: `uname -r = 7.3.0+`, `SELinux=Enforcing`, `failed_units=0`, `suspend_stats/success=12`, `suspend_stats/fail=0`.
