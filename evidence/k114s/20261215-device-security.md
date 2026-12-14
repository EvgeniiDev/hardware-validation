# Device Security on K114s with Fedora 44

On 15 December 2026 the M5 Pro (T6050) ran its [saved kernel 735485e60c8c and Aura dev-048369eb64c8](20261214-edge-735485e6-048369eb.md) with the 27.2 stub. We extracted the two ARM64 RPMs from [Fedora PR 805](https://github.com/aurora-silicon/fedora-aurora/pull/805) at b8e9a66229edc1f6ddaa7693509e777923b4405b. We verified the archive digests, RPM contents and SHA256 hashes of the transferred files.

| Build | RPM version | Artifact ID |
| --- | --- | --- |
| [fwupd](https://github.com/aurora-silicon/fedora-aurora/actions/runs/49264443758/job/151634333952) | 2.1.10-1.fc44.aurora3 | 16763157079 |
| [Settings](https://github.com/aurora-silicon/fedora-aurora/actions/runs/49264443758/job/151634333960) | 50.4-1.fc44.aurora6 | 16762057638 |

Settings ran on an Xvfb display on the Mac. The extracted daemon owned the fwupd name on the system bus. Device Security displayed all 19 distinct checks without a numeric rating. Every CLI result and flag matched the [previous RPM test](../20261214-device-security.md). Full panel PNG SHA256 was `328cab8beac1a7db4273da3fe809c4fc430dcc5bac6e81d24a89fa0c0cb1ee20`.

The reported policy was Permissive. Stage 2 had no reported signature. UEFI Secure Boot, bootloader verification and lockdown were off. The Secure Enclave driver and the Stage 1 manifest hash were present. The hash cannot establish signature validity. Locked MTD remained unknown. The IOMMU check reported enabled with 22 DMA and 21 DMA-FQ default groups. These counts describe default domains only.

The ten-second test used temporary files and did not install packages or change boot settings. We removed the files and restored fwupd to inactive. The running kernel matched the saved default. Boot success was set, the next entry was empty, SELinux was enforcing and we observed zero failed units, recent kernel errors or SELinux denials. The result stays partial until a [signed Testing deployment](https://github.com/aurora-silicon/fedora-aurora/issues/724) and installed test.
