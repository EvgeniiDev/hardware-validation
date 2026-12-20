# J473 saved boot checks, 18 December 2026

Read-only checks on the M2 mini after restoring the default Fedora installation. The 27.2 stub booted Linux `07adaadd88ab` (`7.3.0+`, image SHA-256 prefix `8797f741980601da`) with Aura `dev-8785b07e4bf4` (saved image prefix `a0c3b9cc41846dd8`). Boot `bd552f7d` had boot success 1, no next entry, SELinux enforcing and zero failed units.

## Secure boot

The device tree at `chosen/aurora,boot-security` contained five measurement nodes. The reported values were `stage1-flavour=dev`, `flavour=dev`, `policy=off`, `state=unverified` and `uefi-secure-boot=off`. Kernel lockdown selected `none`. Measurement is available. Enforcement remains open under [platform 57](https://github.com/aurora-silicon/aurora-platform/issues/57). This default readback leaves earlier enforcing trials intact.

## USB keyboard

The seven device tree bootstage names, in index order, were `efi_install_fdt`, `main_loop`, `dm_r`, `board_init_r`, `dm_f`, `board_init_f` and `reset`. There was no `usb_start` marker. This is a different image from the [U-Boot 118 trial](https://github.com/aurora-silicon/u-boot/pull/118#issuecomment-7726971232), which booted with USB hubs and Bluetooth intact. No keys were pressed. Direct and docked wired keyboard navigation in GRUB still needs [physical verification](https://github.com/aurora-silicon/hardware-validation/issues/169).

For the [initialization check](https://github.com/aurora-silicon/hardware-validation/issues/169#issuecomment-7817521086),
leave one wired keyboard connected from before boot through Linux registration.
Run `python3 tools/usb_keyboard.py direct` or `python3 tools/usb_keyboard.py dock`
on that boot and record the exact candidate revisions alongside the output.
The tool reads the live U-Boot mark and Linux input devices. The mark carries
no keyboard identity, so changing devices invalidates the comparison. Record
actual GRUB selection movement separately for each path.
