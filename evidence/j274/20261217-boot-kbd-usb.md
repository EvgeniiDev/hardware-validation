# J274 USB Bootloader Keyboard (U-Boot & GRUB)

- **Date:** 2026-12-17
- **Machine:** Apple Mac mini M1 (`apple,j274`, T8103), system firmware 27.2
- **Bootloader:** `aura 1.0.0b21-g500e5111 / U-Boot 2026.07-g1f58cfba1a48` (merged [u-boot#137](https://github.com/aurora-silicon/u-boot/pull/137))
- **Kernel:** `7.3.0-10-aurora` (`0` failed units)

## Result

- Both USB-C (`Keychron K1`, `05ac:024f`) and rear PCIe FL1100 USB-A (`0x1b73:0x1100`: `Razer Viper 8KHz` `1532:0091` + USB KVM keyboard `1d6b:0104`) enumerated cleanly in U-Boot `usb tree` with zero xHCI timeouts.
- Verified interactive typing in U-Boot (`usb tree`, `boot`) and full GRUB 2.14-5 menu navigation (`Down` -> `Advanced options`, `Up`, `Enter`) on **both** the USB-C Keychron K1 (physical) and the rear PCIe USB-A KVM keyboard (keyboard #3 behind Keychron + Razer) on the same boot, followed by clean `ExitBootServices` handoff into Debian (`0` failed units).

## Separate bootstage trials on 18 December AEDT

The contributor reported two additional J274 boots with firmware 27.2, Aura `1.0.0b20-gfaaeed17` and Debian Aurora Testing `7.3.0-10-aurora`. Both reached Linux with zero failed systemd units.

- [U-Boot #139](https://github.com/aurora-silicon/u-boot/pull/139#issuecomment-7817662729) at `7121482ea498dbf99a13bfbd8bce91a74a68f3fa` recorded `usb_start` at `0x005d922e`, `usb_kbd` at `0x007b2b12` and `efi_install_fdt` at `0x00988362`. The marker confirms keyboard registration before EFI. It does not identify which attached device registered first.
- [U-Boot #138](https://github.com/aurora-silicon/u-boot/pull/138#issuecomment-7817716860) at `a984c9e04e7729e1811755f403792fabee1c0d14` recorded USB startup before EFI. Linux enumerated the Keychron, KVM and Razer. The Razer presented a non-boot keyboard at interface 1 and a boot keyboard at interface 2. This report leaves U-Boot input from a boot keyboard on interface 1 unverified.

The interactive GRUB result above belongs to the earlier #137 build.
