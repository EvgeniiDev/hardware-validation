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
