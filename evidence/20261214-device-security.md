# GNOME Device Security on J616s and K114s

Both physical Macs ran their saved default boot, kernel 735485e60c8c with Aura dev-048369eb64c8 and the 27.2 stub. SELinux stayed enforcing. The stock fwupd service returned “HSI support not enabled” for GetHostSecurityAttrs on both, with systemd-detect-virt reporting none.

| Machine | Stock userspace | Test userspace | Capture |
| --- | --- | --- | --- |
| J616s | Fedora 45, fwupd 2.1.10, Settings 51.1 | patched 2.1.10 and 51.1 | live desktop |
| K114s | Fedora 44, fwupd 2.1.9, Settings 50.4 | patched 2.1.10 and 50.4 | Xvfb on device at the login screen |

The temporary test builds used the fwupd and Settings patches in [fedora-aurora 449d1f3](https://github.com/aurora-silicon/fedora-aurora/pull/801). On each machine the system bus exposed 18 distinct security attribute IDs. The Device Security page displayed individual checks, including the bound Secure Enclave driver, the Stage 1 manifest hash, zram-only swap and Secure Boot off. It showed no aggregate rating. The first K114s run missed the driver. Matching all entries in the compatible list fixed that on the repeat run.

The boot record reported Permissive policy, Stage 2 unsigned and chain verification off. The Stage 1 digest alone cannot verify its signature. Kernel lockdown was off. The root mount had no direct LUKS mapping. The IOMMU plugin saw active devices. These observations describe the running system and the loader's advisory record.

Both tests restored the previous service state and removed the temporary binaries. Both machines had boot_success=1, an empty next entry, zero failed units and zero recent SELinux denials. The row remains partial until installed packages reproduce these results. It measures reporting only. The separate secure-boot row is unchanged.

## Repeat with updated patches

On the same saved boots, both Macs displayed the revised checks from [Fedora 6eb441c](https://github.com/aurora-silicon/fedora-aurora/commit/6eb441cc8f1d2735c81533c528d2bd5d0c4e9715). Each returned 18 distinct IDs. J616s produced 19 entries because two MTD devices returned the same missing-data result. Settings now collapses matching entries while preserving distinct results. Neither Mac had a failed unit, kernel error or SELinux denial during the checks. The service state and saved boot were restored, with no next entry.

Separate GTK fixture tests covered empty chassis information, duplicate checks and the order of D-Bus replies. A swap fixture confirmed that an unencrypted partition remains visible when another swap device has unknown backing. The physical Macs used zram only.

## Fedora ARM64 RPM payloads

On 14 December 2026, we extracted the matching binaries and fwupd libraries from the [Fedora package run](https://github.com/aurora-silicon/fedora-aurora/actions/runs/49219898461) at 6a59db3. Both systems ran their saved 735485e60c8c kernel. We verified the archive digests, RPM manifests and source inputs, then checked the transferred binaries by SHA256 on each Mac. Xvfb provided a temporary display on each physical Mac. The system bus owner was the extracted daemon. No simulated security data or package installation was involved.

| Mac | Release | fwupd 2.1.10 | Settings | Full panel PNG SHA256 |
| --- | --- | --- | --- | --- |
| J616s | Fedora 45 | [16732011117](https://github.com/aurora-silicon/fedora-aurora/actions/runs/49219898461/job/151452182048) | [51.1, 16735870133](https://github.com/aurora-silicon/fedora-aurora/actions/runs/49219898461/job/151452182072) | 63d9f1600aa359fcd85769cf93ab8f6a819d1236cd6592f8f8f7d8d2f3a3de68 |
| K114s | Fedora 44 | [16735012317](https://github.com/aurora-silicon/fedora-aurora/actions/runs/49219898461/job/151452182021) | [50.4, 16731849268](https://github.com/aurora-silicon/fedora-aurora/actions/runs/49219898461/job/151452182047) | 30d151ce0731a6357aa4eb6a1b9cd65db06d1fc83b1e664c456f77a0052bb657 |

Both panels displayed 19 distinct checks and no overall rating. All 18 earlier IDs, results and flags matched. The RPM build also reported TPM v2.0 as Not Found. The Secure Enclave driver and Stage 1 manifest hash were found. No Stage 1 signature verification follows from that hash. Full Security was off under Permissive policy, the Stage 2 signature was reported missing and UEFI Secure Boot was off. The MTD state was unknown. All observed IOMMU groups reported DMA or DMA-FQ (12 and 20 on J616s, 22 and 19 on K114s).

The first J616s capture had no active display framebuffer. The repeat used Xvfb. We restored the original fwupd state on both Macs, removed the temporary files and verified an empty next boot entry, SELinux enforcing, zero failed units, zero recent kernel errors and zero recent SELinux denials. Both rows remain partial pending signed distribution and an installed test. [Fedora issue 724](https://github.com/aurora-silicon/fedora-aurora/issues/724) tracks the separate manual deployment step for the Testing feeds.
