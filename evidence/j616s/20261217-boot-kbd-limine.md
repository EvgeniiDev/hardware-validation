# J616s built-in keyboard in boot menus (2026-12-17)

**Partial (improved from broken).** Physical testing on 17 December 2026 confirmed that the built-in keyboard now works in the Limine boot menu on the J616s (MacBook Pro 16" M4 Pro, T6040), resolving the Limine failure originally filed in [u-boot#104](https://github.com/aurora-silicon/u-boot/issues/104). The cell remains `partial` until GRUB menu selection on the Fedora default install is physically verified after the updated `uboot-aurora` package pin ships.

## Observations

1. **Limine boot menu (physical confirmation, 2026-12-17 17:09 AEDT):**
   - During the live J616s Arch install visit (`nvme0n1p10-p13`, kernel `7.3.0-1-61-ARCH` -> `7.3.0-1-71-ARCH`, Aura Stage 1 `1.0.0b20` -> `b8c198bd`, Stage 2 `1.0.0b21.3`), Ryan physically confirmed that the built-in keyboard works in the Limine boot menu on J616s (`lanes/UBOOT-KBD-M5.md`, `lanes/UPGRADE-FLOW.md`).
   - Upstream U-Boot fixes addressing the T6040 retained MTP keyboard handoff and DockChannel reports have merged to `aurora-silicon/u-boot` `main`: [u-boot#105](https://github.com/aurora-silicon/u-boot/pull/105) (`b9f24fc7b85c`, removes the `apple,j614s`-only startup gate), [u-boot#119](https://github.com/aurora-silicon/u-boot/pull/119) (0x14 timestamped reports + DART handoff), and [u-boot#133](https://github.com/aurora-silicon/u-boot/pull/133) (`6d88db74b3d5`).

2. **Fedora 45 saved default readout (read-only, 2026-12-17 23:42 AEDT):**
   - `/proc/device-tree/chosen/u-boot,version`: `2026.07-g5c0d5fe1a222` (from 2026-12-01, predating `u-boot#105`/`#119`/`#133`).
   - `/proc/device-tree/chosen/asahi,m1n1-stage1-version`: `1.0.0b20-179-gb8c198bd`.
   - `/proc/device-tree/chosen/asahi,m1n1-stage2-version`: `dev-8785b07e4bf4`.
   - Kernel: `7.3.0+` (EDGE `07adaadd88ab`), system/OS firmware `27.2`.

## Remaining for `working`

- Ship the updated `uboot-aurora` pin on Fedora (`fedora-aurora#877`) and update J616s's Fedora default Stage 2 / U-Boot payload.
- Physically verify built-in keyboard arrow keys and Enter in GRUB on the J616s Fedora default install (plus Linux keyboard/trackpad adoption after boot).
