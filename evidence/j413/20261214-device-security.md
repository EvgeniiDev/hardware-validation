# GNOME Device Security on J413 (MacBook Air 13" M2) · 14 December 2026

Verified zero-reboot on saved default boot (`7.3.0-735485e60c8c-49092825627.1-aurora-edge`, Aura Stage 1 `1.0.0b20-179-gb8c198bd`, Stage 2 `dev-048369eb64c8`, U-Boot `2026.07-g5c0d5fe1a222`, stub `27.2`, Aurora Fedora Remix 45, `fwupd-2.1.10-1.fc45.aarch64`, `gnome-control-center-51.1-1.fc45.aurora4.aarch64`). SELinux stayed `Enforcing` throughout.

## Stock vs reviewed runtime build

- **Stock installed `fwupd-2.1.10-1.fc45`:** `systemd-detect-virt` reported `none`; `busctl call org.freedesktop.fwupd / org.freedesktop.fwupd GetHostSecurityAttrs` returned `HSI support not enabled`, and `fwupdmgr security --json` returned `FwupdError` code `10` (`Host Security ID (HSI) is not supported`).
- **Reviewed runtime build ([fedora-aurora#802](https://github.com/aurora-silicon/fedora-aurora/pull/802) `6a59db3b53f4792468bb1d5796e8a521c8a520ac`, `fwupd-2.1.10-1.fc45.aurora2.aarch64.rpm` + `gnome-control-center-51.1-1.fc45.aurora6.aarch64.rpm`, staged in `/run/aurora-device-security` only):**
  - `HostSecurityId`: `HSI:INVALID:arch[aarch64] (v2.1.10)`
  - `fwupdmgr security --json`: **19 distinct HSI attribute IDs** (20 total entries, with two `org.fwupd.hsi.Mtd.Locked` `missing-data` entries):
    - `org.fwupd.hsi.Kernel.Swap`: `enabled` (`Linux swap (zram only)`)
    - `org.fwupd.hsi.Apple.Sep`: `found` (`Secure Enclave driver`)
    - `org.fwupd.hsi.Apple.Stage1Manifest`: `found` (`Stage 1 manifest hash`)
    - `org.fwupd.hsi.Fwupd.Plugins`: `not-tainted`
    - `org.fwupd.hsi.Kernel.Tainted`: `not-tainted`
    - `org.fwupd.hsi.Uefi.BootserviceVars`: `locked` (HSI-1)
    - `org.fwupd.hsi.Uefi.MemoryProtection`: `locked` (HSI-3)
    - `org.fwupd.hsi.Apple.BootChain`, `Apple.FullSecurity`, `Apple.CtrrPolicy`, `Linux.RootLuks`, `Kernel.Lockdown`, `Uefi.NxCompat`, `Uefi.SecureBoot`, `Bios.CapsuleUpdates`: `not-enabled`
    - `org.fwupd.hsi.Apple.Stage2`, `Tpm.Version20`: `not-found`
    - `org.fwupd.hsi.Iommu`: `missing-data` (`Unknown`)
    - `org.fwupd.hsi.Mtd.Locked` (x2): `not-supported` (`missing-data`)
  - Staged `gnome-control-center 51.1` (`51.1-1.fc45.aurora6`) executable ran cleanly (`--version` OK); headless SSH verification (GUI panel rendering checked on signed package install).

## Restoration

Stopped temporary daemon, removed `/run/aurora-device-security`, and restored stock `fwupd` state (`inactive`). Confirmed saved default `/boot/vmlinuz-7.3.0-735485e60c8c-49092825627.1-aurora-edge`, `boot_success=1`, empty `next_entry`, `SELinux=Enforcing`, `0` failed units, `0` new kernel errors, and `0` new SELinux AVCs.

Row stays `partial` until signed Fedora 45 RPMs from `fedora-aurora#802` / `fedora-aurora#805` are installed and re-verified on `j413`.
