# J274 USB Bootloader Keyboard (U-Boot & GRUB)

- **Date:** 2026-12-17
- **Machine:** Apple Mac mini M1 (`apple,j274`, T8103), system firmware 27.2
- **Bootloader:** `aura 1.0.0b21-g500e5111 / U-Boot 2026.07-g1f58cfba1a48` (merged [u-boot#137](https://github.com/aurora-silicon/u-boot/pull/137))
- **Kernel:** `7.3.0-10-aurora` (`0` failed units)

## Result

- Both USB-C (`Keychron K1`, `05ac:024f`) and rear PCIe FL1100 USB-A (`0x1b73:0x1100`: `Razer Viper 8KHz` `1532:0091` + USB KVM keyboard `1d6b:0104`) enumerated cleanly in U-Boot `usb tree` with zero xHCI timeouts.
- Verified interactive typing in U-Boot (`usb tree`, `boot`) and full GRUB 2.14-5 menu navigation (`Down` -> `Advanced options`, `Up`, `Enter`) on **both** the USB-C Keychron K1 (physical) and the rear PCIe USB-A KVM keyboard (keyboard #3 behind Keychron + Razer) on the same boot, followed by clean `ExitBootServices` handoff into Debian (`0` failed units).
