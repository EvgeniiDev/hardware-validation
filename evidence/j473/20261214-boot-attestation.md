# j473 saved Linux boot attestation · 14 December 2026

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
| IOMMU groups | 12 DMA, 13 DMA-FQ |
| /dev/sep-key | present |
| /dev/tpm0 and binary_bios_measurements | Both absent |
| SELinux / failed units / next entry | Enforcing / 0 / empty |

Group types alone do not establish isolation of the monitor. A SEP device node alone does not establish custody of a TPM key. [Secure boot tracking](https://github.com/aurora-silicon/aurora-platform/issues/57).

## Trial readiness on saved Linux

Read-only follow-up on 14 December 2026 between 15:34 and 15:36 AEDT. Both chosen EFI partition names resolved to the same mounted ESP. Checked the backing device against the mount and used statvfs for free space. Read the watchdog policy through sysfs and the system manager. The watchdog device stayed unopened by this check.

| Check | Observation |
| --- | --- |
| OS firmware version reported by Aura | 27.2 |
| Named ESP free / capacity in bytes | 260452352 / 524288000 |
| Trial marker, trial payload and isolated EFI directory | All absent |
| Watchdog state / timeout | active / 60 seconds |
| Watchdog handle_boot_enabled / open_timeout | Y / 0 |
| System manager runtime watchdog interval | 1min |
| Running kernel matches default / SELinux / failed units / next entry | Yes / Enforcing / 0 / empty |

No trial was armed. No reboot or recovery test took place. The [watchdog core](https://github.com/aurora-silicon/linux/blob/735485e60c8cc28bd195ea846793cd54a53c916c/drivers/watchdog/watchdog_dev.c#L70-L74) has no first-open deadline with this setting. Recovery through a Linux or network stall remains unverified.

## Installed UKI inputs on 14 December

The saved kernel image is 69,585,408 bytes and the matching initramfs is 58,989,230 bytes. The named EFI system partition had 260,452,352 free bytes. The TPM device and firmware log remain absent. The running kernel matched the saved default with SELinux Enforcing, no next entry and zero failed units.

A native [aurora-platform 4d7812a5e2f9](https://github.com/aurora-silicon/aurora-platform/commit/4d7812a5e2f9d7c16ec289ac5d620fab31be5891) run used an isolated temporary root in memory, the installed ARM64 stub and an ephemeral db certificate from Python cryptography. The CLI built and verified a 128,714,160-byte signed UKI with ukify, sbsign and sbverify. SHA-256 comparisons matched the embedded kernel and initramfs to both source files. The synthetic command line included integrity lockdown, forced module signing, kexec disabled and IOMMU passthrough off.

One cluster-rounded output would leave 131,735,552 bytes before directory overhead, rollback or any other staging needs. This is a size estimate. The test removed its keys and images and never published to the ESP or booted the UKI. No evidence of installed enforcement or remote acceptance follows.

### External UKI source in an isolated root

Two copies of the measured signed UKI, rounded to EFI allocation units, would leave 3,018,752 bytes before any saved loader, directory growth or rollback reserve. With [aurora-platform 4d7812a5e2f9](https://github.com/aurora-silicon/aurora-platform/pull/73), a second native run put the signed UKI outside a mock ESP using the explicit output option. Two enable and disable cycles using that source each verified the copied UKI, checked the temporary configuration and restored a placeholder loader byte for byte. There was no second UKI in the mock ESP. All test files were removed.

The automatic kernel update hook still needs separate coverage. The installed loader and boot settings stayed untouched. Saved default, SELinux Enforcing, empty next entry and zero failed units were confirmed again.

### Root store update and rollback in memory

[aurora-platform ae58d46682f0](https://github.com/aurora-silicon/aurora-platform/commit/ae58d46682f05837e4a8d2af43ee8352dde429ef) ran natively with a disposable owner certificate and a temporary root. The first signed UKI (128,714,160 bytes) contained the installed kernel and initramfs, checked by SHA-256. A second build (128,714,160 bytes) used the same inputs and a synthetic newer version. With `UKI_STORE=root`, `hook add` installed the distinct verified image as the mock loader. `hook remove` restored the first image byte for byte. Verification passed on both versions and the restored loader. Removing the last version failed as expected. Disable restored the original placeholder. The mock ESP had no EFI/Linux directory.

The two images together would leave 3,018,752 bytes from 260,452,352 bytes free on the installed ESP, after rounding each to 4,096 bytes. A negative margin means an atomic refresh would exceed that budget. This estimate excludes directory growth and other updates.

The private root was removed. The saved default matched the running kernel, next entry was empty, SELinux was Enforcing and no units had failed. There was no live EFI write, package installation, reboot or TPM quote.

### Compressed kernel in a signed UKI

The installed kernel matched the unpacked EDGE archive by SHA-256. The [Linux EFI zboot wrapper](https://github.com/aurora-silicon/linux/blob/735485e60c8cc28bd195ea846793cd54a53c916c/drivers/firmware/efi/libstub/Makefile.zboot) decompresses to that image plus the zero padding specified by the kernel header. The wrapper was assembled separately from the release using its configuration and System.map.

[aurora-platform ae58d46682f0](https://github.com/aurora-silicon/aurora-platform/pull/74) built two versions with the installed initramfs in a private temporary root using a disposable owner key. We checked both embedded inputs and the signatures, updated the mock loader, restored the earlier UKI, confirmed last-image removal was refused and restored the placeholder on disable.

| Measure | Bytes |
| --- | ---: |
| Signed UKI with original kernel | 128,714,160 |
| Signed UKI with compressed kernel | 76,897,712 |
| Installed ESP free when sampled | 260,452,352 |
| Margin with original and compressed versions | 54,837,248 |
| Margin with both compressed versions | 106,655,744 |

A separate host test capped tmpfs at the sampled free space. It used the CLI's atomic copy routine with synthetic files rounded up to 4,096 bytes per allocation unit. The original pair fit in the available space. Transition, return, compressed update and rollback passed. These margins exclude directory growth and future package changes. The test does not cover FAT power loss or firmware boot.

The saved kernel still matched the default, next entry was empty, SELinux was Enforcing and there were zero failed units. Scratch was removed. The real ESP and boot policy were unchanged. No monitor TPM or event log was present, so physical attestation remains unverified.

### Loader writeback retest on 14 December

On the saved 27.2 installation, [aurora-platform 1f8deff999cb](https://github.com/aurora-silicon/aurora-platform/commit/1f8deff999cbac59755052e0103f502a25b4b190) signed and verified two compressed UKIs in a private temporary root. Each was 76,897,712 bytes. Selection, update, rollback, refusal to remove the last image and restoration of the placeholder loader passed. Scratch was removed. The saved kernel matched, next entry was empty, SELinux was Enforcing and zero units failed. No real EFI partition or boot policy changes. No TPM or event log was present.

A separate x86-64 Linux guest tested synthetic files at the sampled sizes on FAT32 with 4,096-byte clusters. At peak allocation, direct activation left 182,505,472 bytes free and an update left 106,655,744 bytes free. A one-cluster-short write kept the current loader and saved copy. Stopping the guest immediately after the copy returned left a dirty volume. A read-only remount confirmed the replacement and saved copy by SHA-256. This simulation cannot establish physical power-loss recovery or remote attestation.

## Stage 1 measurement and channel check

At 19:29:03 AEDT on the saved 27.2 boot, Stage 1 reported a single next-stage SHA-256 in the Linux device tree. It matched `m1n1/boot.bin` on the mounted EFI partition named by this boot. A read-only check compared the SHA-256 of each available candidate with the recorded digest.

| EFI path | Bytes | SHA-256 | Matches |
|---|---:|---|---|
| `m1n1/boot.bin` | 4,700,762 | `b3ab5cec7eedad52af23b7226482147fc6bc08e3b172e540dfd95737a17f28dc` | yes |

This is a local consistency check. Linux cannot authenticate the reporting loader from these bytes. Secure Boot was off, Setup Mode was on and the TPM guest property, TPM device and firmware event log were absent. There was no remote verdict.

The channel file at `/etc/aurora/channel` and all four Stage 1 metadata public key files under `/usr/share/aurora-stub/keys/stage1-metadata` were absent. None of `aurora-stub`, `upgrade-aura` or `upgrade-stub` was on the checked system PATH. No channel was selected.

The saved kernel matched the running kernel before and after the check. The next entry was empty, SELinux was Enforcing and zero units failed. No reboot, package installation, firmware or boot-file change occurred.

## Saved placement on 15 December

At 04:27:15 AEDT a read-only check of the Aura logs on Linux found Stage 1 b8c198bd. Stage 1 ran the saved image at its staging address. The aligned image occupied 4,702,208 bytes from the staging address to the reported firmware block. Stage 2 reported a 4 MiB runtime range beginning at the selected address.

The running kernel matched the saved default before and after the check, with no pending boot entry, SELinux Enforcing and zero failed units. Linux exposed neither /dev/tpm0 nor the binary firmware event log under securityfs. No TPM quote or verifier decision was obtained. This was a read of the existing boot. No candidate was installed or booted.

## UKI verification on 15 December 2026

At 10:43:03 AEDT the saved Linux boot ran `7.3.0-735485e60c8c-49092825627.1-aurora-edge` with Aura `dev-048369eb64c8`. Both `/dev/tpm0` and the binary firmware event log were absent. No quote or remote verdict was available.

An isolated Linux test used the installed kernel, initramfs and ARM64 EFI stub with a synthetic command line. The test built an unsigned UKI in memory and signed separate copies with two disposable keys. The publisher copy was 128,714,176 bytes. All nine checks with `aurora-secboot` (SHA-256 `c99aa7e064fc8786e94536dd4eae31ff2f4ddb11b77d14dd6e19c3f34f10cad2`) and native `sbverify` matched policy.

| KEY_OWNER | Owner signature | Publisher signature | Unsigned |
|---|---|---|---|
| owner | verified | refused | refused |
| both | verified | verified | refused |
| aurora | refused | verified | refused |

Publisher mode refused verification after removal of the test publisher certificate. Activation was refused and the temporary loader stayed unchanged. The temporary root was removed. These checks cover file verification only.

Before and after the check the running kernel matched the saved selection, next_entry was empty, SELinux was Enforcing and zero units failed. No reboot, installation, boot-file change or policy change occurred.

## Installed module signatures on 15 December 2026

At 13:11:15 AEDT the saved boot ran `7.3.0-735485e60c8c-49092825627.1-aurora-edge` with Aura `dev-048369eb64c8`. All 5,943 module files matched the EDGE archive by relative path and SHA-256, including the appended signatures. No missing, extra or changed module files were observed. The build host verified each detached CMS signature using only the corresponding build certificate. That certificate comes from the same build. Its publisher still needs independent authentication.

| SHA-256 input | Digest |
|---|---|
| Compressed modules archive | `4225a81383230064847eecc5f95f4afc75fb91fc0ba79947f1db62a6b0e02895` |
| Build certificate in DER | `ad5dc077d8ba4dec1e580e21b40ad4a4d458303ea4abcf076237aadcebf361e5` |
| Installed inventory | `c45f1c4ad5c1e96efc4488284a18a6d0bb0d13345de6f9d208d482a04af24a45` |

To reproduce the inventory, hash each path relative to the running kernel's module directory and each complete file with SHA-256. Sort by path digest, concatenate each binary path digest followed by its binary file digest, then hash the result with SHA-256.

UEFI Secure Boot and forced module signatures were off, lockdown was none and `kexec_load_disabled` was 0. IOMMU group counts were 12 DMA, 13 DMA-FQ and 0 identity. These counts cannot establish monitor isolation. No TPM device or firmware event log was available for a quote.

The inventory was read-only. The running kernel matched the saved selection before and after, the next entry was empty, SELinux was Enforcing and no units failed. No module was loaded for this check. No boot, signing policy or remote verdict changed.

## Packed Stage 2 on 15 December 2026

Tested [Aura #863](https://github.com/aurora-silicon/aura/pull/863) at ae2192f78455d4bb26bde329fb4ea672bb34370a on J473. The release-mode ESP Stage 2 build with PACK_LOGS=1 transformed 3,574 calls. The two 4 KiB fallback stacks end at 0x12d2b0 and 0x12e2b0. Both are divisible by 16. The J473 image SHA-256 was ddd413163b9e2c9fd78dbacdd00e46147020973edfae210dd191940af6b1cf95. Its device tree, U-Boot 5c0d5fe1 and trailer matched the saved image byte for byte.

| Boot | Readback | Outcome |
| --- | --- | --- |
| ec62b3d8 | dev-048369eb64c8 | Saved 735485e60c8c, no trial pending |
| 2c4e81fc | 1.0.0b21-gae2192f7-packed | Trial path and spent marker matched, recovery armed and consumed, eight CPUs online |
| f6d46b6c | dev-048369eb64c8 | Plain reboot, no marker, identical saved image b3ab5cec7eed and default entry |

The kernel, initramfs and command line digests matched before, during and after. All three checks found SELinux enforcing, no failed units and no next entry. Only the one-shot packed boot and return passed. No resident TPM device or measured boot log appeared. The attestation row remains broken. No signed release or remote verdict was tested.

### 15 December · Native verifier replay on saved EDGE

The verifier ran on the Mac with kernel `07adaadd88ab` and Aura `dev-8785b07e4bf4`. It consumed archived software TPM signatures and synthetic measurements in memory. Each reference used a test-only signing key, with the public key and manifest digests pinned separately from the loopback HTTP feed. The server stopped after the run. The release signing key was ephemeral.

| Input | Result |
|---|---|
| Matched release and measurements | 8 of 8 accepted |
| Changed Stage 1, Stage 2, U-Boot, kernel, command line or module inventory | 8 of 8 refused for each change, 48 total |
| Changed signed reference | 8 of 8 refused |

The Mac ran the appraisal. It supplied no fresh quote. Both the TPM device and firmware measurement log were absent on the saved boot. The running and saved kernels matched before and after, with the same boot ID, empty next entry, SELinux enforcing, boot success recorded and zero failed units.

### Hybrid Stage 1 release metadata on 15 December

On saved EDGE `07adaadd88ab` with Aura `dev-8785b07e4bf4`, the unprivileged [release consumer](https://github.com/aurora-silicon/aurora-distributions/blob/780c5e57fc312652f8c02db78df2ebb05306be0f/scripts/stage1_hybrid.py) used [Platform](https://github.com/aurora-silicon/aurora-platform/blob/3d207ce2a614e3bddd08ccd951dfb8851d78f0b9/attestation/sep_stage1/manifest.py) with Python cryptography 50.0.0. Only a public fixture and verification code ran on this Mac. The host generated disposable keys and a synthetic archive.

Stable, beta, nightly and edge each accepted the matching Mach-O digest and two valid signatures. Each refused a changed digest, a different channel, either missing signature and either invalid signature. Total 4 approvals and 24 refusals. Public fixture SHA-256 `b50e8b76591a9d2b85829a78d8c325fdbd1483f7805a5ccaebecd7e624d9c4fd`.

The kernel digest, boot ID and saved default were unchanged, with SELinux enforcing, no next entry and zero failed units. No reboot or enrollment. The saved boot exposed neither a TPM device nor a firmware log. This result covers userspace manifest verification only.

### Joint Stage 1 and quote appraisal on 15 December

The saved 07adaadd88ab boot ran [eight Platform service tests](https://github.com/aurora-silicon/aurora-platform/blob/f2b70dca80c0259a2209de639b25cd9ae6711a41/attestation/test_stage1_service.py) in memory at 21:25 AEDT. All eight passed in 3.948 seconds with no skips. The base image lacked the OpenSSL CLI. A temporary Fedora OpenSSL 3.5.9 runtime from the Aurora verity tools image ran in RAM for this test and was removed. It verified both Ed25519 and ML-DSA-87 on test metadata. Device responses, certificates and quotes were synthetic.

The loopback service checked both responses to a fresh challenge and compared the installation measurement with the first PCR event. It returned HTTP 400 REJECT even on matching components because control of the quote key by the authenticated boot remains unproven. Separate checks covered six measurement changes, device and issuer pins, expiry, stale responses and duplicate submissions.

The saved default matched the running kernel. Boot ID, kernel digest and Aura dev-8785b07e4bf4 were unchanged. The next entry was empty, SELinux enforcing and zero units failed. Neither the TPM device nor firmware log was present. No physical quote or admission decision was made. Local receipt SHA-256 was `656b4669906755fb1544a09068a1bea948b72175cf8b9fe815335d4557635d38`.

### Stage 1 service retest at 8775d0d6

At 21:29 AEDT, [Platform 8775d0d6](https://github.com/aurora-silicon/aurora-platform/commit/8775d0d6b42ff27bfba0e133916d7bcf6b1e8331) with the updated Stage 1 verifier at 3d2887c9 passed the same eight loopback integration tests on the saved Linux boot in 3.587 seconds. No skips. The unprivileged test used freshly generated synthetic inputs. Both components verified on the control and hardware admission remained closed. Boot ID, kernel digest, empty next entry, enforcing status and zero failed units were unchanged. The Mac supplied no physical quote. Local receipt SHA-256 was `86ff408c51b8a4af8cb7cbed1892f6e3646f6578d2989a52aed802ede549c1ec`.

### Distribution manifest retest on 15 December

[Distributions 780c5e57](https://github.com/aurora-silicon/aurora-distributions/commit/780c5e57fc312652f8c02db78df2ebb05306be0f) with [Platform 3d2887c9](https://github.com/aurora-silicon/aurora-platform/commit/3d2887c9de28bcc14d23971a70c7aac818b4e0fb) and Python cryptography 50.0.0 accepted all four signed channel fixtures and refused all 24 mismatches. Fixture SHA-256 `b09f06303de48a160f1d79aa5ac777ac23e9ea9bb3756bd63d0a2306dc1e1cff`. Saved EDGE `07adaadd88ab`, Aura `dev-8785b07e4bf4`, boot ID and default remained unchanged. Unprivileged userspace only. No TPM or firmware event log on this boot.

### Offline release checks at fc901543

15 December at 21:54 AEDT. [Platform fc901543](https://github.com/aurora-silicon/aurora-platform/commit/fc9015434500ad798685bc2754fafe5326b38641) passed 11 of 11 synthetic tests in 4.753 seconds using temporary OpenSSL 3.5.9 in RAM. The tests exercised the two offline release checks without a device identity, the signed lab reference and the loopback service. The service refused hardware admission even when both components verified. All tests ran unprivileged in RAM.

Saved 07adaadd88ab and dev-8785b07e4bf4 were unchanged. Readback matched on both sides for boot ID, kernel SHA-256, empty next entry, successful boot, SELinux enforcing and zero failed units. Neither the TPM device nor the firmware event log was present. No hardware quote or boot trial. Private test receipt SHA-256 `b148cdc3fb882ab90bc481b3c0b9bdd536fb65b6c853beb0fa263d4ec569a89a`.

### ASIG record lengths on 15 December

[Distributions 1a9c590e](https://github.com/aurora-silicon/aurora-distributions/commit/1a9c590e22f3a21c178437f194739b35d3efc6cb) with [Platform 9faec07b](https://github.com/aurora-silicon/aurora-platform/commit/9faec07b39d89a5cd5dd53a83ac9377a628f5012) and Python cryptography 50.0.0 accepted all four signed channel fixtures. Both signatures per channel round-tripped through the ASIG codec with 128 and 7,261 bytes used in separate 8,192-byte frames. All 48 mismatches were refused, including old, missing and padded lengths. Fixture SHA-256 `02908feb56ae503c6b74691e093ec4f5961cd94434407f8ea21a51b817670098`. Saved EDGE `07adaadd88ab`, Aura `dev-8785b07e4bf4`, boot ID and default remained unchanged. Unprivileged userspace only. No TPM or firmware event log on this boot.

### ASIG release checks at 39b94e43

15 December at 22:24 AEDT. [Platform 39b94e43](https://github.com/aurora-silicon/aurora-platform/commit/39b94e43bd2083997e6a5a86b30adc40f6195bf2) passed 11 of 11 synthetic tests in 4.709 seconds using temporary OpenSSL 3.5.9 in RAM. The verifier reconstructed two 8192-byte ASIG frames, checked 128 and 7261 used bytes and reported both frame hashes. The tests also covered signed device restrictions, the signed lab reference and the loopback service. The service refused hardware admission even when both components verified. All tests ran unprivileged in RAM.

Saved 07adaadd88ab and dev-8785b07e4bf4 were unchanged. Readback matched on both sides for boot ID, kernel SHA-256, empty next entry, successful boot, SELinux enforcing and zero failed units. Neither the TPM device nor the firmware event log was present. No hardware quote or boot trial. Private test receipt SHA-256 `099e8c8c7cb0d6ac53a5e08cc41fba8e2b88c11975d9441c460098cc75d42c1e`.

### Device challenge checks at 3c893d3d

15 December at 23:13 AEDT. [Platform 3c893d3d](https://github.com/aurora-silicon/aurora-platform/commit/3c893d3dced57f4141fed8b99a1ad25190474a16) passed 14 of 14 synthetic tests in 6.153 seconds using temporary OpenSSL 3.5.9 in RAM. The loopback verifier matched the proposed v1 challenge vector. It refused signed responses using a plain nonce, an unrelated quote key or a twice-hashed PCR composite. A malformed submission spent its challenge. These are synthetic evidence checks using the Stage 1 verifier at 550c58c1. The service refused hardware admission even when both components verified. All tests ran unprivileged in RAM.

Saved 07adaadd88ab and dev-8785b07e4bf4 were unchanged. Readback matched on both sides for boot ID, kernel SHA-256, empty next entry, successful boot, SELinux enforcing and zero failed units. Neither the TPM device nor the firmware event log was present. No hardware quote or boot trial. Private test receipt SHA-256 `092222e691df5deda3dbc972a9774b86210d7cf304605d59626c5344032b1b80`.

### Release manifest retest with Platform 550c58c1 on 15 December

[Distributions 1a9c590e](https://github.com/aurora-silicon/aurora-distributions/commit/1a9c590e22f3a21c178437f194739b35d3efc6cb) with [Platform 550c58c1](https://github.com/aurora-silicon/aurora-platform/commit/550c58c17a69e5354649b75b9dfed40a98e4f543) and Python cryptography 50.0.0 accepted all four signed channel fixtures. Both signatures per channel round-tripped through the ASIG codec with 128 and 7,261 bytes used in separate 8,192-byte frames. All 48 mismatches were refused, including old, missing and padded lengths. Fixture SHA-256 `af09c03b23391edef4367000c595f7b7ae0c25fc94543904a3fac2516e06d897`. Saved EDGE `07adaadd88ab`, Aura `dev-8785b07e4bf4`, boot ID and default remained unchanged. Unprivileged userspace only. No TPM or firmware event log on this boot.

### DMA audit on 15 December

Saved 07adaadd88ab and Aura dev-8785b07e4bf4 reported 12 DMA, 13 DMA-FQ and 0 identity groups. At c4a1f8b4 the default policy returned FAIL (13) and the stricter policy returned FAIL (13). [Fleet observations and limits](../fleet/20261215-boot-attestation-dma.md). P3 remains unverified.

### Device challenge checks at 1e0fa35e

15 December at 23:52 AEDT. [Platform 1e0fa35e](https://github.com/aurora-silicon/aurora-platform/commit/1e0fa35e36477138e6c1ce22864459d09ff573ae) passed 14 of 14 synthetic tests in 5.867 seconds using temporary OpenSSL 3.5.9 in RAM. The loopback verifier matched the proposed v1 challenge vector. It refused signed responses using a plain nonce, an unrelated quote key or a twice-hashed PCR composite. A malformed submission spent its challenge. These are synthetic evidence checks using the Stage 1 verifier at 37e0b92b. The service refused hardware admission even when both components verified. All tests ran unprivileged in RAM.

Saved 07adaadd88ab and dev-8785b07e4bf4 were unchanged. Readback matched on both sides for boot ID, kernel SHA-256, empty next entry, successful boot, SELinux enforcing and zero failed units. Neither the TPM device nor the firmware event log was present. No hardware quote or boot trial. Private test receipt SHA-256 `8f2addadf3330225c533ae4b71e33a047ff10be77ab89a75e3090b0aa7e06186`.

### Release manifest retest with Platform 37e0b92b on 15 December

[Distributions 1a9c590e](https://github.com/aurora-silicon/aurora-distributions/commit/1a9c590e22f3a21c178437f194739b35d3efc6cb) with [Platform 37e0b92b](https://github.com/aurora-silicon/aurora-platform/commit/37e0b92b7b7bcefb9dbe71dfe53d1673b090f99a) and Python cryptography 50.0.0 accepted all four signed channel fixtures. Both signatures per channel round-tripped through the ASIG codec with 128 and 7,261 bytes used in separate 8,192-byte frames. All 48 mismatches were refused, including old, missing and padded lengths. Fixture SHA-256 `ffe7e0bc87967e1699d029351e13cd2f32609a48f0d86008a8a316ed840bad69`. Saved EDGE `07adaadd88ab`, Aura `dev-8785b07e4bf4`, boot ID and default remained unchanged. Unprivileged userspace only. Device and firmware event logs were outside this test.

### Device challenge checks at 231d2c88

16 December at 00:13 AEDT. [Platform 231d2c88](https://github.com/aurora-silicon/aurora-platform/commit/231d2c88774e3778f937e50dbcf8a0d85508bad1) passed 14 of 14 synthetic tests in 5.942 seconds using temporary OpenSSL 3.5.9 in RAM. The loopback verifier matched the proposed v1 challenge vector. It refused signed responses using a plain nonce, an unrelated quote key or a twice-hashed PCR composite. A malformed submission spent its challenge. These are synthetic evidence checks using the Stage 1 verifier in main at 214d554a. The service refused hardware admission even when both components verified. All tests ran unprivileged in RAM.

Saved 07adaadd88ab and dev-8785b07e4bf4 were unchanged. Readback matched on both sides for boot ID, kernel SHA-256, empty next entry, successful boot, SELinux enforcing and zero failed units. Neither the TPM device nor the firmware event log was present. No hardware quote or boot trial. Private test receipt SHA-256 `8ec1ba48687c938f4cdf8a5f8ca484357c76a5993a562585683d2c79125a145e`.

[DMA checks on the saved fleet](../fleet/20261216-boot-attestation-dma.md). This Mac failed both policies.
