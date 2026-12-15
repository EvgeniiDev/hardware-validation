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

### Root store update and rollback in memory

[aurora-platform ae58d46682f0](https://github.com/aurora-silicon/aurora-platform/commit/ae58d46682f05837e4a8d2af43ee8352dde429ef) ran natively with a disposable owner certificate and a temporary root. The first signed UKI (124,033,032 bytes) contained the installed kernel and initramfs, checked by SHA-256. A second build (124,033,032 bytes) used the same inputs and a synthetic newer version. With `UKI_STORE=root`, `hook add` installed the distinct verified image as the mock loader. `hook remove` restored the first image byte for byte. Verification passed on both versions and the restored loader. Removing the last version failed as expected. Disable restored the original placeholder. The mock ESP had no EFI/Linux directory.

The two images together would leave -41,041,920 bytes from 207,028,224 bytes free on the installed ESP, after rounding each to 4,096 bytes. A negative margin means an atomic refresh would exceed that budget. This estimate excludes directory growth and other updates.

The private root was removed. The saved default matched the running kernel, next entry was empty, SELinux was Enforcing and no units had failed. There was no live EFI write, package installation, reboot or TPM quote.

### Compressed kernel in a signed UKI

The installed kernel matched the unpacked EDGE archive by SHA-256. The [Linux EFI zboot wrapper](https://github.com/aurora-silicon/linux/blob/735485e60c8cc28bd195ea846793cd54a53c916c/drivers/firmware/efi/libstub/Makefile.zboot) decompresses to that image plus the zero padding specified by the kernel header. The wrapper was assembled separately from the release using its configuration and System.map.

[aurora-platform ae58d46682f0](https://github.com/aurora-silicon/aurora-platform/pull/74) built two versions with the installed initramfs in a private temporary root using a disposable owner key. We checked both embedded inputs and the signatures, updated the mock loader, restored the earlier UKI, confirmed last-image removal was refused and restored the placeholder on disable.

| Measure | Bytes |
| --- | ---: |
| Signed UKI with original kernel | 124,033,032 |
| Signed UKI with compressed kernel | 72,216,584 |
| Installed ESP free when sampled | 207,028,224 |
| Margin with original and compressed versions | 10,772,480 |
| Margin with both compressed versions | 62,586,880 |

A separate host test capped tmpfs at the sampled free space. It used the CLI's atomic copy routine with synthetic files rounded up to 4,096 bytes per allocation unit. The original pair ran out of space and preserved the original loader. Transition, return, compressed update and rollback passed. These margins exclude directory growth and future package changes. The test does not cover FAT power loss or firmware boot.

The saved kernel still matched the default, next entry was empty, SELinux was Enforcing and there were zero failed units. Scratch was removed. The real ESP and boot policy were unchanged. No monitor TPM or event log was present, so physical attestation remains unverified.

### Loader writeback retest on 14 December

On the saved 27.2 installation, [aurora-platform 1f8deff999cb](https://github.com/aurora-silicon/aurora-platform/commit/1f8deff999cbac59755052e0103f502a25b4b190) signed and verified two compressed UKIs in a private temporary root. Each was 72,216,584 bytes. Selection, update, rollback, refusal to remove the last image and restoration of the placeholder loader passed. Scratch was removed. The saved kernel matched, next entry was empty, SELinux was Enforcing and zero units failed. No real EFI partition or boot policy changes. No TPM or event log was present.

A separate x86-64 Linux guest tested synthetic files at the sampled sizes on FAT32 with 4,096-byte clusters. At peak allocation, direct activation left 133,758,976 bytes free and an update left 62,586,880 bytes free. A one-cluster-short write kept the current loader and saved copy. Stopping the guest immediately after the copy returned left a dirty volume. A read-only remount confirmed the replacement and saved copy by SHA-256. This simulation cannot establish physical power-loss recovery or remote attestation.

## EFI space check, 14 December

On the saved 27.2 boot the named EFI partition had 207,028,224 bytes available, with 4,096-byte clusters. The allocated file and directory sizes accounted for 316,104,704 bytes in use. The installed initramfs measured 54,308,115 bytes.

The installed Zstandard archive expanded to 195,306,496 bytes. Recompressing the complete archive with single-threaded XZ level 6 and CRC32 produced 43,001,984 bytes. Decompression reproduced every input byte. Nothing was removed. In a private tmpfs root, [aurora-platform 1f8deff999cb](https://github.com/aurora-silicon/aurora-platform/commit/1f8deff999cbac59755052e0103f502a25b4b190) built and verified two 60,910,600-byte UKIs with the same compressed EFI kernel. Selection, update, fallback, last-image refusal and restoration of the placeholder loader passed. Scratch was removed.

A separate FAT32 guest simulated these sizes. At peak allocation, replacing the prior Zstandard-initramfs UKI left 73,895,936 bytes and updating between the new versions left 85,204,992 bytes. A one-cluster-short update preserved the loader and its saved copy. The cleanly unmounted volume passed fsck.fat -n. Both operations fall below the 100 MB lab reserve. No physical boot with this archive or package upgrade was tested.

The installed ESP, initramfs and boot policy were unchanged. The saved kernel matched, next entry was empty, SELinux was Enforcing and zero units failed. No TPM or firmware event log was present for attestation.

## Stage 1 measurement and channel check

At 19:29:05 AEDT on the saved 27.2 boot, Stage 1 reported a single next-stage SHA-256 in the Linux device tree. It matched `m1n1/boot.bin` on the mounted EFI partition named by this boot. A read-only check compared the SHA-256 of each available candidate with the recorded digest.

| EFI path | Bytes | SHA-256 | Matches |
|---|---:|---|---|
| `m1n1/boot.bin` | 14,684,185 | `e81d661e20bb8dc2cd7fdd5a47d75f9b70e046773244c7f1f0193afc9d0036e5` | yes |

This is a local consistency check. Linux cannot authenticate the reporting loader from these bytes. Secure Boot was off, Setup Mode was on and the TPM guest property, TPM device and firmware event log were absent. There was no remote verdict.

The channel file at `/etc/aurora/channel` and all four Stage 1 metadata public key files under `/usr/share/aurora-stub/keys/stage1-metadata` were absent. None of `aurora-stub`, `upgrade-aura` or `upgrade-stub` was on the checked system PATH. No channel was selected.

The saved kernel matched the running kernel before and after the check. The next entry was empty, SELinux was Enforcing and zero units failed. No reboot, package installation, firmware or boot-file change occurred.

## Saved placement on 15 December

At 04:27:15 AEDT a read-only check of the Aura logs on Linux found Stage 1 b8c198bd. Stage 1 ran the saved image at its staging address. The aligned image occupied 14,696,448 bytes from the staging address to the reported firmware block. Stage 2 reported a 4 MiB runtime range beginning at the selected address.

The running kernel matched the saved default before and after the check, with no pending boot entry, SELinux Enforcing and zero failed units. Linux exposed neither /dev/tpm0 nor the binary firmware event log under securityfs. No TPM quote or verifier decision was obtained. This was a read of the existing boot. No candidate was installed or booted.

## Repeat on 15 December at 06:48:10 AEDT

Compared with the 04:27 read, the selected staging address moved up by 0x550000 bytes. The heap, payload end, firmware base and high-water mark moved by the same amount. The aligned image still occupied 14,696,448 bytes. Stage 2 again reported a 4 MiB runtime range at the staging address. The reported heap was 0x750000 bytes above the relay origin. These observations concern the saved boot. The printed heap does not establish the lower limit of retained display allocations.

SecureBoot was 0, SetupMode was 1, lockdown was none, module signature enforcement was N and kexec_load_disabled was 0. Linux reported 24 IOMMU groups. The group count alone cannot establish isolation. No TPM device at /dev/tpm0 or binary event log was present. No quote or remote decision was possible.

The running kernel matched the saved default on both reads, next_entry was empty, SELinux was Enforcing and zero units failed. This read-only check made no changes and did not reboot the Mac.

## UKI verification on 15 December 2026

At 10:42:33 AEDT the saved Linux boot ran `7.3.0-735485e60c8c-49092825627.1-aurora-edge` with Aura `dev-048369eb64c8`. Both `/dev/tpm0` and the binary firmware event log were absent. No quote or remote verdict was available.

An isolated Linux test used the installed kernel, initramfs and ARM64 EFI stub with a synthetic command line. The test built an unsigned UKI in memory and signed separate copies with two disposable keys. The publisher copy was 124,033,008 bytes. All nine checks with `aurora-secboot` (SHA-256 `c99aa7e064fc8786e94536dd4eae31ff2f4ddb11b77d14dd6e19c3f34f10cad2`) and native `sbverify` matched policy.

| KEY_OWNER | Owner signature | Publisher signature | Unsigned |
|---|---|---|---|
| owner | verified | refused | refused |
| both | verified | verified | refused |
| aurora | refused | verified | refused |

Publisher mode refused verification after removal of the test publisher certificate. Activation was refused and the temporary loader stayed unchanged. The temporary root was removed. These checks cover file verification only.

Before and after the check the running kernel matched the saved selection, next_entry was empty, SELinux was Enforcing and zero units failed. No reboot, installation, boot-file change or policy change occurred.

## Installed module signatures on 15 December 2026

At 13:11:12 AEDT the saved boot ran `7.3.0-735485e60c8c-49092825627.1-aurora-edge` with Aura `dev-048369eb64c8`. All 5,943 module files matched the EDGE archive by relative path and SHA-256, including the appended signatures. No missing, extra or changed module files were observed. The build host verified each detached CMS signature using only the corresponding build certificate. That certificate comes from the same build. Its publisher still needs independent authentication.

| SHA-256 input | Digest |
|---|---|
| Compressed modules archive | `4225a81383230064847eecc5f95f4afc75fb91fc0ba79947f1db62a6b0e02895` |
| Build certificate in DER | `ad5dc077d8ba4dec1e580e21b40ad4a4d458303ea4abcf076237aadcebf361e5` |
| Installed inventory | `c45f1c4ad5c1e96efc4488284a18a6d0bb0d13345de6f9d208d482a04af24a45` |

To reproduce the inventory, hash each path relative to the running kernel's module directory and each complete file with SHA-256. Sort by path digest, concatenate each binary path digest followed by its binary file digest, then hash the result with SHA-256.

UEFI Secure Boot and forced module signatures were off, lockdown was none and `kexec_load_disabled` was 0. IOMMU group counts were 11 DMA, 12 DMA-FQ and 1 identity. These counts cannot establish monitor isolation. No TPM device or firmware event log was available for a quote.

The inventory was read-only. The running kernel matched the saved selection before and after, the next entry was empty, SELinux was Enforcing and no units failed. No module was loaded for this check. No boot, signing policy or remote verdict changed.

## Combined UKI staging and rollback on 15 December 2026

At 17:27–17:28 AEDT the J413 ran the saved Fedora installation on firmware 27.2, kernel `7.3.0-735485e60c8c-49092825627.1-aurora-edge` and Aura `dev-048369eb64c8`. The boot had no trial marker, TPM device or binary firmware event log. Lockdown was none, module signature enforcement was off and `kexec_load_disabled` was 0. No quote could be obtained.

For the signing test, integrate [the verifier](https://github.com/aurora-silicon/aurora-platform/pull/72) at cc8ca0a89411, [UKI staging](https://github.com/aurora-silicon/aurora-platform/pull/73) at 4d7812a5e2f9 and [root storage](https://github.com/aurora-silicon/aurora-platform/pull/74) at 1f8deff999cb with platform main a2b5ff5339a3. Both integration orders produced the same tool. SHA-256 of the tested `aurora-secboot` was `d55cfffafc871a44cee8537f0fcae06dd0fa2cd99a77408cf56d2c5a61a5ee7c`.

Using a private tmpfs root, a placeholder loader, a test command line and a disposable certificate, build and verify a UKI from the installed kernel and initramfs with `UKI_STORE=root`. The 124,033,032-byte signed image contained byte-identical kernel and initramfs sections and the four requested command-line settings for module enforcement, kexec disablement, lockdown and translated DMA. Enabling in the temporary root selected the signed loader. Adding a second test version of the same inputs replaced it. Removing that version restored the verified fallback. Removing the last verified version was refused. Disabling restored the placeholder.

The boot ID and SHA-256 of the installed kernel, initramfs, saved Stage 2 and EFI loader matched before and after. Temporary files were removed. The default still matched the running kernel, next_entry was empty, SELinux was Enforcing and no units failed. No real EFI files were written or reboot attempted. This proves native signing and isolated file handling only. Physical enforcement and remote verdicts remain untested for these inputs.

## Hosted module signatures on 15 December 2026

At 18:05:57 AEDT J413 ran `7.3.0+` from [07adaadd88ab](https://github.com/aurora-silicon/linux/commit/07adaadd88abfb8a267ce1dbe38487df10395319) with Aura `dev-8785b07e4bf4`. All 5,946 module files matched the [hosted build](https://github.com/aurora-silicon/cloud-build/actions/runs/49415514144) by relative path and complete file hash. The installed kernel matched the decompressed Image before and after the inventory. The release string alone cannot identify this build.

The hosted archive supplied the matching System.map and Image. Read the single DER certificate from the kernel's system_certificate_list using the declared size and verify every detached module signature with OpenSSL CMS using only this signer. The first module failed verification with the previous build certificate and with changed content. This checks consistency within the build. Independent publisher authentication is still required.

| SHA-256 input | Digest |
|---|---|
| Decompressed kernel | `8797f741980601da87e34906928d8f6816f9b9b08d17d0440057944b9ecdfd37` |
| Compressed modules archive | `14b0ae3c9bd009b0aa7c6a09a6a30f947d9e55932dadf8332155658effbbba92` |
| Embedded public certificate | `c2190a928fe7bf87ed1f6c0cb0bf7d158693a5c1b4b65cbe0a699212855572f3` |
| Installed inventory using the method above | `04b420eacb9798a7c2510e1a3a9862ad5bebb1f040bd74efae6028313ba3fd9c` |

UEFI Secure Boot and forced module signatures were off, lockdown was none and `kexec_load_disabled` was 0. IOMMU group counts were 11 DMA, 12 DMA-FQ and 1 identity. No TPM device or firmware event log was available for a quote.

The boot stayed unchanged with the default selected, next entry empty, no trial marker, SELinux Enforcing and zero failed units. The earlier UKI rollback test applies to the previous kernel. This read-only check did not install, load or boot anything. Physical remote verdicts remain unrun.

### Hybrid Stage 1 release metadata on 15 December

On saved EDGE `07adaadd88ab` with Aura `dev-8785b07e4bf4`, the unprivileged [release consumer](https://github.com/aurora-silicon/aurora-distributions/blob/780c5e57fc312652f8c02db78df2ebb05306be0f/scripts/stage1_hybrid.py) used [Platform](https://github.com/aurora-silicon/aurora-platform/blob/3d207ce2a614e3bddd08ccd951dfb8851d78f0b9/attestation/sep_stage1/manifest.py) with OpenSSL CLI 4.0.4. Only a public fixture and verification code ran on this Mac. The host generated disposable keys and a synthetic archive.

Stable, beta, nightly and edge each accepted the matching Mach-O digest and two valid signatures. Each refused a changed digest, a different channel, either missing signature and either invalid signature. Total 4 approvals and 24 refusals. Public fixture SHA-256 `03c674e28d2f0d073f52dc96bef233b551e46584600962cee4379d5b24b17d72`.

The kernel digest, boot ID and saved default were unchanged, with SELinux enforcing, no next entry and zero failed units. No reboot or enrollment. The saved boot exposed neither a TPM device nor a firmware log. This result covers userspace manifest verification only.

### Joint Stage 1 and quote appraisal on 15 December

The saved 07adaadd88ab boot ran [eight Platform service tests](https://github.com/aurora-silicon/aurora-platform/blob/f2b70dca80c0259a2209de639b25cd9ae6711a41/attestation/test_stage1_service.py) in memory at 21:21 AEDT. All eight passed in 3.490 seconds with no skips. OpenSSL 4.0.4 verified both Ed25519 and ML-DSA-87 on test metadata. Device responses, certificates and quotes were synthetic.

The loopback service checked both responses to a fresh challenge and compared the installation measurement with the first PCR event. It returned HTTP 400 REJECT even on matching components because control of the quote key by the authenticated boot remains unproven. Separate checks covered six measurement changes, device and issuer pins, expiry, stale responses and duplicate submissions.

The saved default matched the running kernel. Boot ID, kernel digest and Aura dev-8785b07e4bf4 were unchanged. The next entry was empty, SELinux enforcing and zero units failed. Neither the TPM device nor firmware log was present. No physical quote or admission decision was made. Local receipt SHA-256 was `8f7b107d138d21d7c850a0d76bcc954183b9f77c0b37cad611e1f08c8f5294ed`.

### Stage 1 service retest at 8775d0d6

At 21:28 AEDT, [Platform 8775d0d6](https://github.com/aurora-silicon/aurora-platform/commit/8775d0d6b42ff27bfba0e133916d7bcf6b1e8331) with the updated Stage 1 verifier at 3d2887c9 passed the same eight loopback integration tests on the saved Linux boot in 3.593 seconds. No skips. The unprivileged test used freshly generated synthetic inputs. Both components verified on the control and hardware admission remained closed. Boot ID, kernel digest, empty next entry, enforcing status and zero failed units were unchanged. The Mac supplied no physical quote. Local receipt SHA-256 was `f7f14541c3446948b2f254a0b81734423b1927facaf0892cd2de1aa929e049ef`.

### Distribution manifest retest on 15 December

[Distributions 780c5e57](https://github.com/aurora-silicon/aurora-distributions/commit/780c5e57fc312652f8c02db78df2ebb05306be0f) with [Platform 3d2887c9](https://github.com/aurora-silicon/aurora-platform/commit/3d2887c9de28bcc14d23971a70c7aac818b4e0fb) and OpenSSL CLI 4.0.4 accepted all four signed channel fixtures and refused all 24 mismatches. Fixture SHA-256 `b09f06303de48a160f1d79aa5ac777ac23e9ea9bb3756bd63d0a2306dc1e1cff`. Saved EDGE `07adaadd88ab`, Aura `dev-8785b07e4bf4`, boot ID and default remained unchanged. Unprivileged userspace only. No TPM or firmware event log on this boot.

### Offline release checks at fc901543

15 December at 21:52 AEDT. [Platform fc901543](https://github.com/aurora-silicon/aurora-platform/commit/fc9015434500ad798685bc2754fafe5326b38641) passed 11 of 11 synthetic tests in 4.723 seconds using system OpenSSL 4.0.4. The tests exercised the two offline release checks without a device identity, the signed lab reference and the loopback service. The service refused hardware admission even when both components verified. All tests ran unprivileged in RAM.

Saved 07adaadd88ab and dev-8785b07e4bf4 were unchanged. Readback matched on both sides for boot ID, kernel SHA-256, empty next entry, successful boot, SELinux enforcing and zero failed units. Neither the TPM device nor the firmware event log was present. No hardware quote or boot trial. Private test receipt SHA-256 `6a1479fe0116b3c9adc8e5fd0e18693da996c7f871b6f328c4bf8e82d210c1e6`.

### ASIG record lengths on 15 December

[Distributions 1a9c590e](https://github.com/aurora-silicon/aurora-distributions/commit/1a9c590e22f3a21c178437f194739b35d3efc6cb) with [Platform 9faec07b](https://github.com/aurora-silicon/aurora-platform/commit/9faec07b39d89a5cd5dd53a83ac9377a628f5012) and OpenSSL CLI 4.0.4 accepted all four signed channel fixtures. Both signatures per channel round-tripped through the ASIG codec with 128 and 7,261 bytes used in separate 8,192-byte frames. All 48 mismatches were refused, including old, missing and padded lengths. Fixture SHA-256 `02908feb56ae503c6b74691e093ec4f5961cd94434407f8ea21a51b817670098`. Saved EDGE `07adaadd88ab`, Aura `dev-8785b07e4bf4`, boot ID and default remained unchanged. Unprivileged userspace only. No TPM or firmware event log on this boot.

### ASIG release checks at 39b94e43

15 December at 22:25 AEDT. [Platform 39b94e43](https://github.com/aurora-silicon/aurora-platform/commit/39b94e43bd2083997e6a5a86b30adc40f6195bf2) passed 11 of 11 synthetic tests in 4.813 seconds using system OpenSSL 4.0.4. The verifier reconstructed two 8192-byte ASIG frames, checked 128 and 7261 used bytes and reported both frame hashes. The tests also covered signed device restrictions, the signed lab reference and the loopback service. The service refused hardware admission even when both components verified. All tests ran unprivileged in RAM.

Saved 07adaadd88ab and dev-8785b07e4bf4 were unchanged. Readback matched on both sides for boot ID, kernel SHA-256, empty next entry, successful boot, SELinux enforcing and zero failed units. Neither the TPM device nor the firmware event log was present. No hardware quote or boot trial. Private test receipt SHA-256 `02acb2eab51d738c66cfa77da906d52b64f5e353bebdb39d5a683c14508d0498`.

### Device challenge checks at 3c893d3d

15 December at 23:14 AEDT. [Platform 3c893d3d](https://github.com/aurora-silicon/aurora-platform/commit/3c893d3dced57f4141fed8b99a1ad25190474a16) passed 14 of 14 synthetic tests in 5.792 seconds using system OpenSSL 4.0.4. The loopback verifier matched the proposed v1 challenge vector. It refused signed responses using a plain nonce, an unrelated quote key or a twice-hashed PCR composite. A malformed submission spent its challenge. These are synthetic evidence checks using the Stage 1 verifier at 550c58c1. The service refused hardware admission even when both components verified. All tests ran unprivileged in RAM.

Saved 07adaadd88ab and dev-8785b07e4bf4 were unchanged. Readback matched on both sides for boot ID, kernel SHA-256, empty next entry, successful boot, SELinux enforcing and zero failed units. Neither the TPM device nor the firmware event log was present. No hardware quote or boot trial. Private test receipt SHA-256 `0a2f0a60b107d8ffe264ee700fd70525aea2ef3e1987a69006dd101e5d1029b1`.

### Release manifest retest with Platform 550c58c1 on 15 December

[Distributions 1a9c590e](https://github.com/aurora-silicon/aurora-distributions/commit/1a9c590e22f3a21c178437f194739b35d3efc6cb) with [Platform 550c58c1](https://github.com/aurora-silicon/aurora-platform/commit/550c58c17a69e5354649b75b9dfed40a98e4f543) and OpenSSL CLI 4.0.4 accepted all four signed channel fixtures. Both signatures per channel round-tripped through the ASIG codec with 128 and 7,261 bytes used in separate 8,192-byte frames. All 48 mismatches were refused, including old, missing and padded lengths. Fixture SHA-256 `af09c03b23391edef4367000c595f7b7ae0c25fc94543904a3fac2516e06d897`. Saved EDGE `07adaadd88ab`, Aura `dev-8785b07e4bf4`, boot ID and default remained unchanged. Unprivileged userspace only. No TPM or firmware event log on this boot.

### Release manifest retest with Platform 37e0b92b on 15 December

[Distributions 1a9c590e](https://github.com/aurora-silicon/aurora-distributions/commit/1a9c590e22f3a21c178437f194739b35d3efc6cb) with [Platform 37e0b92b](https://github.com/aurora-silicon/aurora-platform/commit/37e0b92b7b7bcefb9dbe71dfe53d1673b090f99a) and OpenSSL CLI 4.0.4 accepted all four signed channel fixtures. Both signatures per channel round-tripped through the ASIG codec with 128 and 7,261 bytes used in separate 8,192-byte frames. All 48 mismatches were refused, including old, missing and padded lengths. Fixture SHA-256 `ffe7e0bc87967e1699d029351e13cd2f32609a48f0d86008a8a316ed840bad69`. Saved EDGE `07adaadd88ab`, Aura `dev-8785b07e4bf4`, boot ID and default remained unchanged. Unprivileged userspace only. No TPM or firmware event log on this boot.

### DMA audit on 15 December

Saved 07adaadd88ab and Aura dev-8785b07e4bf4 reported 11 DMA, 12 DMA-FQ and 1 identity groups. At c4a1f8b4 the default policy returned FAIL (13) and the stricter policy returned FAIL (16). [Fleet observations and limits](../fleet/20261215-boot-attestation-dma.md). P3 remains unverified.

### Device challenge checks at 1e0fa35e

15 December at 23:53 AEDT. [Platform 1e0fa35e](https://github.com/aurora-silicon/aurora-platform/commit/1e0fa35e36477138e6c1ce22864459d09ff573ae) passed 14 of 14 synthetic tests in 5.972 seconds using system OpenSSL 4.0.4. The loopback verifier matched the proposed v1 challenge vector. It refused signed responses using a plain nonce, an unrelated quote key or a twice-hashed PCR composite. A malformed submission spent its challenge. These are synthetic evidence checks using the Stage 1 verifier at 37e0b92b. The service refused hardware admission even when both components verified. All tests ran unprivileged in RAM.

Saved 07adaadd88ab and dev-8785b07e4bf4 were unchanged. Readback matched on both sides for boot ID, kernel SHA-256, empty next entry, successful boot, SELinux enforcing and zero failed units. Neither the TPM device nor the firmware event log was present. No hardware quote or boot trial. Private test receipt SHA-256 `c8974f87cc5942bc245609144b5e8ff61f105344992d686d52fba9c4d2bd9a4d`.

### Device challenge checks at 231d2c88

16 December at 00:13 AEDT. [Platform 231d2c88](https://github.com/aurora-silicon/aurora-platform/commit/231d2c88774e3778f937e50dbcf8a0d85508bad1) passed 14 of 14 synthetic tests in 5.853 seconds using system OpenSSL 4.0.4. The loopback verifier matched the proposed v1 challenge vector. It refused signed responses using a plain nonce, an unrelated quote key or a twice-hashed PCR composite. A malformed submission spent its challenge. These are synthetic evidence checks using the Stage 1 verifier in main at 214d554a. The service refused hardware admission even when both components verified. All tests ran unprivileged in RAM.

Saved 07adaadd88ab and dev-8785b07e4bf4 were unchanged. Readback matched on both sides for boot ID, kernel SHA-256, empty next entry, successful boot, SELinux enforcing and zero failed units. Neither the TPM device nor the firmware event log was present. No hardware quote or boot trial. Private test receipt SHA-256 `910394f3471b5d9ec0e1df5731424202ad79a81d18e5966bbbc869f8a8a3061c`.

[DMA checks on the saved fleet](../fleet/20261216-boot-attestation-dma.md). This Mac failed both policies.
