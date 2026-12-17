# J700 boot attestation on 17 December 2026

**Partial.** On the J700, Stage 2 attached to the running secure processor, served the OS identity this Mac pins, sealed a measured boot log and kept the existing Touch ID enrolment. The quote passed the strict offline check.

## Tested builds and results

The 12:38–12:41 AEDT one-shot trial (SECBOOT-SHIP R15b, HANDSON witnessed) used Aura #904 with the EFI-partition OS identity commits (`aura.bin` SHA-256 `0b515fe4c9a09ceb13679b7cb6321f266a5cbea98c2a85e79ef581de684daecd`). Linux was [#6536](https://github.com/aurora-silicon/linux/pull/6536) at `fbdfe8e19eb1` with diagnostic logging (`7.3.0-aurora-6536dbg`), with the [#6653](https://github.com/aurora-silicon/linux/pull/6653) handoff property in `t8140-j700.dtb`.

- Stage 2 read the OS identity from the EFI partition (`os-identity-source = esp`). Without that file it served a different identity and Touch ID lost its enrolment for the boot (the R10a and R15 controls).
- Linux attached with the key store open. The master, owner and user enrolment loads each returned zero, three identities were restored and `aurora-sep-ready` was active, with zero failed units.
- The runner's probe accepted both the 16-byte and 32-byte challenges (four of four signatures, tamper rejected).
- Offline with the [reference verifier](https://github.com/aurora-silicon/aurora-platform/pull/105), in strict mode, both challenge sizes passed again. The nonce matched, four of four signatures verified and the LocalPolicy hash matched. The five log components (device tree, U-Boot, previous stage, Stage 1 info, secure-boot policy) matched the sealed hashes and the slot was locked. The device tree and U-Boot SHA-384 values matched the files that booted (`c8c02bf803fcba8e…`, `8be858cdc3912044…`). Pinning the J473 device tree instead was rejected. The Apple certificate chain was not checked.

## Saved return

The Mac returned to its saved boot (7.3.0+). The trial files and the identity file were gone, boot success was set and the next entry was empty. SELinux was enforcing, zero units failed and the three enrolment loads returned zero again.

## Not covered

The default installation has not been tested yet. That needs the paired Stage 2 and kernel in a release, and the packaged identity step. U-Boot here is the audit build (`8be858cd…`), so a release reference that requires the enforce build would reject this quote, as it should.
