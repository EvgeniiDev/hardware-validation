# j615 saved Linux boot attestation · 14 December 2026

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
| IOMMU groups | 11 DMA, 14 DMA-FQ, 1 identity |
| /dev/sep-key | present |
| /dev/tpm0 and binary_bios_measurements | Both absent |
| SELinux / failed units / next entry | Enforcing / 0 / empty |

Group types alone do not establish isolation of the monitor. A SEP device node alone does not establish custody of a TPM key. [Secure boot tracking](https://github.com/aurora-silicon/aurora-platform/issues/57).

## Trial readiness on saved Linux

Read-only follow-up on 14 December 2026 between 15:34 and 15:36 AEDT. Both chosen EFI partition names resolved to the same mounted ESP. Checked the backing device against the mount and used statvfs for free space. Read the watchdog policy through sysfs and the system manager. The watchdog device stayed unopened by this check.

| Check | Observation |
| --- | --- |
| OS firmware version reported by Aura | 27.2 |
| Named ESP free / capacity in bytes | 260366336 / 524288000 |
| Trial marker, trial payload and isolated EFI directory | All absent |
| Watchdog state / timeout | active / 60 seconds |
| Watchdog handle_boot_enabled / open_timeout | Y / 0 |
| System manager runtime watchdog interval | 1min |
| Running kernel matches default / SELinux / failed units / next entry | Yes / Enforcing / 0 / empty |

No trial was armed. No reboot or recovery test took place. The [watchdog core](https://github.com/aurora-silicon/linux/blob/735485e60c8cc28bd195ea846793cd54a53c916c/drivers/watchdog/watchdog_dev.c#L70-L74) has no first-open deadline with this setting. Recovery through a Linux or network stall remains unverified.

## Installed UKI inputs on 14 December

The saved kernel image is 69,585,408 bytes and the matching initramfs is 58,961,098 bytes. The named EFI system partition had 260,366,336 free bytes. The TPM device and firmware log remain absent. The running kernel matched the saved default with SELinux Enforcing, no next entry and zero failed units.

A native [aurora-platform 4d7812a5e2f9](https://github.com/aurora-silicon/aurora-platform/commit/4d7812a5e2f9d7c16ec289ac5d620fab31be5891) run used an isolated temporary root in memory, the installed ARM64 stub and an ephemeral db certificate from OpenSSL. The CLI built and verified a 128,686,088-byte signed UKI with ukify, sbsign and sbverify. SHA-256 comparisons matched the embedded kernel and initramfs to both source files. The synthetic command line included integrity lockdown, forced module signing, kexec disabled and IOMMU passthrough off.

One cluster-rounded output would leave 131,678,208 bytes before directory overhead, rollback or any other staging needs. This is a size estimate. The test removed its keys and images and never published to the ESP or booted the UKI. No evidence of installed enforcement or remote acceptance follows.

### External UKI source in an isolated root

Two copies of the measured signed UKI, rounded to EFI allocation units, would leave 2,990,080 bytes before any saved loader, directory growth or rollback reserve. With [aurora-platform 4d7812a5e2f9](https://github.com/aurora-silicon/aurora-platform/pull/73), a second native run put the signed UKI outside a mock ESP using the explicit output option. Two enable and disable cycles using that source each verified the copied UKI, checked the temporary configuration and restored a placeholder loader byte for byte. There was no second UKI in the mock ESP. All test files were removed.

The automatic kernel update hook still needs separate coverage. The installed loader and boot settings stayed untouched. Saved default, SELinux Enforcing, empty next entry and zero failed units were confirmed again.

### Root store update and rollback in memory

[aurora-platform ae58d46682f0](https://github.com/aurora-silicon/aurora-platform/commit/ae58d46682f05837e4a8d2af43ee8352dde429ef) ran natively with a disposable owner certificate and a temporary root. The first signed UKI (128,686,088 bytes) contained the installed kernel and initramfs, checked by SHA-256. A second build (128,686,088 bytes) used the same inputs and a synthetic newer version. With `UKI_STORE=root`, `hook add` installed the distinct verified image as the mock loader. `hook remove` restored the first image byte for byte. Verification passed on both versions and the restored loader. Removing the last version failed as expected. Disable restored the original placeholder. The mock ESP had no EFI/Linux directory.

The two images together would leave 2,990,080 bytes from 260,366,336 bytes free on the installed ESP, after rounding each to 4,096 bytes. A negative margin means an atomic refresh would exceed that budget. This estimate excludes directory growth and other updates.

The private root was removed. The saved default matched the running kernel, next entry was empty, SELinux was Enforcing and no units had failed. There was no live EFI write, package installation, reboot or TPM quote.

### Compressed kernel in a signed UKI

The installed kernel matched the unpacked EDGE archive by SHA-256. The [Linux EFI zboot wrapper](https://github.com/aurora-silicon/linux/blob/735485e60c8cc28bd195ea846793cd54a53c916c/drivers/firmware/efi/libstub/Makefile.zboot) decompresses to that image plus the zero padding specified by the kernel header. The wrapper was assembled separately from the release using its configuration and System.map.

[aurora-platform ae58d46682f0](https://github.com/aurora-silicon/aurora-platform/pull/74) built two versions with the installed initramfs in a private temporary root using a disposable owner key. We checked both embedded inputs and the signatures, updated the mock loader, restored the earlier UKI, confirmed last-image removal was refused and restored the placeholder on disable.

| Measure | Bytes |
| --- | ---: |
| Signed UKI with original kernel | 128,686,088 |
| Signed UKI with compressed kernel | 76,869,640 |
| Installed ESP free when sampled | 260,366,336 |
| Margin with original and compressed versions | 54,804,480 |
| Margin with both compressed versions | 106,618,880 |

A separate host test capped tmpfs at the sampled free space. It used the CLI's atomic copy routine with synthetic files rounded up to 4,096 bytes per allocation unit. The original pair fit in the available space. Transition, return, compressed update and rollback passed. These margins exclude directory growth and future package changes. The test does not cover FAT power loss or firmware boot.

The saved kernel still matched the default, next entry was empty, SELinux was Enforcing and there were zero failed units. Scratch was removed. The real ESP and boot policy were unchanged. No monitor TPM or event log was present, so physical attestation remains unverified.

### Loader writeback retest on 14 December

On the saved 27.2 installation, [aurora-platform 1f8deff999cb](https://github.com/aurora-silicon/aurora-platform/commit/1f8deff999cbac59755052e0103f502a25b4b190) signed and verified two compressed UKIs in a private temporary root. Each was 76,869,640 bytes. Selection, update, rollback, refusal to remove the last image and restoration of the placeholder loader passed. Scratch was removed. The saved kernel matched, next entry was empty, SELinux was Enforcing and zero units failed. No real EFI partition or boot policy changes. No TPM or event log was present.

A separate x86-64 Linux guest tested synthetic files at the sampled sizes on FAT32 with 4,096-byte clusters. At peak allocation, direct activation left 182,444,032 bytes free and an update left 106,618,880 bytes free. A one-cluster-short write kept the current loader and saved copy. Stopping the guest immediately after the copy returned left a dirty volume. A read-only remount confirmed the replacement and saved copy by SHA-256. This simulation cannot establish physical power-loss recovery or remote attestation.

## Stage 1 measurement and channel check

At 19:29:01 AEDT on the saved 27.2 boot, Stage 1 reported a single next-stage SHA-256 in the Linux device tree. It matched `aura/stage2.bin` on the mounted EFI partition named by this boot. A read-only check compared the SHA-256 of each available candidate with the recorded digest.

| EFI path | Bytes | SHA-256 | Matches |
|---|---:|---|---|
| `aura/stage2.bin` | 4,702,253 | `797b80b6250508ea661ee299970491555c75925dbcf3763b084e31c3e366f79c` | yes |
| `m1n1/boot.bin` | 4,593,208 | `ac4bd9b3b40830edd7ad83602d57b2d6fa4144d731bb3a4fd4fddadda3ce71e7` | no |

This is a local consistency check. Linux cannot authenticate the reporting loader from these bytes. Secure Boot was off, Setup Mode was on and the TPM guest property, TPM device and firmware event log were absent. There was no remote verdict.

The channel file at `/etc/aurora/channel` and all four Stage 1 metadata public key files under `/usr/share/aurora-stub/keys/stage1-metadata` were absent. None of `aurora-stub`, `upgrade-aura` or `upgrade-stub` was on the checked system PATH. No channel was selected.

The saved kernel matched the running kernel before and after the check. The next entry was empty, SELinux was Enforcing and zero units failed. No reboot, package installation, firmware or boot-file change occurred.

## Saved placement on 15 December

At 04:27:16 AEDT a read-only check of the Aura logs on Linux found Stage 1 b8c198bd. Stage 1 ran the saved image at its staging address. The aligned image occupied 4,718,592 bytes from the staging address to the reported firmware block. The retained Stage 2 log was nonempty but contained no matching runtime range.

The running kernel matched the saved default before and after the check, with no pending boot entry, SELinux Enforcing and zero failed units. Linux exposed neither /dev/tpm0 nor the binary firmware event log under securityfs. No TPM quote or verifier decision was obtained. This was a read of the existing boot. No candidate was installed or booted.

## Repeat on 15 December at 06:48:12 AEDT

Compared with the 04:27 read, the selected staging address moved down by 0x988000 bytes. The heap, payload end, firmware base and high-water mark moved by the same amount. The aligned image still occupied 4,718,592 bytes. The retained Stage 2 log again lacked a runtime range and version. The earlier Stage 2 version in this record was not independently reconfirmed. These observations concern the saved boot. The printed heap does not establish the lower limit of retained display allocations.

SecureBoot was 0, SetupMode was 1, lockdown was none, module signature enforcement was N and kexec_load_disabled was 0. Linux reported 27 IOMMU groups. The group count alone cannot establish isolation. No TPM device at /dev/tpm0 or binary event log was present. No quote or remote decision was possible.

The running kernel matched the saved default on both reads, next_entry was empty, SELinux was Enforcing and zero units failed. This read-only check made no changes and did not reboot the Mac.

## Saved boot on 15 December at 07:19:12 AEDT

Stage 1 b8c198bd again reported running the image where it was staged. Relative to 06:48, the reported heap, top and payload end moved up by 0x14c4000 bytes. Staging, the firmware block and the high-water mark moved up by 0x14cc000. The distance from the reported heap to staging grew by 32,768 bytes while the aligned image span stayed at 4,718,592 bytes. Recheck the live layout on each boot. The retained 16 KiB Stage 2 log contained neither the fixed-layout base nor the refusal range. The runtime address remains unconfirmed.

The saved 735485e60c8c kernel had SecureBoot 0, SetupMode 1, lockdown none, module signature enforcement N, kexec_load_disabled 0 and 27 IOMMU groups. Neither a TPM device nor the binary event log was present. No quote or remote decision was possible. This read-only check left the running kernel on the saved default, next_entry empty, SELinux Enforcing and zero failed units.

## UKI verification on 15 December 2026

At 10:42:36 AEDT the saved Linux boot ran `7.3.0-735485e60c8c-49092825627.1-aurora-edge` with Aura `dev-048369eb64c8`. Both `/dev/tpm0` and the binary firmware event log were absent. No quote or remote verdict was available.

An isolated Linux test used the installed kernel, initramfs and ARM64 EFI stub with a synthetic command line. The test built an unsigned UKI in memory and signed separate copies with two disposable keys. The publisher copy was 128,686,064 bytes. All nine checks with `aurora-secboot` (SHA-256 `c99aa7e064fc8786e94536dd4eae31ff2f4ddb11b77d14dd6e19c3f34f10cad2`) and native `sbverify` matched policy.

| KEY_OWNER | Owner signature | Publisher signature | Unsigned |
|---|---|---|---|
| owner | verified | refused | refused |
| both | verified | verified | refused |
| aurora | refused | verified | refused |

Publisher mode refused verification after removal of the test publisher certificate. Activation was refused and the temporary loader stayed unchanged. The temporary root was removed. These checks cover file verification only.

Before and after the check the running kernel matched the saved selection, next_entry was empty, SELinux was Enforcing and zero units failed. No reboot, installation, boot-file change or policy change occurred.

## Installed module signatures on 15 December 2026

At 13:11:19 AEDT the saved boot ran `7.3.0-735485e60c8c-49092825627.1-aurora-edge` with Aura `dev-048369eb64c8`. All 5,943 module files matched the EDGE archive by relative path and SHA-256, including the appended signatures. No missing, extra or changed module files were observed. The build host verified each detached CMS signature using only the corresponding build certificate. That certificate comes from the same build. Its publisher still needs independent authentication.

| SHA-256 input | Digest |
|---|---|
| Compressed modules archive | `4225a81383230064847eecc5f95f4afc75fb91fc0ba79947f1db62a6b0e02895` |
| Build certificate in DER | `ad5dc077d8ba4dec1e580e21b40ad4a4d458303ea4abcf076237aadcebf361e5` |
| Installed inventory | `c45f1c4ad5c1e96efc4488284a18a6d0bb0d13345de6f9d208d482a04af24a45` |

To reproduce the inventory, hash each path relative to the running kernel's module directory and each complete file with SHA-256. Sort by path digest, concatenate each binary path digest followed by its binary file digest, then hash the result with SHA-256.

UEFI Secure Boot and forced module signatures were off, lockdown was none and `kexec_load_disabled` was 0. IOMMU group counts were 11 DMA, 15 DMA-FQ and 1 identity. These counts cannot establish monitor isolation. No TPM device or firmware event log was available for a quote.

The inventory was read-only. The running kernel matched the saved selection before and after, the next entry was empty, SELinux was Enforcing and no units failed. No module was loaded for this check. No boot, signing policy or remote verdict changed.

## Combined UKI staging and rollback on 15 December 2026

At 18:17 AEDT J615 ran the saved Fedora installation on firmware 27.2 with kernel `7.3.0-735485e60c8c-49092825627.1-aurora-edge` and Aura `dev-048369eb64c8`. There was no trial marker, TPM device or firmware event log. Lockdown was none, module enforcement was off and kexec_load_disabled was 0. No physical verifier decision was available.

The [same integrated signer used on J413](../j413/20261214-boot-attestation.md#combined-uki-staging-and-rollback-on-15-december-2026) was tested in an isolated tmpfs root with a disposable certificate, test command line and placeholder EFI loader. The signed UKI measured 128,686,088 bytes. Its kernel and initramfs matched the installed files. Verification and the four command line checks passed. Enabling the temporary root selected the signed loader. An update with the same inputs replaced it. Removing that version restored its verified predecessor. Removal of the last verified version was refused. Disabling restored the placeholder. The source image stayed outside the simulated ESP.

The named ESP had 260,366,336 bytes free with a 4,096-byte allocation unit. Two copies would require 257,376,256 bytes even before directory overhead. The remaining 2,990,080 bytes do not establish that staging a full trial is safe. The test wrote no real boot files. The boot ID and digests of the installed kernel, initramfs, saved Stage 2 and EFI loader were unchanged. Temporary files were removed. The saved default matched the running kernel, the next entry was empty, SELinux was Enforcing and there were zero failed units. No image was booted during the test.

## Stage 2 diagnostic packing tests on 15 December 2026

At 18:41 AEDT the saved Fedora boot ran the [console tests at 2d47e6c2](https://github.com/aurora-silicon/aura/blob/2d47e6c2dd037d1f95024f7ae44d27fdf2fe4b26/tests/test_pack_logs.py) for [Aura 862](https://github.com/aurora-silicon/aura/pull/862) in a temporary memory filesystem. J615 compiled and ran all four tests on the Mac. All cases passed, including a 12-argument format, empty format and invalid ID.

This was a userspace test. The packed image was never booted. The temporary directory was removed. The saved default matched before and after, the next entry was empty, SELinux was Enforcing and there were zero failed units. Both checks found no TPM device and no measured boot log. No quote or remote verdict was obtained.

### 15 December · Native verifier replay on saved EDGE

The verifier ran on the Mac with kernel `735485e60c8c` and Aura `dev-048369eb64c8`. It consumed archived software TPM signatures and synthetic measurements in memory. Each reference used a test-only signing key, with the public key and manifest digests pinned separately from the loopback HTTP feed. The server stopped after the run. The release signing key was ephemeral.

| Input | Result |
|---|---|
| Matched release and measurements | 8 of 8 accepted |
| Changed Stage 1, Stage 2, U-Boot, kernel, command line or module inventory | 8 of 8 refused for each change, 48 total |
| Changed signed reference | 8 of 8 refused |

The Mac ran the appraisal. It supplied no fresh quote. Both the TPM device and firmware measurement log were absent on the saved boot. The running and saved kernels matched before and after, with the same boot ID, empty next entry, SELinux enforcing, boot success recorded and zero failed units.

### Fresh verifier challenges on 15 December

The unprivileged verifier on the saved Mac issued 56 distinct challenges. A separate isolated software TPM signed the responses with eight disposable lab keys, one per synthetic test profile. The previously signed test references and their independent pins stayed fixed.

| First submission | Decisions | Identical second submissions refused |
|---|---:|---:|
| Approved profile | 8 accepted | 8 |
| Change Stage 1, Stage 2, U-Boot, kernel, command line or module inventory individually | 48 refused | 48 |

A separate transcript check verified all 56 signatures and nonce bindings, reconstructed the measurement decisions and checked the recorded response codes. Local JSONL SHA-256 is 233513ae51014b2627363b312be02d06f06e9d94417112cd7c5930e985c541a3. The running and saved kernel matched before and after, boot ID unchanged, SELinux enforcing, no pending entry or failed units. No physical boot was measured by these tests. The Mac still had no TPM device or firmware event log.

### Hybrid release verification on 15 December

[Distribution signer and consumer](https://github.com/aurora-silicon/aurora-distributions/commit/5dbd70ace4c2bdbdc017de85fd9adc23fe358f7b) with [Platform manifest verifier](https://github.com/aurora-silicon/aurora-platform/blob/3d207ce2a614e3bddd08ccd951dfb8851d78f0b9/attestation/sep_stage1/manifest.py). The host signed a synthetic archive with disposable Ed25519 and ML-DSA-87 keys. Only the public fixture reached the Mac. On 735485e60c8c with OpenSSL 4.0.4, the unprivileged consumer checked the Recovery boot object against the selected release and channel.

| Channel | Approval | Refusals | JSON bytes |
|---|---:|---:|---:|
| Stable | 1 | 4 | 10,305 |
| Beta | 1 | 4 | 10,299 |
| Nightly | 1 | 4 | 10,308 |
| Edge | 1 | 4 | 10,299 |

Each channel refused a changed Mach-O digest, a changed channel and either missing signature. The exact run used public fixture SHA-256 21a18fe276b645b77196661fd0522295a9a332bece661d6c7d1a01e10c92fd00. The JSON is a separate document from any binary loader record.

A separate offline check of the 07adaadd diagnostic receipts matched the host output byte for byte. It verified one virtual UKI boot and 56 archived composite software TPM responses, including 8 approved profiles, 48 rejected changes and 56 recorded duplicate refusals. The archive SHA-256 was baba549d3af2d34423b09c51d93acdc0457347b5efb5034514ee59a0235bb7b1. These receipts are independent of the fresh challenge run above.

Both checks left the saved boot unchanged. No physical TPM, firmware event log, enrollment or boot-time hybrid enforcement was demonstrated.

### Joint Stage 1 and quote appraisal on 15 December

At 21:15 AEDT the saved J615 Linux boot ran the unprivileged [Platform integration tests](https://github.com/aurora-silicon/aurora-platform/blob/f2b70dca80c0259a2209de639b25cd9ae6711a41/attestation/test_stage1_service.py) from memory. OpenSSL 4.0.4 verified the Ed25519 and ML-DSA-87 manifest signatures with independently pinned public key hashes. All eight tests passed in 3.094 seconds with zero skipped. The certificates, signed device response, release and TPM quote were synthetic.

The loopback verifier checked the same fresh challenge on both proofs and compared the measured first event with the authenticated installation digest. Even with both components verified it returned HTTP 400 and REJECT because control of the quote key by the authenticated boot remains unproven. The suite also checked a stale response, duplicate submission, different device, expiry, trust pins, missing signatures and changes to Stage 1, Stage 2, U-Boot, UKI, command line and module inventory.

The running and saved kernel were both 735485e60c8c with Aura dev-048369eb64c8. Boot ID and kernel digest were unchanged, the next entry was empty, SELinux was enforcing and there were zero failed units. The Mac still had no TPM or firmware event log. No hardware attestation decision was made. Local receipt SHA-256 was `9257e378c7b7f46a10d5678a620dd8fc6fdcb05aa03602e3d351bacdedc0e4ae`.

### Hybrid Stage 1 release metadata on 15 December

On saved EDGE `735485e60c8c` with Aura `dev-048369eb64c8`, the unprivileged [release consumer](https://github.com/aurora-silicon/aurora-distributions/blob/780c5e57fc312652f8c02db78df2ebb05306be0f/scripts/stage1_hybrid.py) used [Platform](https://github.com/aurora-silicon/aurora-platform/blob/3d207ce2a614e3bddd08ccd951dfb8851d78f0b9/attestation/sep_stage1/manifest.py) with OpenSSL CLI 4.0.4. Only a public fixture and verification code ran on this Mac. The host generated disposable keys and a synthetic archive.

Stable, beta, nightly and edge each accepted the matching Mach-O digest and two valid signatures. Each refused a changed digest, a different channel, either missing signature and either invalid signature. Total 4 approvals and 24 refusals. Public fixture SHA-256 `6981f1804f198609bb85e8a50bbb0dac229c2ca9029daeffe39b7e4ee3fe56da`.

The kernel digest, boot ID and saved default were unchanged, with SELinux enforcing, no next entry and zero failed units. No reboot or enrollment. The saved boot exposed neither a TPM device nor a firmware log. This result covers userspace manifest verification only.

### Stage 1 service retest at 8775d0d6

At 21:40 AEDT, [Platform 8775d0d6](https://github.com/aurora-silicon/aurora-platform/commit/8775d0d6b42ff27bfba0e133916d7bcf6b1e8331) with the updated Stage 1 verifier at 3d2887c9 passed the same eight loopback integration tests on the promoted 07adaadd88ab saved Linux boot with dev-8785b07e4bf4 in 2.921 seconds. No skips. The unprivileged test used freshly generated synthetic inputs. Both components verified on the control and hardware admission remained closed. Boot ID, kernel digest, empty next entry, enforcing status and zero failed units were unchanged. The saved boot exposed neither a TPM device nor a firmware measurement log. The Mac supplied no physical quote. Local receipt SHA-256 was `3e9ed8d88d1baa114116c1d34e7e074ac0b46d9d46068569157f4aa777fb78f0`.

### Distribution manifest retest on 15 December

[Distributions 780c5e57](https://github.com/aurora-silicon/aurora-distributions/commit/780c5e57fc312652f8c02db78df2ebb05306be0f) with [Platform 3d2887c9](https://github.com/aurora-silicon/aurora-platform/commit/3d2887c9de28bcc14d23971a70c7aac818b4e0fb) and OpenSSL CLI 4.0.4 accepted all four signed channel fixtures and refused all 24 mismatches. Fixture SHA-256 `b09f06303de48a160f1d79aa5ac777ac23e9ea9bb3756bd63d0a2306dc1e1cff`. Saved EDGE `07adaadd88ab`, Aura `dev-8785b07e4bf4`, boot ID and default remained unchanged. Unprivileged userspace only. No TPM or firmware event log on this boot.

### Offline release checks at fc901543

15 December at 22:03 AEDT. [Platform fc901543](https://github.com/aurora-silicon/aurora-platform/commit/fc9015434500ad798685bc2754fafe5326b38641) passed 11 of 11 synthetic tests in 3.690 seconds using system OpenSSL 4.0.4. The tests exercised the two offline release checks without a device identity, the signed lab reference and the loopback service. The service refused hardware admission even when both components verified. All tests ran unprivileged in RAM.

Saved 07adaadd88ab and dev-8785b07e4bf4 were unchanged. Readback matched on both sides for boot ID, kernel SHA-256, empty next entry, successful boot, SELinux enforcing and zero failed units. Neither the TPM device nor the firmware event log was present. No hardware quote or boot trial. Private test receipt SHA-256 `66c01634967b2a7daea782da4b8c1971073ba2af34afd904d08261ab28c29046`.

### ASIG record lengths on 15 December

[Distributions 1a9c590e](https://github.com/aurora-silicon/aurora-distributions/commit/1a9c590e22f3a21c178437f194739b35d3efc6cb) with [Platform 9faec07b](https://github.com/aurora-silicon/aurora-platform/commit/9faec07b39d89a5cd5dd53a83ac9377a628f5012) and OpenSSL CLI 4.0.4 accepted all four signed channel fixtures. Both signatures per channel round-tripped through the ASIG codec with 128 and 7,261 bytes used in separate 8,192-byte frames. All 48 mismatches were refused, including old, missing and padded lengths. Fixture SHA-256 `02908feb56ae503c6b74691e093ec4f5961cd94434407f8ea21a51b817670098`. Saved EDGE `07adaadd88ab`, Aura `dev-8785b07e4bf4`, boot ID and default remained unchanged. Unprivileged userspace only. No TPM or firmware event log on this boot.

### ASIG release checks at 39b94e43

15 December at 22:27 AEDT. [Platform 39b94e43](https://github.com/aurora-silicon/aurora-platform/commit/39b94e43bd2083997e6a5a86b30adc40f6195bf2) passed 11 of 11 synthetic tests in 3.826 seconds using system OpenSSL 4.0.4. The verifier reconstructed two 8192-byte ASIG frames, checked 128 and 7261 used bytes and reported both frame hashes. The tests also covered signed device restrictions, the signed lab reference and the loopback service. The service refused hardware admission even when both components verified. All tests ran unprivileged in RAM.

Saved 07adaadd88ab and dev-8785b07e4bf4 were unchanged. Readback matched on both sides for boot ID, kernel SHA-256, empty next entry, successful boot, SELinux enforcing and zero failed units. Neither the TPM device nor the firmware event log was present. No hardware quote or boot trial. Private test receipt SHA-256 `3553372d54dd7188319fde436970806219225fb9b37ad9e450b35c423e2ff484`.

### Device challenge checks at 3c893d3d

15 December at 23:13 AEDT. [Platform 3c893d3d](https://github.com/aurora-silicon/aurora-platform/commit/3c893d3dced57f4141fed8b99a1ad25190474a16) passed 14 of 14 synthetic tests in 4.888 seconds using system OpenSSL 4.0.4. The loopback verifier matched the proposed v1 challenge vector. It refused signed responses using a plain nonce, an unrelated quote key or a twice-hashed PCR composite. A malformed submission spent its challenge. These are synthetic evidence checks using the Stage 1 verifier at 550c58c1. The service refused hardware admission even when both components verified. All tests ran unprivileged in RAM.

Saved 07adaadd88ab and dev-8785b07e4bf4 were unchanged. Readback matched on both sides for boot ID, kernel SHA-256, empty next entry, successful boot, SELinux enforcing and zero failed units. Neither the TPM device nor the firmware event log was present. No hardware quote or boot trial. Private test receipt SHA-256 `375ddca070ef488ccf888bc9c91e8a215860be8a9cbe509ecd701633d437e515`.

### Release manifest retest with Platform 550c58c1 on 15 December

[Distributions 1a9c590e](https://github.com/aurora-silicon/aurora-distributions/commit/1a9c590e22f3a21c178437f194739b35d3efc6cb) with [Platform 550c58c1](https://github.com/aurora-silicon/aurora-platform/commit/550c58c17a69e5354649b75b9dfed40a98e4f543) and OpenSSL CLI 4.0.4 accepted all four signed channel fixtures. Both signatures per channel round-tripped through the ASIG codec with 128 and 7,261 bytes used in separate 8,192-byte frames. All 48 mismatches were refused, including old, missing and padded lengths. Fixture SHA-256 `af09c03b23391edef4367000c595f7b7ae0c25fc94543904a3fac2516e06d897`. Saved EDGE `07adaadd88ab`, Aura `dev-8785b07e4bf4`, boot ID and default remained unchanged. Unprivileged userspace only. No TPM or firmware event log on this boot.

### Release manifest retest with Platform 37e0b92b on 15 December

[Distributions 1a9c590e](https://github.com/aurora-silicon/aurora-distributions/commit/1a9c590e22f3a21c178437f194739b35d3efc6cb) with [Platform 37e0b92b](https://github.com/aurora-silicon/aurora-platform/commit/37e0b92b7b7bcefb9dbe71dfe53d1673b090f99a) and OpenSSL CLI 4.0.4 accepted all four signed channel fixtures. Both signatures per channel round-tripped through the ASIG codec with 128 and 7,261 bytes used in separate 8,192-byte frames. All 48 mismatches were refused, including old, missing and padded lengths. Fixture SHA-256 `ffe7e0bc87967e1699d029351e13cd2f32609a48f0d86008a8a316ed840bad69`. Saved EDGE `07adaadd88ab`, Aura `dev-8785b07e4bf4`, boot ID and default remained unchanged. Unprivileged userspace only. No TPM or firmware event log on this boot.

### DMA audit on 15 December

Saved 07adaadd88ab and Aura dev-8785b07e4bf4 reported 11 DMA, 15 DMA-FQ and 1 identity groups. At c4a1f8b4 the default policy returned FAIL (18) and the stricter policy returned FAIL (19). [Fleet observations and limits](../fleet/20261215-boot-attestation-dma.md). P3 remains unverified.

### Device challenge checks at 1e0fa35e

15 December at 23:51 AEDT. [Platform 1e0fa35e](https://github.com/aurora-silicon/aurora-platform/commit/1e0fa35e36477138e6c1ce22864459d09ff573ae) passed 14 of 14 synthetic tests in 4.889 seconds using system OpenSSL 4.0.4. The loopback verifier matched the proposed v1 challenge vector. It refused signed responses using a plain nonce, an unrelated quote key or a twice-hashed PCR composite. A malformed submission spent its challenge. These are synthetic evidence checks using the Stage 1 verifier at 37e0b92b. The service refused hardware admission even when both components verified. All tests ran unprivileged in RAM.

Saved 07adaadd88ab and dev-8785b07e4bf4 were unchanged. Readback matched on both sides for boot ID, kernel SHA-256, empty next entry, successful boot, SELinux enforcing and zero failed units. Neither the TPM device nor the firmware event log was present. No hardware quote or boot trial. Private test receipt SHA-256 `2f3a6ecb3b8c0ae9cf803c2bbf9e8bb8f5754e54fecc4340e51fc084f2e5f6aa`.

### Device challenge checks at 231d2c88

16 December at 00:12 AEDT. [Platform 231d2c88](https://github.com/aurora-silicon/aurora-platform/commit/231d2c88774e3778f937e50dbcf8a0d85508bad1) passed 14 of 14 synthetic tests in 4.952 seconds using system OpenSSL 4.0.4. The loopback verifier matched the proposed v1 challenge vector. It refused signed responses using a plain nonce, an unrelated quote key or a twice-hashed PCR composite. A malformed submission spent its challenge. These are synthetic evidence checks using the Stage 1 verifier in main at 214d554a. The service refused hardware admission even when both components verified. All tests ran unprivileged in RAM.

Saved 07adaadd88ab and dev-8785b07e4bf4 were unchanged. Readback matched on both sides for boot ID, kernel SHA-256, empty next entry, successful boot, SELinux enforcing and zero failed units. Neither the TPM device nor the firmware event log was present. No hardware quote or boot trial. Private test receipt SHA-256 `86f6d0e4480b779c85c1f354a1886a1249d7622b25bf035b339dfc67cc8f7c9e`.

[DMA checks on the saved fleet](../fleet/20261216-boot-attestation-dma.md). This Mac failed both policies.
