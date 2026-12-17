# Device Security on K114s with Signed Fedora 44 Testing Packages (2026-12-17)

On 17 December 2026 the MacBook Pro 14" M5 Pro OLED (`k114s`, T6050, Fedora 44) upgraded the five signed Device Security packages from the Aurora Fedora 44 Testing repository (`testing-20261217.1`, `gpgcheck=1`) on its saved default boot (`7.3.0+`, `07adaadd88ab` / Stage 2 `dev-8785b07e4bf4`, boot `407fcf7d-1b6d-44f1-bcc3-9e1c1262ee54`) with zero reboot and zero kernel, Stage 2, Mesa, or audio changes:

- `fwupd-2.1.10-1.fc44.aurora4.aarch64`
- `fwupd-plugin-modem-manager-2.1.10-1.fc44.aurora4.aarch64`
- `fwupd-plugin-uefi-capsule-data-2.1.10-1.fc44.aurora4.aarch64`
- `gnome-control-center-50.4-1.fc44.aurora7.aarch64`
- `gnome-control-center-filesystem-50.4-1.fc44.aurora7.noarch`

## Verification

- `fwupdmgr security --force --json` reported **19 `SecurityAttributes` across 19 unique AppstreamIds** (zero duplicates):
  - `org.fwupd.hsi.Apple.Sep`: `found`
  - `org.fwupd.hsi.Apple.Stage1Manifest`: `found`
  - `org.fwupd.hsi.Uefi.BootserviceVars`: `locked`
  - `org.fwupd.hsi.Uefi.MemoryProtection`: `locked`
  - `org.fwupd.hsi.Iommu`: `enabled`
  - `org.fwupd.hsi.Kernel.Swap`: `enabled`
  - `org.fwupd.hsi.Fwupd.Plugins`: `not-tainted`
  - `org.fwupd.hsi.Kernel.Tainted`: `not-tainted`
  - Remaining 11 attributes reported expected non-enforced / not-applicable default states (`Apple.BootChain`, `Apple.FullSecurity`, `Apple.CtrrPolicy`, `Apple.Stage2`, `Linux.RootLuks`, `Kernel.Lockdown`, `Uefi.NxCompat`, `Uefi.SecureBoot`, `Bios.CapsuleUpdates`, `Tpm.Version20`, `Mtd.Locked`).
- Paired with the earlier offscreen GNOME Settings UI check on K114s (`evidence/k114s/20261215-device-security.md`) showing all 19 distinct checks rendered cleanly without a numeric HSI rating.
- System state before and after remained identical: boot `407fcf7d-1b6d-44f1-bcc3-9e1c1262ee54`, `uname -r = 7.3.0+`, `/boot/vmlinuz-7.3.0+` (`8797f741…`) and `/boot/efi/m1n1/boot-ctxr.bin` (`78f374d3…`) unchanged, `saved_entry=70e36b2b…-7.3.0+`, `boot_success=1`, `next_entry=` empty, `Enforcing`, `0` failed units, eDP DPMS `Off`, keyboard and logo backlights `0`.
- Also read back the lab GNOME Software lockdown (`/etc/dconf/db/local.d/99-aurora-lab-no-autoupdate` + lock, `No offline transaction is stored`, `/system-update` absent).
