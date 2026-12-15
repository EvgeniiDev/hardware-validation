# k114s saved Linux boot attestation · 14 December 2026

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
| IOMMU groups | 22 DMA, 19 DMA-FQ |
| /dev/sep-key | present |
| /dev/tpm0 and binary_bios_measurements | Both absent |
| SELinux / failed units / next entry | Enforcing / 0 / empty |

Group types alone do not establish isolation of the monitor. A SEP device node alone does not establish custody of a TPM key. [Secure boot tracking](https://github.com/aurora-silicon/aurora-platform/issues/57).

## Trial readiness on saved Linux

Read-only follow-up on 14 December 2026 between 15:34 and 15:36 AEDT. Both chosen EFI partition names resolved to the same mounted ESP. Checked the backing device against the mount and used statvfs for free space. Read the watchdog policy through sysfs and the system manager. The watchdog device stayed unopened by this check.

| Check | Observation |
| --- | --- |
| OS firmware version reported by Aura | 27.2 |
| Named ESP free / capacity in bytes | 175411200 / 524288000 |
| Trial marker, trial payload and isolated EFI directory | All absent |
| Watchdog state / timeout | inactive / 30 seconds |
| Watchdog handle_boot_enabled / open_timeout | Y / 0 |
| System manager runtime watchdog interval | 0 |
| Running kernel matches default / SELinux / failed units / next entry | Yes / Enforcing / 0 / empty |

No trial was armed. No reboot or recovery test took place. The [watchdog core](https://github.com/aurora-silicon/linux/blob/735485e60c8cc28bd195ea846793cd54a53c916c/drivers/watchdog/watchdog_dev.c#L70-L74) has no first-open deadline with this setting. Recovery through a Linux or network stall remains unverified.

## Installed UKI inputs on 14 December

The saved kernel image is 69,585,408 bytes and the matching initramfs is 53,446,631 bytes. The named EFI system partition had 175,411,200 free bytes. The TPM device and firmware log remain absent. The running kernel matched the saved default with SELinux Enforcing, no next entry and zero failed units.

The ARM64 systemd EFI stub was absent from its default location. ukify, sbsign, sbverify and aurora-secboot were absent from the privileged command path. No signing attempt, install or boot took place.

## EFI space check, 14 December

On the saved 27.2 boot the named EFI partition had 175,411,200 bytes available, with 4,096-byte clusters. The allocated file and directory sizes accounted for 347,721,728 bytes in use. The installed initramfs measured 53,446,631 bytes.

Read-only metadata check only. The systemd ARM64 EFI stub was still absent at the standard path. The privileged command path still lacked ukify, sbsign, sbverify and aurora-secboot. No signing, compression, installation or trial was attempted.

The installed ESP, initramfs and boot policy were unchanged. The saved kernel matched, next entry was empty, SELinux was Enforcing and zero units failed. No TPM or firmware event log was present for attestation.

## Stage 1 measurement and channel check

At 19:29:06 AEDT on the saved 27.2 boot, Stage 1 reported a single next-stage SHA-256 in the Linux device tree. It matched `m1n1/boot-ctxr.bin` and `m1n1/boot.bin` on the mounted EFI partition named by this boot. A read-only check compared the SHA-256 of each available candidate with the recorded digest.

| EFI path | Bytes | SHA-256 | Matches |
|---|---:|---|---|
| `m1n1/boot-ctxr.bin` | 4,852,656 | `7abed0c55cb42bc459487d353a0787d56ac686dfd20122db42e19abf4c7fda49` | yes |
| `m1n1/boot.bin` | 4,852,656 | `7abed0c55cb42bc459487d353a0787d56ac686dfd20122db42e19abf4c7fda49` | yes |

The matching files contain identical bytes. The digest cannot identify which path was loaded.

This is a local consistency check. Linux cannot authenticate the reporting loader from these bytes. Secure Boot was off, Setup Mode was on and the TPM guest property, TPM device and firmware event log were absent. There was no remote verdict.

The channel file at `/etc/aurora/channel` and all four Stage 1 metadata public key files under `/usr/share/aurora-stub/keys/stage1-metadata` were absent. None of `aurora-stub`, `upgrade-aura` or `upgrade-stub` was on the checked system PATH. No channel was selected.

The saved kernel matched the running kernel before and after the check. The next entry was empty, SELinux was Enforcing and zero units failed. No reboot, package installation, firmware or boot-file change occurred.

## Saved placement on 15 December

At 04:27:17 AEDT a read-only check of the Aura logs on Linux found Stage 1 b8c198bd. Stage 1 staged the image and selected a separate run address for the first 4 MiB. The aligned image occupied 4,866,048 bytes from the staging address to the reported firmware block. Stage 2 reported a 4 MiB runtime range beginning at the selected address.

The running kernel matched the saved default before and after the check, with no pending boot entry, SELinux Enforcing and zero failed units. Linux exposed neither /dev/tpm0 nor the binary firmware event log under securityfs. No TPM quote or verifier decision was obtained. This was a read of the existing boot. No candidate was installed or booted.

## UKI verification on 15 December 2026

At 10:43:54 AEDT the saved Linux boot ran `7.3.0-735485e60c8c-49092825627.1-aurora-edge` with Aura `dev-048369eb64c8`. Both `/dev/tpm0` and the binary firmware event log were absent. No quote or remote verdict was available.

The prerequisite check for ukify, sbsign and sbverify failed before image creation. No signing or verification result was obtained.

Before and after the check the running kernel matched the saved selection, next_entry was empty, SELinux was Enforcing and zero units failed. No reboot, installation, boot-file change or policy change occurred.

### Follow-up at 10:49:58 AEDT

The installed system still lacked ukify, sbsign and sbverify. A second check used tools and an ARM64 EFI stub extracted from four signature-verified Fedora 44 packages in temporary memory. The packages were systemd-ukify and systemd-boot-unsigned 259.5-1, sbsigntools 0.9.5-14 and python3-pefile 2024.8.26-7. Nothing was installed.

The test built a UKI with the running kernel, installed initramfs and a synthetic command line. It signed separate copies with two disposable keys. The publisher copy measured 123,127,744 bytes. All nine checks matched policy with native sbverify and aurora-secboot SHA-256 `c99aa7e064fc8786e94536dd4eae31ff2f4ddb11b77d14dd6e19c3f34f10cad2`.

| KEY_OWNER | Owner signature | Publisher signature | Unsigned |
|---|---|---|---|
| owner | verified | refused | refused |
| both | verified | verified | refused |
| aurora | refused | verified | refused |

Publisher mode refused verification with an empty trust directory. It also refused activation and preserved the temporary loader. The test root and temporary tools were removed. The saved kernel and Aura version above were unchanged, next_entry was empty, SELinux was Enforcing and zero units failed. No reboot or policy change occurred. The TPM and firmware event log remained absent, so there was no remote verdict.

## Installed module signatures on 15 December 2026

At 13:11:32 AEDT the saved boot ran `7.3.0-735485e60c8c-49092825627.1-aurora-edge` with Aura `dev-048369eb64c8`. All 5,943 module files matched the EDGE archive by relative path and SHA-256, including the appended signatures. No missing, extra or changed module files were observed. The build host verified each detached CMS signature using only the corresponding build certificate. That certificate comes from the same build. Its publisher still needs independent authentication.

| SHA-256 input | Digest |
|---|---|
| Compressed modules archive | `4225a81383230064847eecc5f95f4afc75fb91fc0ba79947f1db62a6b0e02895` |
| Build certificate in DER | `ad5dc077d8ba4dec1e580e21b40ad4a4d458303ea4abcf076237aadcebf361e5` |
| Installed inventory | `c45f1c4ad5c1e96efc4488284a18a6d0bb0d13345de6f9d208d482a04af24a45` |

To reproduce the inventory, hash each path relative to the running kernel's module directory and each complete file with SHA-256. Sort by path digest, concatenate each binary path digest followed by its binary file digest, then hash the result with SHA-256.

UEFI Secure Boot and forced module signatures were off, lockdown was none and `kexec_load_disabled` was 0. IOMMU group counts were 22 DMA, 21 DMA-FQ and 0 identity. These counts cannot establish monitor isolation. No TPM device or firmware event log was available for a quote.

The inventory was read-only. The running kernel matched the saved selection before and after, the next entry was empty, SELinux was Enforcing and no units failed. No module was loaded for this check. No boot, signing policy or remote verdict changed.

### Hybrid Stage 1 release metadata on 15 December

On saved EDGE `07adaadd88ab` with Aura `dev-8785b07e4bf4`, the unprivileged [release consumer](https://github.com/aurora-silicon/aurora-distributions/blob/780c5e57fc312652f8c02db78df2ebb05306be0f/scripts/stage1_hybrid.py) used [Platform](https://github.com/aurora-silicon/aurora-platform/blob/3d207ce2a614e3bddd08ccd951dfb8851d78f0b9/attestation/sep_stage1/manifest.py) with Python cryptography 50.0.0. Only a public fixture and verification code ran on this Mac. The host generated disposable keys and a synthetic archive.

Stable, beta, nightly and edge each accepted the matching Mach-O digest and two valid signatures. Each refused a changed digest, a different channel, either missing signature and either invalid signature. Total 4 approvals and 24 refusals. Public fixture SHA-256 `26192101bb9090fac97bc23bd7c4489522e3b964bf2b63d743dacffb07859a3e`.

The kernel digest, boot ID and saved default were unchanged, with SELinux enforcing, no next entry and zero failed units. No reboot or enrollment. The saved boot exposed neither a TPM device nor a firmware log. This result covers userspace manifest verification only.

### Joint Stage 1 and quote appraisal on 15 December

The saved 07adaadd88ab boot ran [eight Platform service tests](https://github.com/aurora-silicon/aurora-platform/blob/f2b70dca80c0259a2209de639b25cd9ae6711a41/attestation/test_stage1_service.py) in memory at 21:25 AEDT. All eight passed in 2.021 seconds with no skips. The base image lacked the OpenSSL CLI. A temporary Fedora OpenSSL 3.5.9 runtime from the Aurora verity tools image ran in RAM for this test and was removed. It verified both Ed25519 and ML-DSA-87 on test metadata. Device responses, certificates and quotes were synthetic.

The loopback service checked both responses to a fresh challenge and compared the installation measurement with the first PCR event. It returned HTTP 400 REJECT even on matching components because control of the quote key by the authenticated boot remains unproven. Separate checks covered six measurement changes, device and issuer pins, expiry, stale responses and duplicate submissions.

The saved default matched the running kernel. Boot ID, kernel digest and Aura dev-8785b07e4bf4 were unchanged. The next entry was empty, SELinux enforcing and zero units failed. Neither the TPM device nor firmware log was present. No physical quote or admission decision was made. Local receipt SHA-256 was `f2d111321aab96ff814f91b04cd35a5c4f5f9a138c8c404540bb49862aff7abd`.

### Stage 1 service retest at 8775d0d6

At 21:29 AEDT, [Platform 8775d0d6](https://github.com/aurora-silicon/aurora-platform/commit/8775d0d6b42ff27bfba0e133916d7bcf6b1e8331) with the updated Stage 1 verifier at 3d2887c9 passed the same eight loopback integration tests on the saved Linux boot in 1.759 seconds. No skips. The unprivileged test used freshly generated synthetic inputs. Both components verified on the control and hardware admission remained closed. Boot ID, kernel digest, empty next entry, enforcing status and zero failed units were unchanged. The Mac supplied no physical quote. Local receipt SHA-256 was `c70f5155d2cfd0db10cd23b042239efb7146a77d128ec4db859d531354111976`.

### Distribution manifest retest on 15 December

[Distributions 780c5e57](https://github.com/aurora-silicon/aurora-distributions/commit/780c5e57fc312652f8c02db78df2ebb05306be0f) with [Platform 3d2887c9](https://github.com/aurora-silicon/aurora-platform/commit/3d2887c9de28bcc14d23971a70c7aac818b4e0fb) and Python cryptography 50.0.0 accepted all four signed channel fixtures and refused all 24 mismatches. Fixture SHA-256 `b09f06303de48a160f1d79aa5ac777ac23e9ea9bb3756bd63d0a2306dc1e1cff`. Saved EDGE `07adaadd88ab`, Aura `dev-8785b07e4bf4`, boot ID and default remained unchanged. Unprivileged userspace only. No TPM or firmware event log on this boot.

### Offline release checks at fc901543

15 December at 22:03 AEDT. [Platform fc901543](https://github.com/aurora-silicon/aurora-platform/commit/fc9015434500ad798685bc2754fafe5326b38641) passed 11 of 11 synthetic tests in 2.294 seconds using temporary OpenSSL 3.5.9 in RAM. The tests exercised the two offline release checks without a device identity, the signed lab reference and the loopback service. The service refused hardware admission even when both components verified. All tests ran unprivileged in RAM.

Saved 07adaadd88ab and dev-8785b07e4bf4 were unchanged. Readback matched on both sides for boot ID, kernel SHA-256, empty next entry, successful boot, SELinux enforcing and zero failed units. Neither the TPM device nor the firmware event log was present. No hardware quote or boot trial. Private test receipt SHA-256 `310f371f51b2fcf62fe998bc789734fc37f734eb732c6d50865ee0757db4fb6c`.

### ASIG record lengths on 15 December

[Distributions 1a9c590e](https://github.com/aurora-silicon/aurora-distributions/commit/1a9c590e22f3a21c178437f194739b35d3efc6cb) with [Platform 9faec07b](https://github.com/aurora-silicon/aurora-platform/commit/9faec07b39d89a5cd5dd53a83ac9377a628f5012) and Python cryptography 50.0.0 accepted all four signed channel fixtures. Both signatures per channel round-tripped through the ASIG codec with 128 and 7,261 bytes used in separate 8,192-byte frames. All 48 mismatches were refused, including old, missing and padded lengths. Fixture SHA-256 `02908feb56ae503c6b74691e093ec4f5961cd94434407f8ea21a51b817670098`. Saved EDGE `07adaadd88ab`, Aura `dev-8785b07e4bf4`, boot ID and default remained unchanged. Unprivileged userspace only. No TPM or firmware event log on this boot.

### ASIG release checks at 39b94e43

15 December at 22:25 AEDT. [Platform 39b94e43](https://github.com/aurora-silicon/aurora-platform/commit/39b94e43bd2083997e6a5a86b30adc40f6195bf2) passed 11 of 11 synthetic tests in 2.554 seconds using temporary OpenSSL 3.5.9 in RAM. The verifier reconstructed two 8192-byte ASIG frames, checked 128 and 7261 used bytes and reported both frame hashes. The tests also covered signed device restrictions, the signed lab reference and the loopback service. The service refused hardware admission even when both components verified. All tests ran unprivileged in RAM.

Saved 07adaadd88ab and dev-8785b07e4bf4 were unchanged. Readback matched on both sides for boot ID, kernel SHA-256, empty next entry, successful boot, SELinux enforcing and zero failed units. Neither the TPM device nor the firmware event log was present. No hardware quote or boot trial. Private test receipt SHA-256 `732f1bc46af3ac2927e3ab13035b2f854d0c370e97193dc7c5f73094a4d672aa`.

### Device challenge checks at 3c893d3d

15 December at 23:13 AEDT. [Platform 3c893d3d](https://github.com/aurora-silicon/aurora-platform/commit/3c893d3dced57f4141fed8b99a1ad25190474a16) passed 14 of 14 synthetic tests in 3.019 seconds using temporary OpenSSL 3.5.9 in RAM. The loopback verifier matched the proposed v1 challenge vector. It refused signed responses using a plain nonce, an unrelated quote key or a twice-hashed PCR composite. A malformed submission spent its challenge. These are synthetic evidence checks using the Stage 1 verifier at 550c58c1. The service refused hardware admission even when both components verified. All tests ran unprivileged in RAM.

Saved 07adaadd88ab and dev-8785b07e4bf4 were unchanged. Readback matched on both sides for boot ID, kernel SHA-256, empty next entry, successful boot, SELinux enforcing and zero failed units. Neither the TPM device nor the firmware event log was present. No hardware quote or boot trial. Private test receipt SHA-256 `47d5d456b49189af8a19a6fc10a297f75c1cdb0b5601aa29eabc29fd7144d4f7`.

### Release manifest retest with Platform 550c58c1 on 15 December

[Distributions 1a9c590e](https://github.com/aurora-silicon/aurora-distributions/commit/1a9c590e22f3a21c178437f194739b35d3efc6cb) with [Platform 550c58c1](https://github.com/aurora-silicon/aurora-platform/commit/550c58c17a69e5354649b75b9dfed40a98e4f543) and Python cryptography 50.0.0 accepted all four signed channel fixtures. Both signatures per channel round-tripped through the ASIG codec with 128 and 7,261 bytes used in separate 8,192-byte frames. All 48 mismatches were refused, including old, missing and padded lengths. Fixture SHA-256 `af09c03b23391edef4367000c595f7b7ae0c25fc94543904a3fac2516e06d897`. Saved EDGE `07adaadd88ab`, Aura `dev-8785b07e4bf4`, boot ID and default remained unchanged. Unprivileged userspace only. No TPM or firmware event log on this boot.

### DMA audit on 15 December

No completed DMA audit. The boot changed during the first collection window. Further collection is on hold pending kernel validation. [Fleet observations and limits](../fleet/20261215-boot-attestation-dma.md). P3 remains unverified.

### Device challenge checks at 1e0fa35e

15 December at 23:52 AEDT. [Platform 1e0fa35e](https://github.com/aurora-silicon/aurora-platform/commit/1e0fa35e36477138e6c1ce22864459d09ff573ae) passed 14 of 14 synthetic tests in 3.539 seconds using temporary OpenSSL 3.5.9 in RAM. The loopback verifier matched the proposed v1 challenge vector. It refused signed responses using a plain nonce, an unrelated quote key or a twice-hashed PCR composite. A malformed submission spent its challenge. These are synthetic evidence checks using the Stage 1 verifier at 37e0b92b. The service refused hardware admission even when both components verified. All tests ran unprivileged in RAM.

Saved 07adaadd88ab and dev-8785b07e4bf4 were unchanged. Readback matched on both sides for boot ID, kernel SHA-256, empty next entry, successful boot, SELinux enforcing and zero failed units. Neither the TPM device nor the firmware event log was present. No hardware quote or boot trial. Private test receipt SHA-256 `6dd89dd42b2ae92e1c3a65449315806f6e5926b27560f3d6e41a75d94e91a2ba`.

### Device challenge checks at 231d2c88

16 December at 00:13 AEDT. [Platform 231d2c88](https://github.com/aurora-silicon/aurora-platform/commit/231d2c88774e3778f937e50dbcf8a0d85508bad1) passed 14 of 14 synthetic tests in 2.664 seconds using temporary OpenSSL 3.5.9 in RAM. The loopback verifier matched the proposed v1 challenge vector. It refused signed responses using a plain nonce, an unrelated quote key or a twice-hashed PCR composite. A malformed submission spent its challenge. These are synthetic evidence checks using the Stage 1 verifier in main at 214d554a. The service refused hardware admission even when both components verified. All tests ran unprivileged in RAM.

Saved 07adaadd88ab and dev-8785b07e4bf4 were unchanged. Readback matched on both sides for boot ID, kernel SHA-256, empty next entry, successful boot, SELinux enforcing and zero failed units. Neither the TPM device nor the firmware event log was present. No hardware quote or boot trial. Private test receipt SHA-256 `1309d29f6712d2b9fb2c9049da380770f989976dea6a4747d22d0053adccdc6d`.

[DMA checks on the saved fleet](../fleet/20261216-boot-attestation-dma.md). K114s was excluded. Only the loopback verifier ran here.
