# Fedora 45 Device Security after the signed update on the M3 Air 15

**Working on the default install.** After an ordinary `dnf upgrade` from the signed Fedora 45 Testing repo, the installed Settings app shows all 19 individual security checks, and the overall rating is reported as unavailable instead of failed. This is the retest that [fedora-aurora #866](https://github.com/aurora-silicon/fedora-aurora/issues/866) and the [16 December comparison](20261217-f45-settings.md) asked for.

## Installed packages

J615 ran Fedora 45 on its default boot: kernel 7.3.0+ (`07adaadd88ab`, image SHA-256 prefix `8797f7419806`), Aura `dev-8785b07e4bf4` (`35147ed8e0be`), stub 27.2, boot a4fa852c, SELinux enforcing, 0 failed units. Installed with dnf from `https://aurorasilicon.org/fedora-aurora/45/testing/aarch64` on 17 December 2026, 22:4x AEDT:

- fwupd 2.1.10-1.fc45.aurora4 (with its two plugins)
- gnome-control-center 51.1-1.fc45.aurora8

Kernel, Aura and boot entries were not changed.

## Result

- `fwupdmgr security --force --json` on the system daemon: 19 attributes with 19 distinct identifiers. The aggregate is `HSI:INVALID:arch[aarch64] (v2.1.10)`, so the overall rating remains unavailable on arm64.
- Installed Settings (`gnome-control-center privacy device-security`, Xvfb 1040×1690, real system daemon): [screenshot](20261217-f45-signed-settings.png). It shows "Security Checks: No overall security rating is available", "Secure Boot is Off", and 19 rows. The rows match the CLI: zram swap Enabled, Secure Enclave driver Found, Stage 1 manifest hash Found, firmware updater and kernel Not Tainted, Stage 2 signature Not Found, TPM v2.0 Not Found, IOMMU and Locked MTD Unknown, and the rest Not Enabled or Locked.
- The before and after state is identical: same boot, saved entry, kernel and Aura hashes, 1 kernel err line (the dockchannel-hid line that is on every boot), and 1 AVC denial that was already there at boot (power-profiles-daemon reading passwd).

The individual results describe what the system reports. They do not establish a verified boot chain: Secure Boot and the boot-chain checks are still off by design, and those are tracked in the `secure-boot` and `boot-attestation` cells.

Raw capture: store `traces/ci/20261217-j615-f45-signed/224623/` (not tainted). Method: work/mac-j615/f45-signed-20261217/check.sh, a fork of the 16 December installed-control script.
