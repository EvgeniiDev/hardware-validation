# J713 boot attestation on 17 December 2026

**Partial.** A one-time diagnostic boot on the 13-inch M4 MacBook Air with the 27.2 stub preserved the existing Touch ID enrolment and passed both quote checks. The default installation still needs a successful attestation run.

## What changed

The [earlier paired trial](20261216-rtb2-paired-b22-6536.md) stopped when the secure processor refused the stored enrolment. With [Aura #897](https://github.com/aurora-silicon/aura/pull/897) at `b9966642eb63`, the failure reproduced. One of eleven requests failed because the OS UUID was unavailable. Adding reserved memory had moved the device tree's `/chosen` node.

The next trial looked up `/chosen` again after the tree changed. Stage 2 handled all eleven requests. The master, owner and user enrolment loads each returned zero. The reader preflight passed. No fresh fingerprint match was attempted.

## Tested builds and results

The 04:06–04:13 AEDT trial used the following diagnostic builds.

- Aura Stage 2 at `b9966642eb63` plus the local node lookup fix. The SHA-256 of the Aura binary was `c03427b0256274f9e058e545033bff96bc90505023919bd3177b2564b5ee633a`.
- [Linux #6536](https://github.com/aurora-silicon/linux/pull/6536) at `fbdfe8e19eb1` with extra diagnostic logging, release string `7.3.0-aurora-6536dbg`. The kernel image SHA-256 was `8b771bfb6158342143cea9de9097a009215e80e422ff01a1a0bc09da11482518`.

The verifier accepted both 16-byte and 32-byte challenges. For each challenge it verified four of four ECDSA signatures, matched the measured boot log and rejected the tampered input. The Apple certificate chain was not checked. The trial therefore provides limited evidence for [boot attestation](https://github.com/aurora-silicon/aurora-platform/issues/57). It does not qualify a production build or change the secure boot verdict.

## Saved return

The machine returned to the saved kernel `07adaadd88ab` and Aura `dev-8785b07e4bf4`. The saved boot snapshot matched preflight, the one-time files were gone, boot success was set and the next entry was empty. SELinux was enforcing, zero units failed and Touch ID enrolment loaded again.
