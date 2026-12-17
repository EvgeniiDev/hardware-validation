# Fedora 45 Device Security after the signed update on the MacBook Air 13" M2 (J413)

**Working on the default install, by CLI.** J413 got an ordinary signed `dnf upgrade` from the aurora Fedora 45 Testing repo, with no reboot and no sound. After it, the system fwupd daemon reports all 19 host security checks.

## Installed packages

J413 ran Fedora 45 on its default boot: kernel 7.3.0+ (`07adaadd88ab`, image SHA-256 prefix `8797f7419806`), Aura Stage 2 `dev-8785b07e4bf4` (m1n1/boot.bin `96639195`), U-Boot `2026.07-g5c0d5fe1a222`, stub 27.2, boot `1eac53f6`, SELinux enforcing, 0 failed units. Upgraded from the signed `aurora` repo only (gpgcheck=1). A dry run first had to show exactly these five upgrades and nothing installed, removed or downgraded:

- fwupd 2.1.10-1.fc45.aurora4 (with fwupd-plugin-modem-manager and fwupd-plugin-uefi-capsule-data)
- gnome-control-center 51.1-1.fc45.aurora8 (with gnome-control-center-filesystem)

Before the upgrade J413 had stock `fwupd-2.1.10-1.fc45` and `gnome-control-center-51.1-1.fc45.aurora4`. The earlier temporary runtime build is in the [12-14 row](20261214-device-security.md).

## Result

- `fwupdmgr security --force --json` on the system daemon: 20 attributes, **19 distinct identifiers**. Apple.Sep and Apple.Stage1Manifest are found; Uefi.BootserviceVars and Uefi.MemoryProtection are locked; Kernel.Tainted and Fwupd.Plugins are not tainted; Kernel.Swap is enabled (zram). Apple.Stage2 and Tpm.Version20 are not found. Apple.BootChain, Apple.FullSecurity, Apple.CtrrPolicy, Linux.RootLuks, Kernel.Lockdown, Uefi.NxCompat, Uefi.SecureBoot and Bios.CapsuleUpdates are not enabled. Mtd.Locked (two entries) is not supported. The overall HSI rating stays unavailable on arm64.
- The CLI view lists the same checks.
- The boot pin passed three times (before, right before the upgrade, and after) with identical results: same boot, saved entry, boot_success 1, next entry empty, kernel and Stage 2 hashes, Enforcing, 0 failed units. The panel stayed dark.
- Not captured on this Mac: an installed-Settings screenshot (headless row). The Settings package version is the same one J615 and J713 screenshotted.

The individual results describe what the system reports. They do not establish a verified boot chain: Secure Boot and the boot-chain checks are off by design and are tracked in the `secure-boot` and `boot-attestation` cells.

Raw capture: store `traces/ci/20261218-j413-f45-signed-devsec/061636/` (not tainted). Method: work/mac-j413/devsec-20261218/j413-devsec.sh (v2 `2ed885fd`, a port of the J473 script), under HANDSON GO HD-J413-0616-DEVSEC.
