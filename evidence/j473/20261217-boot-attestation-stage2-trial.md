# J473 boot attestation on 17 December 2026

**Partial.** On the M2 Mac mini, Stage 2 attached to the running secure processor and sealed a measured boot log. The quote passed the strict offline check.

## Tested builds and results

The 12:53–13:04 AEDT one-shot trial (SECBOOT-SHIP R14b, HANDSON witnessed every phase) used Aura #904 at `3924ed24` (`aura.bin` SHA-256 `e2809440b7f6027d34550717d767caadfbb453ba4a120e20062be900bc10afff`). Linux was [#6536](https://github.com/aurora-silicon/linux/pull/6536) at `fbdfe8e19eb1` with diagnostic logging (`7.3.0-aurora-6536dbg`), with the [#6653](https://github.com/aurora-silicon/linux/pull/6653) handoff property in `t8112-j473.dtb`. This Mac pins no OS identity, so Stage 2 served the one from `/chosen`.

- Stage 2 advertised 12 endpoints in 2 messages and Linux opened the key store in 622 ms. `aurora-sep` was active with zero failed units. The mini has no Touch ID sensor, so `aurora-sep-ready` is skipped by design.
- The runner's verifier had no J473 entry and logged a parse error. The same verifier with the J413 entry (same chip, T8112) accepted both challenges (four of four signatures, tamper rejected). Its next version adds J473.
- Offline with the [reference verifier](https://github.com/aurora-silicon/aurora-platform/pull/105), in strict mode, both 16-byte and 32-byte challenges passed. The nonce matched, four of four signatures verified, the chip was 0x8112 and the LocalPolicy hash matched. The five log components matched the sealed hashes and the slot was locked. The device tree and U-Boot SHA-384 values matched the files that booted (`a44b195d813929cb…`, `8be858cdc3912044…`). Pinning the J700 device tree instead was rejected. The Apple certificate chain was not checked.

## Saved return

The Mac returned to its saved boot (7.3.0+) with boot success set. The kernel's own attach opened the key store and `aurora-sep` was active.

## Not covered

The default installation has not been tested yet. That needs the paired Stage 2 and kernel in a release. U-Boot here is the audit build, so a release reference that requires the enforce build would reject this quote, as it should.
