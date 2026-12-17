# J873g USB Bootloader Keyboard (U-Boot & GRUB)

- **Date:** 2026-12-17
- **Machine:** Apple Mac mini M6 (`apple,j873g`, T8152), system firmware `27.2`
- **Bootloader:** `aura 1.0.0b21.3-ga50b4a4c / U-Boot 2026.07-g7121482ea498` (merged [u-boot#139](https://github.com/aurora-silicon/u-boot/pull/139)) and `aura 1.0.0b22-40-g340fb12f / U-Boot 2026.07-gab9e32232fdf` (merged `main` carrying `#137`, `#139`, `#141`)
- **Kernel:** `7.3.0-10-aurora` (`7.3.0-17`, Debian Aurora Testing, `0` failed units)

## Result

- External USB-C keyboard (`Keychron K1`, `05ac:024f`) plugged into the front-left USB-C port behind the internal Apple USB 2.0 hub (`05ac:800f`) registered cleanly in U-Boot before EFI handoff across two independent boots:
  - `7121482ea498`: `/proc/device-tree/bootstage/` recorded `usb_start` (`9371310`) -> `usb_kbd` (`14845420`) -> `efi_install_fdt` (`15795463`).
  - `ab9e32232fdf`: `/proc/device-tree/bootstage/` recorded `usb_start` (`11851715`) -> `usb_kbd` (`17329932`) -> `efi_install_fdt` (`18275725`).
- Linux `7.3.0-10-aurora` cleanly enumerated `05ac:024f` (`Keychron K1`) behind `05ac:800f` on Bus 007 with `0` failed systemd units.
