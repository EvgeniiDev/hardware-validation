# J616s boot attestation on 17 December 2026

**Partial.** On the 16-inch M4 Pro MacBook Pro, Stage 2 attached to the running secure processor, served the OS identity this Mac pins, sealed a measured boot log and kept the existing Touch ID enrolment. The quote passed the strict offline check.

## What changed

This Mac pins its secure-processor OS identity through a modprobe option. Before [Aura #906](https://github.com/aurora-silicon/aura/pull/906) and [fedora-aurora #882](https://github.com/aurora-silicon/fedora-aurora/pull/882), Stage 2 offered a different identity and Touch ID lost its enrolment for that boot, as on the Neo. With the fix, aurora-sep writes the pinned identity to the EFI partition and Stage 2 reads it.

## Tested builds and results

The 14:13–14:19 AEDT trial used the same lab Aura build as the J316s row on the same day (SHA-256 `f8e43c0bfeb9385ef8956038f33275a99609e372c515f7012fc06e56509a5cc0`, #905 merged with the #906 code). Linux was [#6536](https://github.com/aurora-silicon/linux/pull/6536) at `fbdfe8e19eb1` with diagnostic logging (`7.3.0-aurora-6536dbg`), with the [#6653](https://github.com/aurora-silicon/linux/pull/6653) handoff property added to both J616s device trees.

- Stage 2 read the OS identity from the EFI partition and locked the measured boot slot. The secure processor was already running, so the M1 start path did not run.
- Stage 2 handled all eleven xART requests without a refusal. Linux attached with the key store open. The master, owner and user enrolment loads each returned zero, the existing enrolment was restored and the unlock preflight passed. No fresh fingerprint match was attempted.
- Offline with the [proposed verifier](https://github.com/aurora-silicon/aurora-platform/pull/105), in strict mode, both 16-byte and 32-byte challenges passed. The nonce matched, four of four signatures verified and the LocalPolicy hash matched. The five log components matched the sealed hashes (slot locked). The device tree and U-Boot SHA-384 values matched the files that booted, the CoRIM round trip passed and the 1-bit tamper was rejected. The Apple certificate chain was not checked.

## Saved return

The Mac returned to its saved boot. The trial files and the identity file were gone, the EFI partition's `aurora` directory matched its state before the row, boot success was set and the next entry was empty. SELinux was enforcing, zero units failed and Touch ID enrolment loaded again.

## Not covered

The default installation has not been tested yet.
