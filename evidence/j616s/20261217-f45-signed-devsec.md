# J616s Fedora 45 Device Security after the signed update

**Working on the default install.** After an ordinary `dnf5` upgrade from the signed Fedora 45 Testing repository, `fwupd` reports all 19 distinct Host Security ID (HSI) checks on the live system daemon and the matching signed `gnome-control-center` package is installed with zero verification drift. This closes the J616s part of [fedora-aurora#866](https://github.com/aurora-silicon/fedora-aurora/issues/866) (previously [partial](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/20261214-device-security.md), where the PR #802 binaries were verified temporarily on J616s under Xvfb).

## Setup

- Mac: J616s (MacBook Pro 16" M4 Pro, T6040), system and OS firmware 27.2, saved default Fedora 45 boot: kernel `7.3.0+` (EDGE `07adaadd88ab`, `vmlinuz-7.3.0+` SHA-256 `8797f7419806`), Aura Stage 1 `1.0.0b20-179-gb8c198bd`, Stage 2 `dev-8785b07e4bf4` (`boot-ctxr.bin` SHA-256 `a8729cf9c99b`), boot `80d1eff9`, SELinux `Enforcing`, 0 failed units, night mode (`eDP-1` DPMS `Off`, `apple::kbd_backlight` `0`, AC `1` 100%).
- On 17 December 2026 at 23:46 AEDT (HANDSON GO `HD-J616S-DEVSEC-2347`, no reboot, silent, dark), upgraded exactly 5 signed packages from `https://aurorasilicon.org/fedora-aurora/45/testing/aarch64` (`gpgcheck=1`, `--disablerepo='*' --enablerepo=aurora --setopt=install_weak_deps=False`):
  - `fwupd-2.1.10-1.fc45.aurora4.aarch64`
  - `fwupd-plugin-modem-manager-2.1.10-1.fc45.aurora4.aarch64`
  - `fwupd-plugin-uefi-capsule-data-2.1.10-1.fc45.aurora4.aarch64`
  - `gnome-control-center-51.1-1.fc45.aurora8.aarch64`
  - `gnome-control-center-filesystem-51.1-1.fc45.aurora8.noarch`
- `rpm -V fwupd gnome-control-center` returned clean. Kernel, Aura Stage 2, `saved_entry` (`d00050d0adac442e80636d5a96d20cd4-7.3.0+`), `boot_success=1`, and empty `next_entry` were identical before and after.

## Result

- **Before (`fwupd-2.1.10-1.fc45`):** `fwupdmgr security --force --json` returned `FwupdError 10: Host Security ID (HSI) is not supported`.
- **After (`fwupd-2.1.10-1.fc45.aurora4`):** `fwupdmgr security --force --json` returned **20 SecurityAttributes across 19 unique AppstreamIds** (`org.fwupd.hsi.Mtd.Locked` appears twice, matching J316s and J700; aggregate `HSI:INVALID:arch[aarch64] (v2.1.10)`):
  - `org.fwupd.hsi.Apple.Sep`: `found`
  - `org.fwupd.hsi.Apple.Stage1Manifest`: `found`
  - `org.fwupd.hsi.Iommu`: `enabled`
  - `org.fwupd.hsi.Kernel.Swap`: `enabled` (zram only)
  - `org.fwupd.hsi.Uefi.BootserviceVars`: `locked`
  - `org.fwupd.hsi.Uefi.MemoryProtection`: `locked`
  - `org.fwupd.hsi.Fwupd.Plugins`, `org.fwupd.hsi.Kernel.Tainted`: `not-tainted`
  - `org.fwupd.hsi.Apple.Stage2`, `org.fwupd.hsi.Tpm.Version20`: `not-found`
  - `org.fwupd.hsi.Mtd.Locked`: `not-supported` (x2)
  - `org.fwupd.hsi.Apple.BootChain`, `Apple.FullSecurity`, `Apple.CtrrPolicy`, `Linux.RootLuks`, `Kernel.Lockdown`, `Uefi.NxCompat`, `Uefi.SecureBoot`, `Bios.CapsuleUpdates`: `not-enabled`
- `fwupd.service` was restored to `inactive` after verification. Post-check matched all pins: same `boot_id` (`80d1eff9`), `Enforcing`, `0` failed units, `KERR=2` (unchanged from before), `AVC_DENIED=0`, `eDP-1` Off, `kbd_backlight=0`.
- Note: GNOME Settings UI was not re-captured via Xvfb in this zero-reboot CLI run; the signed `gnome-control-center-51.1-1.fc45.aurora8` RPM carries the same panel changes previously verified on J616s under Xvfb ([20261214-device-security.md](../20261214-device-security.md)) and on signed F45 Testing on J615/J713/J316s.

These attributes reflect what the running system reports; Secure Boot and boot attestation remain tracked in their own cells.

Raw capture: store `traces/ci/20261217-j616s-f45-signed-devsec/234632/` (not tainted).
