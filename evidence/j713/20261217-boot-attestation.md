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

## Confirmation with the merged Aura change

The [05:31–05:39 AEDT hardware run](https://github.com/aurora-silicon/aura/pull/897#issuecomment-7781683951) repeated the test on the 27.2 stub. Stage 2 came from [`3bf178fd3640`](https://github.com/aurora-silicon/aura/commit/3bf178fd3640070a1e5c88edd9159cea6a585c91) without local edits. Its source tree matches [the merge](https://github.com/aurora-silicon/aura/commit/f3bec73c7210829d47e0005139c31e9acfc9163f). The Aura binary SHA-256 was `8ec8e9ee8d43c969af4fa265450a07738b210fe1a0b11b925633f783997f46b4`. Linux was the same diagnostic image as in the earlier run.

Stage 2 handled all eleven xART requests. All three enrolment loads returned zero. The existing identity was available and the unlock preflight passed. Each of the 16-byte and 32-byte challenges passed four signature checks, matched the measured boot log and rejected tampering. An offline check with the [proposed verifier](https://github.com/aurora-silicon/aurora-platform/pull/105) matched the device tree and U-Boot hashes for both challenges. The Apple certificate chain remains unchecked.

The saved boot snapshot matched preflight again. The trial files were gone, boot success was set, the next entry was empty, SELinux was enforcing and zero units failed. Touch ID enrolment loaded again. The quote checks ran only on the diagnostic boot.
