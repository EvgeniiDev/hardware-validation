# J316s Device Security after the signed Fedora 45 update

**Working on the default install.** After an ordinary package update from the Aurora Fedora 45 Testing repo, fwupd reports the HSI checks and the installed Settings app shows all 19 individual security checks. This closes the J316s part of [fedora-aurora#866](https://github.com/aurora-silicon/fedora-aurora/issues/866) (previously [partial](20261217-device-security-recheck.md)).

## Setup

- Mac: J316s (MacBook Pro 16" M1 Pro), headless, system firmware 27.2, saved default boot: kernel 7.3.0+ (EDGE 07adaadd88ab, vmlinuz `8797f741`), Aura dev-8785b07e4bf4 (boot.bin `0096324e`), boot `741dd097`, SELinux enforcing, 0 failed units.
- On 17 December 2026 at 23:39 AEDT, installed from `https://aurorasilicon.org/fedora-aurora/45/testing/aarch64` with no reboot:
  - fwupd 2.1.10-1.fc45.aurora4 (with its plugins), replacing Fedora's 2.1.10-1.fc45
  - gnome-control-center 51.1-1.fc45.aurora8, replacing aurora4
- The kernel, Aura, saved entry (`aurora-ref-7.3.0+`), `boot_success=1` and the empty `next_entry` were the same before and after.

## Result

- Before: `fwupdmgr security --json` returned `FwupdError 10: Host Security ID (HSI) is not supported`.
- After: the system daemon returns 20 attributes over D-Bus and the CLI (`Locked MTD` appears twice). The results are: Secure Enclave driver Found, Stage 1 manifest hash Found, firmware updater and kernel Not Tainted, Stage 2 signature Not Found, TPM v2.0 Not Found, IOMMU Enabled, UEFI Bootservice Variables and Memory Protection Locked, and the rest Not Enabled, Not Locked or Not Encrypted.
- Installed Settings (`gnome-control-center privacy device-security` on Xvfb 1040x1690 against the real system daemon; [screenshot](20261217-device-security-signed.png)): "No overall security rating is available", "Secure Boot is Off" and 19 rows. These match J615 ([J615 evidence](../j615/20261217-f45-signed-settings.md)).

These are the values the system reports. They do not show a verified boot chain: secure boot and boot attestation are tracked in their own cells.

Raw capture: store `traces/installer/20261217-j316s-866-device-security/` (not tainted). The method is MAC-J615's offscreen runtime, run unchanged except for the /run path.
