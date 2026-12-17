# J813 Internal Bootloader Keyboard (U-Boot & GRUB)

- **Date:** 2026-12-16 (verified on merged [u-boot#133](https://github.com/aurora-silicon/u-boot/pull/133))
- **Machine:** Apple MacBook Air 13" M5 (`apple,j813`, T8142), system firmware 27.2
- **Bootloader:** `aura 1.0.0b21.3 / U-Boot 2026.07-g6d88db74b3d5` ([u-boot#133](https://github.com/aurora-silicon/u-boot/pull/133), packaged in `debian-aurora#164`)
- **Kernel:** `7.3.0-aurora-6538+` (`91995d4cfaff`, carrying `linux#6264`)

## Result

- Built-in ASC4/MTP keyboard physically navigated the GRUB menu (Up/Down arrow keys + Enter) and booted into Linux.
- Linux adopted the retained MTP RTKit session cleanly (`rtkit-helper 394600000.mtp: adopted the running RTKit session (3 retained buffers)`), all 5 HID interfaces came up cleanly, and both internal keyboard and trackpad worked in Linux with `0` failed units.
