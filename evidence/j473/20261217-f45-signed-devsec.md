# Fedora 45 Device Security after the signed update on the Mac mini M2 (J473)

**Working on the default install, by CLI.** J473 got an ordinary signed `dnf upgrade` from the aurora Fedora 45 Testing repo, with no reboot and no sound. After it, the system fwupd daemon reports all 19 host security checks.

## Installed packages

J473 ran Fedora 45 on its default boot: kernel 7.3.0+ (image SHA-256 prefix `8797f7419806`), Aura `dev-8785b07e4bf4` (m1n1/boot.bin `a0c3b9cc`), stub 27.2, boot `74b71240`, SELinux enforcing, 0 failed units. Upgraded from the signed `aurora` repo only (gpgcheck on, no weak deps, kernel/Aura/U-Boot/Mesa/audio excluded; an exact-set dry run came first):

- fwupd 2.1.10-1.fc45.aurora4 (with fwupd-plugin-modem-manager and fwupd-plugin-uefi-capsule-data)
- gnome-control-center 51.1-1.fc45.aurora8 (with gnome-control-center-filesystem)

Stock Fedora `fwupd-2.1.10-1.fc45` reported HSI as not supported (code 10). See the [earlier J473 row](20261217-f45-device-security.md).

## Result

- `fwupdmgr security --force --json` on the system daemon: 20 attributes, **19 distinct identifiers**. Apple.Sep and Apple.Stage1Manifest are found; Uefi.BootserviceVars and Uefi.MemoryProtection are locked; IOMMU is enabled; Kernel.Tainted and Fwupd.Plugins are not tainted. The overall rating is `HSI:INVALID:arch[aarch64]`, as on the other Macs.
- The CLI view lists the same checks.
- The before and after state is identical: same boot, saved entry, boot_success 1, next entry empty, kernel and Stage 2 hashes, Enforcing, 0 failed units.
- Not captured on this Mac: an installed-Settings screenshot. J473 has no panel or HDMI sink attached, and Xvfb is not installed. The Settings package version is the same one J615 and J713 screenshotted.

The individual results describe what the system reports. They do not establish a verified boot chain: Secure Boot and the boot-chain checks are off by design and are tracked in the `secure-boot` and `boot-attestation` cells.

Raw capture: store `traces/ci/20261217-j473-f45-signed-devsec/234431/` (not tainted). Method: work/mac-j473/devsec-20261217/j473-devsec.sh (044ed985), under HANDSON GO HD-J473-DEVSEC-2345.
