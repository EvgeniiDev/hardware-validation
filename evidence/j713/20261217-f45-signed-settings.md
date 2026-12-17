# Fedora 45 Device Security after the signed update on the M4 Air 13

**Working on the default install.** After an ordinary `dnf upgrade` from the signed Fedora 45 Testing repo, the installed Settings app shows all 19 individual security checks. The overall rating is reported as unavailable, not failed. This is the signed-package retest that [the 15 December run](20261215-device-security.md) and [fedora-aurora #866](https://github.com/aurora-silicon/fedora-aurora/issues/866) asked for. It is the same method as [J615](../j615/20261217-f45-signed-settings.md).

## Installed packages

J713 ran Fedora 45 on its default boot: kernel 7.3.0+ (`07adaadd88ab`, image SHA-256 prefix `8797f7419806`), Aura `dev-8785b07e4bf4` (Stage 2 `322fcc45b02c`), stub 27.2, boot 34cc6dd8, SELinux enforcing, 0 failed units. These were upgraded with dnf from `https://aurorasilicon.org/fedora-aurora/45/testing/aarch64` (gpgcheck on) on 17 December 2026 at 22:57 AEDT, with kernel, Aura and update-aura packages excluded:

- fwupd 2.1.10-1.fc45.aurora4 (with its two plugins)
- gnome-control-center 51.1-1.fc45.aurora8

The same transaction also upgraded the Testing audio set (speakerguardd-v2 0.82, aurora-speaker-upgrade 0.48, aurora-audio 4.1-30, alsa-ucm-conf-aurora 10-15, PipeWire aurora6). Kernel, Aura, the saved boot entry and Stage 2 did not change. Nothing was rebooted.

## Result

- `fwupdmgr security --json` on the system daemon: 19 attributes with 19 distinct identifiers. The overall rating remains unavailable on arm64.
- Installed Settings (`gnome-control-center privacy device-security`, Xvfb 1040×1690, real system daemon): [screenshot](20261217-f45-signed-settings.png). It shows "Security Checks: No overall security rating is available", "Secure Boot is Off" and 19 rows that match the CLI. Linux swap (zram only) is Enabled. Secure Enclave driver and Stage 1 manifest hash are Found. Firmware updater and kernel are Not Tainted. Stage 2 signature and TPM v2.0 are Not Found. IOMMU and Locked MTD are Unknown. The rest are Not Enabled or Locked.
- Before and after state is identical: same boot, saved entry, kernel and Aura hashes, and fwupd returned to inactive. There is 1 kernel err line (aop_voicetrigger 'state not read', present at boot) and 1 AVC denial that was already there at boot (systemd-hostnamed unlinking default-hostname).

The individual results describe what the system reports. They do not establish a verified boot chain: Secure Boot and the boot-chain checks are off by design and are tracked in the `secure-boot` and `boot-attestation` cells.

Raw capture: store `traces/ci/20261217-j713-f45-signed/231522/` and `install-225724/` (not tainted). Method: work/mac-j713/devsec-20261217/check.sh, a port of the J615 signed check.
