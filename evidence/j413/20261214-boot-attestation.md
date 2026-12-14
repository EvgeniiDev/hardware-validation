# j413 saved Linux boot attestation · 14 December 2026

**Unavailable on this boot.** No monitor TPM, TPM device or TCG event log was available for a fresh quote. No verifier decision was possible. This check covers the installed boot only. It preserves separate guarded secure-boot trials.

Read-only checks used uname, the chosen device tree properties, EFI variable bytes after the four-byte attributes, securityfs, kernel module parameters, sysctl and IOMMU group types.

| Check | Observation |
| --- | --- |
| Running kernel | 7.3.0-735485e60c8c-49092825627.1-aurora-edge |
| Stage 1 | 1.0.0b20-179-gb8c198bd |
| Stage 2 | dev-048369eb64c8 |
| Trial marker and TPM guest property | Both absent |
| SecureBoot / SetupMode | 0 / 1 |
| Lockdown | [none] integrity confidentiality |
| Module signature enforcement | N |
| kexec_load_disabled | 0 |
| IOMMU groups | 11 DMA, 12 DMA-FQ, 1 identity |
| /dev/sep-key | present |
| /dev/tpm0 and binary_bios_measurements | Both absent |
| SELinux / failed units / next entry | Enforcing / 0 / empty |

Group types alone do not establish isolation of the monitor. A SEP device node alone does not establish custody of a TPM key. [Secure boot tracking](https://github.com/aurora-silicon/aurora-platform/issues/57).

## Client behavior on the saved kernel

Ran the [quote client at 011c6a8](https://github.com/aurora-silicon/aurora-platform/blob/011c6a8012eee031207f2675930e837a14f5e49f/attestation/aurora-quote) with the system Python in isolated mode. The resource manager and firmware log were absent. The client printed `TPM or firmware log unavailable` and exited 1 before requesting a challenge. There was no quote or verifier verdict. The saved kernel matched the running kernel, with SELinux enforcing, zero failed units and no pending boot.

## Trial readiness on saved Linux

Read-only follow-up on 14 December 2026 between 15:34 and 15:36 AEDT. Both chosen EFI partition names resolved to the same mounted ESP. Checked the backing device against the mount and used statvfs for free space. Read the watchdog policy through sysfs and the system manager. The watchdog device stayed unopened by this check.

| Check | Observation |
| --- | --- |
| OS firmware version reported by Aura | 27.2 |
| Named ESP free / capacity in bytes | 207028224 / 524288000 |
| Trial marker, trial payload and isolated EFI directory | All absent |
| Watchdog state / timeout | inactive / 30 seconds |
| Watchdog handle_boot_enabled / open_timeout | Y / 0 |
| System manager runtime watchdog interval | 0 |
| Running kernel matches default / SELinux / failed units / next entry | Yes / Enforcing / 0 / empty |

No trial was armed. No reboot or recovery test took place. The [watchdog core](https://github.com/aurora-silicon/linux/blob/735485e60c8cc28bd195ea846793cd54a53c916c/drivers/watchdog/watchdog_dev.c#L70-L74) has no first-open deadline with this setting. Recovery through a Linux or network stall remains unverified.

## Installed UKI inputs on 14 December

The saved kernel image is 69,585,408 bytes and the matching initramfs is 54,308,115 bytes. The named EFI system partition had 207,028,224 free bytes. The TPM device and firmware log remain absent. The running kernel matched the saved default with SELinux Enforcing, no next entry and zero failed units.

A native [aurora-platform 4d7812a5e2f9](https://github.com/aurora-silicon/aurora-platform/commit/4d7812a5e2f9d7c16ec289ac5d620fab31be5891) run used an isolated temporary root in memory, the installed ARM64 stub and an ephemeral db certificate from OpenSSL. The CLI built and verified a 124,033,032-byte signed UKI with ukify, sbsign and sbverify. SHA-256 comparisons matched the embedded kernel and initramfs to both source files. The synthetic command line included integrity lockdown, forced module signing, kexec disabled and IOMMU passthrough off.

One cluster-rounded output would leave 82,993,152 bytes before directory overhead, rollback or any other staging needs. This is a size estimate. The test removed its keys and images and never published to the ESP or booted the UKI. No evidence of installed enforcement or remote acceptance follows.

### External UKI source in an isolated root

Two copies of the measured signed UKI, rounded to EFI allocation units, would exceed available space by 41,041,920 bytes before any saved loader, directory growth or rollback reserve. With [aurora-platform 4d7812a5e2f9](https://github.com/aurora-silicon/aurora-platform/pull/73), a second native run put the signed UKI outside a mock ESP using the explicit output option. Two enable and disable cycles using that source each verified the copied UKI, checked the temporary configuration and restored a placeholder loader byte for byte. There was no second UKI in the mock ESP. All test files were removed.

The automatic kernel update hook still needs separate coverage. The installed loader and boot settings stayed untouched. Saved default, SELinux Enforcing, empty next entry and zero failed units were confirmed again.
