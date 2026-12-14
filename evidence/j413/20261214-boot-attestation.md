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
