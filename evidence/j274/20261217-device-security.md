# J274 Device Security (Debian Aurora Testing)

- **Date:** 2026-12-17
- **Machine:** Apple Mac mini M1 (`apple,j274`, T8103), system firmware 27.2
- **Kernel:** `7.3.0-10-aurora` (`0` failed units), `aura 1.0.0b21-g500e5111 / U-Boot 2026.07-g1f58cfba1a48`
- **Packages (`debian-aurora/testing`):** `fwupd 2.1.10-1+aurora2`, `gnome-control-center 1:51.1-2+aurora6`

## Result

- `fwupdmgr security --force --json` returned **18** `SecurityAttributes` including all 6 Apple Silicon HSI attributes (`org.fwupd.hsi.Apple.Sep=found`, `Apple.Stage1Manifest=found`, `Apple.BootChain`, `Apple.FullSecurity`, `Apple.Stage2`, `Apple.CtrrPolicy`, plus `Iommu=enabled`, `Kernel.Lockdown`, `Uefi.SecureBoot`).
- `gnome-control-center privacy device-security` rendered offscreen (`xvfb-run 1040x1690`, real system `fwupd` daemon; [screenshot](20261217-device-security.png)) showing "No overall security rating is available", "Secure Boot is Off", and the individual Apple Silicon and Linux security check rows.
