# GNOME Device Security on J473 (Mac mini M2) · 14 December 2026

Verified zero-reboot on saved default boot (`7.3.0-735485e60c8c-49092825627.1-aurora-edge`, Aura Stage 1 `1.0.0b20-179-gb8c198bd`, Stage 2 `dev-048369eb64c8`, U-Boot `2026.07-g5c0d5fe1a222`, stub `27.2`, Aurora Fedora Remix 45, `fwupd-2.1.10-1.fc45.aarch64`, `gnome-control-center-51.1-1.fc45.aurora4.aarch64`). SELinux stayed `Enforcing` throughout.

## Stock vs reviewed runtime build

- **Stock installed `fwupd-2.1.10-1.fc45`:** `systemd-detect-virt` reported `none`; `busctl call org.freedesktop.fwupd / org.freedesktop.fwupd GetHostSecurityAttrs` returned `HSI support not enabled` (`fwupdmgr security --json` returned `FwupdError` code 10).
- **Reviewed runtime build ([fedora-aurora#801](https://github.com/aurora-silicon/fedora-aurora/pull/801) `6eb441cc8f1d2735c81533c528d2bd5d0c4e9715`, staged in `/run/aurora-device-security` only):**
  - `HostSecurityId`: `HSI:INVALID:arch[aarch64] (v2.1.10)`
  - `GetHostSecurityAttrs`: **18 distinct HSI attribute IDs** (19 total entries, with two `org.fwupd.hsi.Mtd.Locked` `missing-data` entries collapsed in Settings):
    - `org.fwupd.hsi.Kernel.Swap`: `enabled` (`Linux swap (zram only)`)
    - `org.fwupd.hsi.Apple.Sep`: `found` (`Secure Enclave driver`)
    - `org.fwupd.hsi.Apple.Stage1Manifest`: `found` (`Stage 1 manifest hash`)
    - `org.fwupd.hsi.Fwupd.Plugins`: `not-tainted`
    - `org.fwupd.hsi.Kernel.Tainted`: `not-tainted`
    - `org.fwupd.hsi.Iommu`: `enabled` (12 DMA + 13 DMA-FQ groups)
    - `org.fwupd.hsi.Uefi.BootserviceVars`: `locked`
    - `org.fwupd.hsi.Uefi.MemoryProtection`: `locked`
    - `org.fwupd.hsi.Apple.BootChain`, `Apple.FullSecurity`, `Apple.CtrrPolicy`, `Linux.RootLuks`, `Kernel.Lockdown`, `Uefi.NxCompat`, `Uefi.SecureBoot`, `Bios.CapsuleUpdates`: `not-enabled`; `Apple.Stage2`: `not-found`; `Mtd.Locked` (x2): `not-supported` (`missing-data`).
  - **Live GNOME Settings (`privacy device-security`) on Wayland (`HDMI-A-1`, 1920x1080):** rendered cleanly with "Security Checks — No overall security rating is available", "Secure Boot is Off — UEFI Secure Boot is disabled", and the individual check rows.

## Restoration

Stopped temporary daemon, removed `/run/aurora-device-security`, and restarted stock `fwupd` (`active`). Confirmed saved default `/boot/vmlinuz-7.3.0-735485e60c8c-49092825627.1-aurora-edge`, `boot_success=1`, empty `next_entry`, `SELinux=Enforcing`, `0` failed units, `0` kernel errors, and `0` SELinux AVCs.

Row stays `partial` until packaged Fedora 45 RPMs from `fedora-aurora#801` are installed and re-verified on `j473`.
