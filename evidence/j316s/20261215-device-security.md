# GNOME Device Security on J316s (MacBook Pro 16" M1 Pro) · 15 December 2026

Verified zero-reboot on saved default boot (`7.3.0-488bd03352d9-49145209430.1-aurora-edge`, `boot_id=016c5563-1e13-4aa0-97eb-883d98331ef8`, Aura Stage 1 `1.0.0b20-179-gb8c198bd`, Stage 2 `dev-0b0660152462`, `aurora,os-fw-version=27.2`, `aurora,system-fw-version=27.2`, Aurora Fedora Remix 45, `fwupd-2.1.10-1.fc45.aarch64`, `gnome-control-center-51.1-1.fc45.aurora4.aarch64`). SELinux stayed `Enforcing` throughout.

## Stock vs reviewed runtime build

- **Stock installed `fwupd-2.1.10-1.fc45`:** `systemd-detect-virt` reported `none`; `busctl call org.freedesktop.fwupd / org.freedesktop.fwupd GetHostSecurityAttrs` returned `HSI support not enabled`, and `fwupdmgr security --json` returned `FwupdError` code `10` (`Host Security ID (HSI) is not supported`).
- **Reviewed runtime build ([fedora-aurora#802](https://github.com/aurora-silicon/fedora-aurora/pull/802) `6a59db3b53f4792468bb1d5796e8a521c8a520ac`, F45 reviewed binaries staged solely in `/run/aurora-device-security`):**
  - `fwupdmgr security --json`: **18 distinct HSI attribute IDs** (19 total `SecurityAttributes`, with two `org.fwupd.hsi.Mtd.Locked` entries):
    - `org.fwupd.hsi.Apple.Sep`: `found` (`Secure Enclave driver`)
    - `org.fwupd.hsi.Apple.Stage1Manifest`: `found` (`Stage 1 manifest hash`)
    - `org.fwupd.hsi.Fwupd.Plugins`: `not-tainted`
    - `org.fwupd.hsi.Kernel.Tainted`: `not-tainted`
    - `org.fwupd.hsi.Iommu`: `enabled` (HSI-2)
    - `org.fwupd.hsi.Uefi.BootserviceVars`: `locked` (HSI-1)
    - `org.fwupd.hsi.Uefi.MemoryProtection`: `locked` (HSI-3)
    - `org.fwupd.hsi.Kernel.Swap`: `not-encrypted`
    - `org.fwupd.hsi.Apple.BootChain`, `Apple.FullSecurity`, `Apple.CtrrPolicy`, `Linux.RootLuks`, `Kernel.Lockdown`, `Uefi.NxCompat`, `Uefi.SecureBoot`, `Bios.CapsuleUpdates`: `not-enabled`
    - `org.fwupd.hsi.Apple.Stage2`: `not-found`
    - `org.fwupd.hsi.Mtd.Locked` (x2): `not-locked` (HSI-2)
  - Staged `gnome-control-center 51.1` executable ran cleanly (`--version` OK); headless SSH verification (GUI panel rendering checked on signed package install).

## Restoration

Stopped temporary daemon, removed `/run/aurora-device-security`, and restored stock `fwupd.service` (`active`). Confirmed unchanged `boot_id=016c5563-1e13-4aa0-97eb-883d98331ef8`, `saved_entry=aurora-j316s-edge-488bd033`, `boot_success=1`, empty `next_entry`, `SELinux=Enforcing`, `0` failed units, `0` new SELinux AVCs (`0 -> 0`), and `0` new kernel errors (`0 -> 0`).

Row stays `partial` until signed Fedora 45 RPMs from `fedora-aurora#802` / `fedora-aurora#805` are installed and re-verified on `j316s`.
