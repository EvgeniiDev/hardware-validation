# Fedora 45 Device Security on the Mac mini M2 (J473) · 17 December 2026

The publisher-selected fwupd `2.1.10-1.fc45.aurora4` returned 19 distinct HSI checks on J473 when run from `/run`. The installed Fedora `fwupd-2.1.10-1.fc45` still reports that HSI is not supported. Nothing was installed and the Mac was not rebooted.

## Setup

J473 ran Fedora 45 on its saved default: kernel `7.3.0+` from `07adaadd88ab` (image SHA-256 prefix `8797f7419806`, BLS entry `7ebac7681f1a4c23b42161b9c58009ba-7.3.0+`), Aura `dev-8785b07e4bf4`, system and OS firmware 27.2, boot ID `2c175a0e`. Installed packages: `fwupd-2.1.10-1.fc45` and `gnome-control-center-51.1-1.fc45.aurora4`. Capture at 05:39 UTC.

The temporary daemon and CLI came from [Fedora 45 plan 49829879349](https://github.com/aurora-silicon/fedora-aurora/actions/runs/49829879349): artifact 16986327163, `fwupd-2.1.10-1.fc45.aurora4.aarch64.rpm` SHA-256 `ae34e9630db89943a49c8b0f1a1d4e2da9b89be30465a44a2e1db6e045f11f40`. The RPM hash was checked against the artifact manifest. The daemon, CLI and four fwupd libraries were byte-identical to the RPM payload, the same files used for the [J615 result](../j615/20261217-f45-settings.md). Their hashes were checked again on J473 before use.

HDMI, DP-1 and DP-2 were disconnected, so this row covers the system bus and CLI only. The Settings page was not opened and there is no screenshot.

## Stock compared with aurora4

| fwupd | `GetHostSecurityAttrs` | `HostSecurityId` | `fwupdmgr security --json` |
|---|---|---|---|
| Installed `2.1.10-1.fc45` | `HSI support not enabled` | property error | `FwupdError` 10, `Host Security ID (HSI) is not supported` |
| Temporary aurora4 from `/run` | 19 distinct IDs | `HSI:INVALID:arch[aarch64] (v2.1.10)` | 19 distinct IDs, 20 entries |

The D-Bus and CLI sets were identical. `Mtd.Locked` appears twice, both entries `not-supported` with `missing-data`.

| ID | Result | Plugin |
|---|---|---|
| `org.fwupd.hsi.Uefi.BootserviceVars` (HSI-1) | locked | uefi_capsule |
| `org.fwupd.hsi.Bios.CapsuleUpdates` (HSI-1) | not-enabled | uefi_esrt |
| `org.fwupd.hsi.Tpm.Version20` (HSI-1) | not-found | tpm |
| `org.fwupd.hsi.Iommu` (HSI-2) | enabled | iommu |
| `org.fwupd.hsi.Mtd.Locked` (HSI-2) | not-supported | mtd |
| `org.fwupd.hsi.Uefi.MemoryProtection` (HSI-3) | locked | uefi_mok |
| `org.fwupd.hsi.Kernel.Swap` | enabled | linux_swap |
| `org.fwupd.hsi.Apple.Sep` | found | apple_silicon |
| `org.fwupd.hsi.Apple.Stage1Manifest` | found | apple_silicon |
| `org.fwupd.hsi.Fwupd.Plugins` | not-tainted | core |
| `org.fwupd.hsi.Kernel.Tainted` | not-tainted | linux_tainted |
| `org.fwupd.hsi.Apple.BootChain` | not-enabled | apple_silicon |
| `org.fwupd.hsi.Apple.FullSecurity` | not-enabled | apple_silicon |
| `org.fwupd.hsi.Linux.RootLuks` | not-enabled | apple_silicon |
| `org.fwupd.hsi.Apple.Stage2` | not-found | apple_silicon |
| `org.fwupd.hsi.Apple.CtrrPolicy` | not-enabled | apple_silicon |
| `org.fwupd.hsi.Kernel.Lockdown` | not-enabled | linux_lockdown |
| `org.fwupd.hsi.Uefi.NxCompat` | not-enabled | uefi_mok |
| `org.fwupd.hsi.Uefi.SecureBoot` | not-enabled | uefi_capsule |

The aggregate is `HSI:INVALID`, so the overall rating is unavailable. Individual results do not mean the boot chain is verified. The 14 December run of the older #801 build `6eb441cc` returned 18 IDs. This run also lists `Tpm.Version20` (not found).

## Restore

The stock `fwupd.service` was active before the run. It was stopped while the temporary daemon owned `org.freedesktop.fwupd`, then started again (`active`). The process check confirmed that the system bus owner ran from `/run`. `/run/aurora-device-security-j473` was removed. Every recorded value matched before and after the run: boot ID, kernel and image hash, saved entry, `boot_success=1`, empty `next_entry`, SELinux `Enforcing`, 0 failed units, installed package versions, and 0 kernel errors this boot. The boot's one earlier AVC denial was unchanged. The run window had no kernel errors and no AVC denials.

## Status

Partial. The signed Fedora 45 Testing repository does not yet ship the patched fwupd, so the installed package has not been tested. [Fedora 866](https://github.com/aurora-silicon/fedora-aurora/issues/866) tracks this. After publication, install the signed pair with an ordinary update and recheck the installed daemon and Settings. Raw captures are in the lab store at `traces/ci/20261217-j473-f45-device-security/` (method: `run.sh` and `devsec.sh`).
