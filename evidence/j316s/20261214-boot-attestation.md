# j316s saved Linux boot attestation · 14 December 2026

**Unavailable on this boot.** No monitor TPM, TPM device or TCG event log was available for a fresh quote. No verifier decision was possible. This check covers the installed boot only. It preserves separate guarded secure-boot trials.

Read-only checks used uname, the chosen device tree properties, EFI variable bytes after the four-byte attributes, securityfs, kernel module parameters, sysctl and IOMMU group types.

| Check | Observation |
| --- | --- |
| Running kernel | 7.3.0-488bd03352d9-49145209430.1-aurora-edge |
| Stage 1 | 1.0.0b20-179-gb8c198bd |
| Stage 2 | dev-0b0660152462 |
| Trial marker and TPM guest property | Both absent |
| SecureBoot / SetupMode | 0 / 1 |
| Lockdown | [none] integrity confidentiality |
| Module signature enforcement | N |
| kexec_load_disabled | 0 |
| IOMMU groups | 16 DMA, 11 DMA-FQ |
| /dev/sep-key | present |
| /dev/tpm0 and binary_bios_measurements | Both absent |
| SELinux / failed units / next entry | Enforcing / 0 / empty |

Group types alone do not establish isolation of the monitor. A SEP device node alone does not establish custody of a TPM key. [Secure boot tracking](https://github.com/aurora-silicon/aurora-platform/issues/57).

## Trial readiness on saved Linux

Read-only follow-up on 14 December 2026 between 15:58 and 15:59 AEDT. Both chosen EFI partition names resolved to the same mounted ESP. Verified the saved entry against the single matching custom.cfg menu entry, its default assignment and the running kernel filename. The standard grubby lookup had only returned the boot directory. Checked the backing device against the mount and used statvfs for free space. Read the watchdog policy through sysfs and the system manager. The watchdog device stayed unopened by this check.

| Check | Observation |
| --- | --- |
| OS firmware version reported by Aura | 27.2 |
| Named ESP free / capacity in bytes | 237637632 / 524288000 |
| Trial marker, trial payload and isolated EFI directory | All absent |
| Watchdog state / timeout | active / 60 seconds |
| Watchdog handle_boot_enabled / open_timeout | Y / 0 |
| System manager runtime watchdog interval | 1min |
| Running kernel matches default / SELinux / failed units / next entry | Yes / Enforcing / 0 / empty |

No trial was armed. No reboot or recovery test took place. The [watchdog core](https://github.com/aurora-silicon/linux/blob/488bd03352d9604fe7fc4d70fd19891f556ecb0a/drivers/watchdog/watchdog_dev.c#L70-L74) has no first-open deadline with this setting. Recovery through a Linux or network stall remains unverified.

### Root store update and rollback in memory

[aurora-platform ae58d46682f0](https://github.com/aurora-silicon/aurora-platform/commit/ae58d46682f05837e4a8d2af43ee8352dde429ef) ran natively with a disposable owner certificate and a temporary root. The first signed UKI (126,356,488 bytes) contained the installed kernel and initramfs, checked by SHA-256. A second build (126,356,488 bytes) used the same inputs and a synthetic newer version. With `UKI_STORE=root`, `hook add` installed the distinct verified image as the mock loader. `hook remove` restored the first image byte for byte. Verification passed on both versions and the restored loader. Removing the last version failed as expected. Disable restored the original placeholder. The mock ESP had no EFI/Linux directory.

The two images together would leave -15,077,376 bytes from 237,637,632 bytes free on the installed ESP, after rounding each to 4,096 bytes. A negative margin means an atomic refresh would exceed that budget. This estimate excludes directory growth and other updates.

The private root was removed. The saved default matched the running kernel, next entry was empty, SELinux was Enforcing and no units had failed. There was no live EFI write, package installation, reboot or TPM quote.

The saved kernel matched the single image in the selected custom GRUB entry. The GRUB environment listing and custom menu contents were unchanged after the rehearsal. The live system still exposed neither a TPM device nor the TPM binary event log. Module enforcement was off, lockdown was inactive and kexec remained enabled.

### Compressed kernel in a signed UKI

The installed kernel matched the unpacked EDGE archive by SHA-256. The [Linux EFI zboot wrapper](https://github.com/aurora-silicon/linux/blob/488bd03352d9604fe7fc4d70fd19891f556ecb0a/drivers/firmware/efi/libstub/Makefile.zboot) decompresses to that image plus the zero padding specified by the kernel header. The wrapper was assembled separately from the release using its configuration and System.map.

[aurora-platform ae58d46682f0](https://github.com/aurora-silicon/aurora-platform/pull/74) built two versions with the installed initramfs in a private temporary root using a disposable owner key. We checked both embedded inputs and the signatures, updated the mock loader, restored the earlier UKI, confirmed last-image removal was refused and restored the placeholder on disable.

| Measure | Bytes |
| --- | ---: |
| Signed UKI with original kernel | 126,356,488 |
| Signed UKI with compressed kernel | 74,581,000 |
| Installed ESP free when sampled | 237,637,632 |
| Margin with original and compressed versions | 36,696,064 |
| Margin with both compressed versions | 88,469,504 |

A separate host test capped tmpfs at the sampled free space. It used the CLI's atomic copy routine with synthetic files rounded up to 4,096 bytes per allocation unit. The original pair ran out of space and preserved the original loader. Transition, return, compressed update and rollback passed. These margins exclude directory growth and future package changes. The test does not cover FAT power loss or firmware boot.

The saved kernel still matched the default, next entry was empty, SELinux was Enforcing and there were zero failed units. Scratch was removed. The real ESP and boot policy were unchanged. No monitor TPM or event log was present, so physical attestation remains unverified.

### Loader writeback retest on 14 December

On the saved 27.2 installation, [aurora-platform 1f8deff999cb](https://github.com/aurora-silicon/aurora-platform/commit/1f8deff999cbac59755052e0103f502a25b4b190) signed and verified two compressed UKIs in a private temporary root. Each was 74,581,000 bytes. Selection, update, rollback, refusal to remove the last image and restoration of the placeholder loader passed. Scratch was removed. The saved kernel matched, next entry was empty, SELinux was Enforcing and zero units failed. No real EFI partition or boot policy changes. No TPM or event log was present.

A separate x86-64 Linux guest tested synthetic files at the sampled sizes on FAT32 with 4,096-byte clusters. At peak allocation, direct activation left 162,004,992 bytes free and an update left 88,469,504 bytes free. A one-cluster-short write kept the current loader and saved copy. Stopping the guest immediately after the copy returned left a dirty volume. A read-only remount confirmed the replacement and saved copy by SHA-256. This simulation cannot establish physical power-loss recovery or remote attestation.

## EFI space check, 14 December

On the saved 27.2 boot the named EFI partition had 237,637,632 bytes available, with 4,096-byte clusters. The allocated file and directory sizes accounted for 285,495,296 bytes in use. The installed initramfs measured 56,631,326 bytes.

The installed Zstandard archive expanded to 195,912,704 bytes. Recompressing the complete archive with single-threaded XZ level 6 and CRC32 produced 44,574,316 bytes. Decompression reproduced every input byte. Nothing was removed. In a private tmpfs root, [aurora-platform 1f8deff999cb](https://github.com/aurora-silicon/aurora-platform/commit/1f8deff999cbac59755052e0103f502a25b4b190) built and verified two 62,523,912-byte UKIs with the same compressed EFI kernel. Selection, update, fallback, last-image refusal and restoration of the placeholder loader passed. Scratch was removed.

A separate FAT32 guest simulated these sizes. At peak allocation, replacing the prior Zstandard-initramfs UKI left 100,528,128 bytes and updating between the new versions left 112,586,752 bytes. A one-cluster-short update preserved the loader and its saved copy. The cleanly unmounted volume passed fsck.fat -n. The first transition clears 100 MB by only 528,128 bytes and falls below 100 MiB. No physical boot with this archive or package upgrade was tested.

The installed ESP, initramfs and boot policy were unchanged. The saved kernel matched, next entry was empty, SELinux was Enforcing and zero units failed. No TPM or firmware event log was present for attestation.

## Stage 1 measurement and channel check

At 19:34:03 AEDT on the saved 27.2 boot, Stage 1 reported a single next-stage SHA-256 in the Linux device tree. It matched `m1n1/boot.bin` on the mounted EFI partition named by this boot. A read-only check compared the SHA-256 of each available candidate with the recorded digest.

| EFI path | Bytes | SHA-256 | Matches |
|---|---:|---|---|
| `m1n1/boot.bin` | 4,739,512 | `edf891c02165b74559cfba4075798f8ad716a5c21be74986556daf9a35c4a1f9` | yes |

This is a local consistency check. Linux cannot authenticate the reporting loader from these bytes. Secure Boot was off, Setup Mode was on and the TPM guest property, TPM device and firmware event log were absent. There was no remote verdict.

The channel file at `/etc/aurora/channel` and all four Stage 1 metadata public key files under `/usr/share/aurora-stub/keys/stage1-metadata` were absent. None of `aurora-stub`, `upgrade-aura` or `upgrade-stub` was on the checked system PATH. No channel was selected.

The saved kernel matched the running kernel before and after the check. The next entry was empty, SELinux was Enforcing and zero units failed. No reboot, package installation, firmware or boot-file change occurred.

## 15 December 2026, 09:00 AEDT

Read-only checks of the saved 27.2 installation found kernel `7.3.0-488bd03352d9-49145209430.1-aurora-edge`, Stage 1 `1.0.0b20-179-gb8c198bd` and Stage 2 `dev-0b0660152462`. The retained Stage 1 log reported in-place staging. The firmware block began 4,751,360 bytes after the staging address. The Stage 2 payload end was 11,508 bytes below that boundary and the reported heap matched the high-water mark. The retained Stage 2 log contained no explicit runtime range.

SecureBoot was 0, SetupMode was 1, module signature enforcement was N, lockdown was none and kexec_load_disabled was 0. Linux exposed 28 IOMMU groups. The count alone cannot establish DMA isolation. The TPM guest property, /dev/tpm0 and binary event log were absent. No quote or verifier verdict was available.

The first check used grubby and did not resolve the running kernel as the default. At 09:01 AEDT, resolving saved_entry in the custom GRUB menu confirmed that it selects the running kernel. No trial was active, next_entry was empty, SELinux was Enforcing and zero units failed. Both reads left the boot state unchanged.

## UKI verification on 15 December 2026

At 10:42:39 AEDT the saved Linux boot ran `7.3.0-488bd03352d9-49145209430.1-aurora-edge` with Aura `dev-0b0660152462`. Both `/dev/tpm0` and the binary firmware event log were absent. No quote or remote verdict was available.

An isolated Linux test used the installed kernel, initramfs and ARM64 EFI stub with a synthetic command line. The test built an unsigned UKI in memory and signed separate copies with two disposable keys. The publisher copy was 126,356,464 bytes. All nine checks with `aurora-secboot` (SHA-256 `c99aa7e064fc8786e94536dd4eae31ff2f4ddb11b77d14dd6e19c3f34f10cad2`) and native `sbverify` matched policy.

| KEY_OWNER | Owner signature | Publisher signature | Unsigned |
|---|---|---|---|
| owner | verified | refused | refused |
| both | verified | verified | refused |
| aurora | refused | verified | refused |

Publisher mode refused verification after removal of the test publisher certificate. Activation was refused and the temporary loader stayed unchanged. The temporary root was removed. These checks cover file verification only.

Before and after the check the running kernel matched the saved selection, next_entry was empty, SELinux was Enforcing and zero units failed. No reboot, installation, boot-file change or policy change occurred.

## Installed module signatures on 15 December 2026

At 13:11:36 AEDT the saved boot ran `7.3.0-488bd03352d9-49145209430.1-aurora-edge` with Aura `dev-0b0660152462`. All 5,945 module files matched the EDGE archive by relative path and SHA-256, including the appended signatures. No missing, extra or changed module files were observed. The build host verified each detached CMS signature using only the corresponding build certificate. That certificate comes from the same build. Its publisher still needs independent authentication.

| SHA-256 input | Digest |
|---|---|
| Compressed modules archive | `92701d830b53f362ed0f72f0ef2890a6f0087615c5f174b1dd33e02927ab6fec` |
| Build certificate in DER | `73300b5dbec514432dc019bd1b737a47621aad932eb9a3945d52dc44969bef16` |
| Installed inventory | `a6d3eb1fba49761137e14d5b2116f751f05ca7321c844b46e282464b5d23529f` |

To reproduce the inventory, hash each path relative to the running kernel's module directory and each complete file with SHA-256. Sort by path digest, concatenate each binary path digest followed by its binary file digest, then hash the result with SHA-256.

UEFI Secure Boot and forced module signatures were off, lockdown was none and `kexec_load_disabled` was 0. IOMMU group counts were 17 DMA, 11 DMA-FQ and 0 identity. These counts cannot establish monitor isolation. No TPM device or firmware event log was available for a quote.

The inventory was read-only. The running kernel matched the saved selection before and after, the next entry was empty, SELinux was Enforcing and no units failed. No module was loaded for this check. No boot, signing policy or remote verdict changed.

## Hosted module signatures on 15 December 2026

At 19:00:24 AEDT J316s ran `7.3.0+` from [07adaadd88ab](https://github.com/aurora-silicon/linux/commit/07adaadd88abfb8a267ce1dbe38487df10395319) with Aura `dev-8785b07e4bf4`. All 5,946 module files matched the [hosted build](https://github.com/aurora-silicon/cloud-build/actions/runs/49415514144) by relative path and complete file hash. The installed kernel matched the decompressed Image before and after the inventory. The release string alone cannot identify this build.

The hosted archive supplied the matching System.map and Image. Read the single DER certificate from the kernel's system_certificate_list using the declared size and verify every detached module signature with OpenSSL CMS using only this signer. The first module failed verification with the previous build certificate and with changed content. This checks consistency within the build. Independent publisher authentication is still required.

| SHA-256 input | Digest |
|---|---|
| Decompressed kernel | `8797f741980601da87e34906928d8f6816f9b9b08d17d0440057944b9ecdfd37` |
| Compressed modules archive | `14b0ae3c9bd009b0aa7c6a09a6a30f947d9e55932dadf8332155658effbbba92` |
| Embedded public certificate | `c2190a928fe7bf87ed1f6c0cb0bf7d158693a5c1b4b65cbe0a699212855572f3` |
| Installed inventory using the method above | `04b420eacb9798a7c2510e1a3a9862ad5bebb1f040bd74efae6028313ba3fd9c` |

UEFI Secure Boot and forced module signatures were off, lockdown was none and `kexec_load_disabled` was 0. IOMMU group counts were 17 DMA, 11 DMA-FQ and 0 identity. No TPM device or firmware event log was available for a quote.

The boot stayed unchanged with the default selected, next entry empty, no trial marker, SELinux Enforcing and zero failed units. This read-only check did not install, load or boot anything. Physical remote verdicts remain unrun.

### Hybrid Stage 1 release metadata on 15 December

On saved EDGE `07adaadd88ab` with Aura `dev-8785b07e4bf4`, the unprivileged [release consumer](https://github.com/aurora-silicon/aurora-distributions/blob/780c5e57fc312652f8c02db78df2ebb05306be0f/scripts/stage1_hybrid.py) used [Platform](https://github.com/aurora-silicon/aurora-platform/blob/3d207ce2a614e3bddd08ccd951dfb8851d78f0b9/attestation/sep_stage1/manifest.py) with OpenSSL CLI 4.0.4. Only a public fixture and verification code ran on this Mac. The host generated disposable keys and a synthetic archive.

Stable, beta, nightly and edge each accepted the matching Mach-O digest and two valid signatures. Each refused a changed digest, a different channel, either missing signature and either invalid signature. Total 4 approvals and 24 refusals. Public fixture SHA-256 `3f21ecfa606482f22a9ab4f80a8c4816697cb59a4cf26a3368b679050bbd14db`.

The kernel digest, boot ID and saved default were unchanged, with SELinux enforcing, no next entry and zero failed units. No reboot or enrollment. The saved boot exposed neither a TPM device nor a firmware log. This result covers userspace manifest verification only.

### Joint Stage 1 and quote appraisal on 15 December

The saved 07adaadd88ab boot ran [eight Platform service tests](https://github.com/aurora-silicon/aurora-platform/blob/f2b70dca80c0259a2209de639b25cd9ae6711a41/attestation/test_stage1_service.py) in memory at 21:21 AEDT. All eight passed in 3.367 seconds with no skips. OpenSSL 4.0.4 verified both Ed25519 and ML-DSA-87 on test metadata. Device responses, certificates and quotes were synthetic.

The loopback service checked both responses to a fresh challenge and compared the installation measurement with the first PCR event. It returned HTTP 400 REJECT even on matching components because control of the quote key by the authenticated boot remains unproven. Separate checks covered six measurement changes, device and issuer pins, expiry, stale responses and duplicate submissions.

GRUB saved entry `aurora-ref-7.3.0+` matched the running kernel. The default-kernel query returned `boot`, so the saved entry was read separately. Boot ID, kernel digest and Aura dev-8785b07e4bf4 were unchanged. The next entry was empty, SELinux enforcing and zero units failed. Neither the TPM device nor firmware log was present. No physical quote or admission decision was made. Local receipt SHA-256 was `079e722bf5024e3b98bb327ea163d17eafabbd3ec5f68dae1f5fcca28ecab1a0`.

### Stage 1 service retest at 8775d0d6

At 21:28 AEDT, [Platform 8775d0d6](https://github.com/aurora-silicon/aurora-platform/commit/8775d0d6b42ff27bfba0e133916d7bcf6b1e8331) with the updated Stage 1 verifier at 3d2887c9 passed the same eight loopback integration tests on the saved Linux boot in 3.389 seconds. No skips. The unprivileged test used freshly generated synthetic inputs. Both components verified on the control and hardware admission remained closed. Boot ID, kernel digest, empty next entry, enforcing status and zero failed units were unchanged. The Mac supplied no physical quote. Local receipt SHA-256 was `614f4d3874a82a82f18d588f14efd648b47faba440ea185a6c9f4fffd43537eb`.

### Distribution manifest retest on 15 December

[Distributions 780c5e57](https://github.com/aurora-silicon/aurora-distributions/commit/780c5e57fc312652f8c02db78df2ebb05306be0f) with [Platform 3d2887c9](https://github.com/aurora-silicon/aurora-platform/commit/3d2887c9de28bcc14d23971a70c7aac818b4e0fb) and OpenSSL CLI 4.0.4 accepted all four signed channel fixtures and refused all 24 mismatches. Fixture SHA-256 `b09f06303de48a160f1d79aa5ac777ac23e9ea9bb3756bd63d0a2306dc1e1cff`. Saved EDGE `07adaadd88ab`, Aura `dev-8785b07e4bf4`, boot ID and default remained unchanged. Unprivileged userspace only. No TPM or firmware event log on this boot.

### Offline release checks at fc901543

15 December at 21:52 AEDT. [Platform fc901543](https://github.com/aurora-silicon/aurora-platform/commit/fc9015434500ad798685bc2754fafe5326b38641) passed 11 of 11 synthetic tests in 4.346 seconds using system OpenSSL 4.0.4. The tests exercised the two offline release checks without a device identity, the signed lab reference and the loopback service. The service refused hardware admission even when both components verified. All tests ran unprivileged in RAM.

Saved 07adaadd88ab and dev-8785b07e4bf4 were unchanged. Readback matched on both sides for boot ID, kernel SHA-256, empty next entry, successful boot, SELinux enforcing and zero failed units. Neither the TPM device nor the firmware event log was present. No hardware quote or boot trial. Private test receipt SHA-256 `457d3a913600c7be8c5708b64de7c2477570a96d9c25f90c0639480bda9f0ed1`.

### ASIG record lengths on 15 December

[Distributions 1a9c590e](https://github.com/aurora-silicon/aurora-distributions/commit/1a9c590e22f3a21c178437f194739b35d3efc6cb) with [Platform 9faec07b](https://github.com/aurora-silicon/aurora-platform/commit/9faec07b39d89a5cd5dd53a83ac9377a628f5012) and OpenSSL CLI 4.0.4 accepted all four signed channel fixtures. Both signatures per channel round-tripped through the ASIG codec with 128 and 7,261 bytes used in separate 8,192-byte frames. All 48 mismatches were refused, including old, missing and padded lengths. Fixture SHA-256 `02908feb56ae503c6b74691e093ec4f5961cd94434407f8ea21a51b817670098`. Saved EDGE `07adaadd88ab`, Aura `dev-8785b07e4bf4`, boot ID and default remained unchanged. Unprivileged userspace only. No TPM or firmware event log on this boot.

### ASIG release checks at 39b94e43

15 December at 22:24 AEDT. [Platform 39b94e43](https://github.com/aurora-silicon/aurora-platform/commit/39b94e43bd2083997e6a5a86b30adc40f6195bf2) passed 11 of 11 synthetic tests in 4.651 seconds using system OpenSSL 4.0.4. The verifier reconstructed two 8192-byte ASIG frames, checked 128 and 7261 used bytes and reported both frame hashes. The tests also covered signed device restrictions, the signed lab reference and the loopback service. The service refused hardware admission even when both components verified. All tests ran unprivileged in RAM.

Saved 07adaadd88ab and dev-8785b07e4bf4 were unchanged. Readback matched on both sides for boot ID, kernel SHA-256, empty next entry, successful boot, SELinux enforcing and zero failed units. Neither the TPM device nor the firmware event log was present. No hardware quote or boot trial. Private test receipt SHA-256 `17132888415571687a79beee2dd6e8c18d303aa71b61f2c467c10ca1a379454b`.

### Device challenge checks at 3c893d3d

15 December at 23:13 AEDT. [Platform 3c893d3d](https://github.com/aurora-silicon/aurora-platform/commit/3c893d3dced57f4141fed8b99a1ad25190474a16) passed 14 of 14 synthetic tests in 5.623 seconds using system OpenSSL 4.0.4. The loopback verifier matched the proposed v1 challenge vector. It refused signed responses using a plain nonce, an unrelated quote key or a twice-hashed PCR composite. A malformed submission spent its challenge. These are synthetic evidence checks using the Stage 1 verifier at 550c58c1. The service refused hardware admission even when both components verified. All tests ran unprivileged in RAM.

Saved 07adaadd88ab and dev-8785b07e4bf4 were unchanged. Readback matched on both sides for boot ID, kernel SHA-256, empty next entry, successful boot, SELinux enforcing and zero failed units. Neither the TPM device nor the firmware event log was present. No hardware quote or boot trial. Private test receipt SHA-256 `aae2fc6e50c7b98ad9de4cc8bfbb4edd1baf84ef345b8864756498ef816e0579`.

### Release manifest retest with Platform 550c58c1 on 15 December

[Distributions 1a9c590e](https://github.com/aurora-silicon/aurora-distributions/commit/1a9c590e22f3a21c178437f194739b35d3efc6cb) with [Platform 550c58c1](https://github.com/aurora-silicon/aurora-platform/commit/550c58c17a69e5354649b75b9dfed40a98e4f543) and OpenSSL CLI 4.0.4 accepted all four signed channel fixtures. Both signatures per channel round-tripped through the ASIG codec with 128 and 7,261 bytes used in separate 8,192-byte frames. All 48 mismatches were refused, including old, missing and padded lengths. Fixture SHA-256 `af09c03b23391edef4367000c595f7b7ae0c25fc94543904a3fac2516e06d897`. Saved EDGE `07adaadd88ab`, Aura `dev-8785b07e4bf4`, boot ID and default remained unchanged. Unprivileged userspace only. No TPM or firmware event log on this boot.

### Release manifest retest with Platform 37e0b92b on 15 December

[Distributions 1a9c590e](https://github.com/aurora-silicon/aurora-distributions/commit/1a9c590e22f3a21c178437f194739b35d3efc6cb) with [Platform 37e0b92b](https://github.com/aurora-silicon/aurora-platform/commit/37e0b92b7b7bcefb9dbe71dfe53d1673b090f99a) and OpenSSL CLI 4.0.4 accepted all four signed channel fixtures. Both signatures per channel round-tripped through the ASIG codec with 128 and 7,261 bytes used in separate 8,192-byte frames. All 48 mismatches were refused, including old, missing and padded lengths. Fixture SHA-256 `ffe7e0bc87967e1699d029351e13cd2f32609a48f0d86008a8a316ed840bad69`. Saved EDGE `07adaadd88ab`, Aura `dev-8785b07e4bf4`, boot ID and default remained unchanged. Unprivileged userspace only. No TPM or firmware event log on this boot.

### DMA audit on 15 December

Saved 07adaadd88ab and Aura dev-8785b07e4bf4 reported 17 DMA, 11 DMA-FQ and 0 identity groups. At c4a1f8b4 the default policy returned FAIL (11) and the stricter policy returned FAIL (11). [Fleet observations and limits](../fleet/20261215-boot-attestation-dma.md). P3 remains unverified.

### Device challenge checks at 1e0fa35e

15 December at 23:52 AEDT. [Platform 1e0fa35e](https://github.com/aurora-silicon/aurora-platform/commit/1e0fa35e36477138e6c1ce22864459d09ff573ae) passed 14 of 14 synthetic tests in 5.638 seconds using system OpenSSL 4.0.4. The loopback verifier matched the proposed v1 challenge vector. It refused signed responses using a plain nonce, an unrelated quote key or a twice-hashed PCR composite. A malformed submission spent its challenge. These are synthetic evidence checks using the Stage 1 verifier at 37e0b92b. The service refused hardware admission even when both components verified. All tests ran unprivileged in RAM.

Saved 07adaadd88ab and dev-8785b07e4bf4 were unchanged. Readback matched on both sides for boot ID, kernel SHA-256, empty next entry, successful boot, SELinux enforcing and zero failed units. Neither the TPM device nor the firmware event log was present. No hardware quote or boot trial. Private test receipt SHA-256 `215fcffc0ffe0fafb91b4088991d546a3757fd0a178a656b4ae5e6fe7e4771c9`.

### Device challenge checks at 231d2c88

16 December at 00:12 AEDT. [Platform 231d2c88](https://github.com/aurora-silicon/aurora-platform/commit/231d2c88774e3778f937e50dbcf8a0d85508bad1) passed 14 of 14 synthetic tests in 5.747 seconds using system OpenSSL 4.0.4. The loopback verifier matched the proposed v1 challenge vector. It refused signed responses using a plain nonce, an unrelated quote key or a twice-hashed PCR composite. A malformed submission spent its challenge. These are synthetic evidence checks using the Stage 1 verifier in main at 214d554a. The service refused hardware admission even when both components verified. All tests ran unprivileged in RAM.

Saved 07adaadd88ab and dev-8785b07e4bf4 were unchanged. Readback matched on both sides for boot ID, kernel SHA-256, empty next entry, successful boot, SELinux enforcing and zero failed units. Neither the TPM device nor the firmware event log was present. No hardware quote or boot trial. Private test receipt SHA-256 `bf39acf1fe1bbdd2ecb18839421be0595414a8500839b3688cba3aa60435490a`.

[DMA checks on the saved fleet](../fleet/20261216-boot-attestation-dma.md). This Mac failed both policies.
