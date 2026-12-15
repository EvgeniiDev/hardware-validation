# Bootloader keyboard Stage 2 hardware rows (15 December 2026)

Guarded `aura-try` (`armed` -> `spent`) Stage 2 one-shot boot rows and verified byte-identical saved restorations across M1 Pro, M2 mini, M3 Air, M4 Air, and M4 Pro. Zero Stage 1 or LocalPolicy changes were made.

All rows below verify U-Boot driver readiness (`bootstage`), Stage 2 -> Linux handoff (`apple-dart` bypass retention, `rtkit-helper` session adoption, `dockchannel-hid` / USB enumeration), SELinux `Enforcing`, zero failed units, and byte-identical saved ESP restoration. **Physical arrow-key presses in U-Boot, GRUB, and Limine remain untested in these headless rows** and are tracked separately for a hands-on visit; existing failures on J616s ([u-boot#104](https://github.com/aurora-silicon/u-boot/issues/104)) and K114s ([u-boot#100](https://github.com/aurora-silicon/u-boot/issues/100)) remain preserved.

## Internal MTP keyboard — `u-boot#105` (`86f81f143560`) and M5/0x14 follow-up (`c63243bc2b8b`)

| Board | Series / SoC | U-Boot build | Trial boot ID | U-Boot `bootstage` | Linux handoff | Saved ESP hash unchanged & restore boot ID |
|---|---|---|---|---|---|---|
| J616s | M4 Pro (`t6040`) | `u-boot#105` (`2026.07-g86f81f143560`) | `b4d69ea7` | `2: mtpkbd ready` | `apple-dart 514800000.iommu` retained MTP bypass; `rtkit-helper` adopted 3 buffers; `dockchannel-hid` keyboard/stm/actuator/tp-accel/mtp/multi-touch ready | `boot-ctxr.bin` `6549c1222c26...`, restored `0d4c2635` (`2026.07-g5c0d5fe1a222`) |
| J615 | M3 Air (`t8122`) | M5/0x14 (`2026.07-gc63243bc2b8b`) | `efeb9964` | `2: mtpkbd ready` | `rtkit-helper 2fa400000.mtp` adopted 4 buffers; `dockchannel-hid` stm/keyboard/actuator/multi-touch ready | `stage2.bin` `797b80b62505...`, restored `0ca7599a` (`2026.07-g5c0d5fe1a222`) |
| J713 | M4 Air (`t8132`) | M5/0x14 (`2026.07-gc63243bc2b8b`) | `5faaa40b` | `2: mtpkbd ready` | `apple-dart 394800000.iommu` retained T8132 MTP bypass; `rtkit-helper` adopted 3 buffers; `dockchannel-hid` keyboard/stm ready | `stage2.bin` `504183f4f7a2...`, restored `4c26cd4a` (`2026.07-g5c0d5fe1a222`) |
| J616s | M4 Pro (`t6040`) | M5/0x14 (`2026.07-gc63243bc2b8b`) | `757a6b41` | `2: mtpkbd ready` | `apple-dart 514800000.iommu` retained MTP bypass; `rtkit-helper` adopted 3 buffers; `dockchannel-hid` keyboard/stm/actuator/tp-accel/mtp/multi-touch ready | `boot-ctxr.bin` `6549c1222c26...`, restored `4a444232` (`2026.07-g5c0d5fe1a222`) |

Receipt on PR: https://github.com/aurora-silicon/u-boot/pull/105#issuecomment-7726077304 (combining with prior exact-head J413/J615/J713 rows in [20261215-mtp-keyboard-handoff.md](20261215-mtp-keyboard-handoff.md)). All four trials ran on saved Linux `7.3.0-735485e60c8c-49092825627.1-aurora-edge` with the 27.2 stub and Aura `dev-048369eb64c8`.

## Desktop USB preboot — `u-boot#118` (`d572fe557663`)

- **J473 (M2 mini, `t8112`):** Trial boot `2a33d27a` (`u-boot#118` exact head `d572fe557663` + Aura `1.0.0b21-gd9d96454`, saved Linux `7.3.0-735485e60c8c`, 27.2 stub): `ADT: no keyboard found`, `usb_hosts=2`, `usb_devices_nonroot=3` (VIA USB 2.0/3.0 hubs + flash drive intact), Bluetooth Magic Keyboard/Trackpad intact, `0` DART faults, `Enforcing`, `0` failed units; restored byte-identically (`bc7b8f70`, `m1n1/boot.bin` `b3ab5cec7eed...` unchanged). Receipt: https://github.com/aurora-silicon/u-boot/pull/118#issuecomment-7726971232.
- **J316s (M1 Pro, `t6000`):** Companion exact-head Stage 2 trial `9be5308a` + byte-identical restore `d12cdadf` (`m1n1/boot.bin` `edf891c0...` unchanged) in the same receipt. Separate read-only Linux inventory confirmed `Apple SPI Keyboard` on `spi2.0 (1)` (`u-boot#112` SPI HID fixes already merged on `u-boot` `main`).
