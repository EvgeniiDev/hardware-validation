# J316s boot attestation on 17 December 2026

**Partial.** On the 16-inch M1 Pro MacBook Pro, Stage 2 now starts the stopped secure processor itself, seals a measured boot log and hands the processor to Linux with the existing Touch ID enrolment intact. The measured-boot part of the quote verifies offline. The strict quote check still rejects M1 quotes, because they carry no `aaBlob` and report a different security-state value. That needs a verifier policy decision.

## What changed

On M1-family Macs the boot loader leaves the secure processor's firmware loaded but not started, so Stage 2 had nothing to attach to and these Macs had no Stage 2 log. [Aura #909](https://github.com/aurora-silicon/aura/pull/909) (replacing #905) starts it with the same handshake Linux uses. Three diagnostic boots shaped the fix:

- The first stopped safely after the start message: the secure processor refused the firmware address. M1 secure processors take 32-bit DMA addresses, and Stage 2 had used its 40-bit default. The fix gives first-generation SEP DARTs a 32-bit window.
- The second started the processor and handed it over, but Touch ID lost its enrolment for that boot. This Mac pins its OS identity with a kernel option, while Stage 2 offered a different one. [Aura #906](https://github.com/aurora-silicon/aura/pull/906) and [fedora-aurora #882](https://github.com/aurora-silicon/fedora-aurora/pull/882) fix this: aurora-sep writes the pinned identity to the EFI partition and Stage 2 reads it.
- The third (the passing run below) also needed the identity read to happen while the disk is powered. That change is part of #906.

Each failed boot returned to the saved boot by itself, with Touch ID intact.

## Tested builds and results

The 13:53–14:00 AEDT trial used a lab build of Aura (#905 at `c0a563ff` merged with the #906 code). Its SEP sources are byte-identical to #909. The Aura binary SHA-256 was `f8e43c0bfeb9385ef8956038f33275a99609e372c515f7012fc06e56509a5cc0`. Linux was [#6536](https://github.com/aurora-silicon/linux/pull/6536) at `fbdfe8e19eb1` with diagnostic logging (`7.3.0-aurora-6536dbg`, image SHA-256 `8b771bfb6158342143cea9de9097a009215e80e422ff01a1a0bc09da11482518`), with the [#6653](https://github.com/aurora-silicon/linux/pull/6653) handoff property added to the device tree.

- Stage 2 read the OS identity from the EFI partition, started the secure processor and locked the measured boot slot. It took about 3 s.
- Stage 2 handled all eleven xART requests without a refusal. Linux attached with the key store open. The master, owner and user enrolment loads each returned zero, the existing enrolment was restored and the unlock preflight passed. No fresh fingerprint match was attempted.
- 16-byte and 32-byte challenges: the nonce matched, the LocalPolicy hash matched and the 1-bit tamper was rejected. The three signatures present verified.
- Offline with the [proposed verifier](https://github.com/aurora-silicon/aurora-platform/pull/105): the measured boot log's five components matched the sealed hashes in the quote (slot locked), the device tree and U-Boot SHA-384 values matched the files that booted, and the signed CoRIM reference round trip passed. This used an explicit option for the missing `aaBlob`; without it the verifier rejects the quote. The Apple certificate chain was not checked.

## Saved return

The Mac returned to the saved kernel and Aura `dev-8785b07e4bf4`. The boot snapshot matched preflight, the trial files and the identity file were gone, the EFI partition listing matched its state before the row, boot success was set and the next entry was empty. SELinux was enforcing, zero units failed and Touch ID enrolment loaded again.

## Not covered

Hibernation is turned off by the kernel on this platform, so resume after hibernation was not tested. The default installation has not been tested yet.
