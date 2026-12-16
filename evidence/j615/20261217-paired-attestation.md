# J615 paired boot attestation trial, 17 December 2026

**Partial.** The verifier accepted the quote and measured boot log on a one-time diagnostic boot. The signed reference format still cannot describe this capture. The default installation remains unqualified for boot attestation.

## Tested pair

The 02:47–02:56 AEDT trial on the 15-inch M3 Air used firmware 27.2, Aura Stage 2 1.0.0b22 (`d0524bb20816`) and [Linux #6536](https://github.com/aurora-silicon/linux/pull/6536) at `fbdfe8e19eb1` (`7.3.0-aurora-6536v5`, release configuration). This extends the [kernel-only test with the saved Stage 2](20261216-pr6536-fbdfe8e1-sep-attest.md). The reader check passed with existing enrolments. No fresh finger match was attempted.

## Hardware observations

The team checked the two hardware captures with aurora-platform `0eaa393de088`. Both 16-byte and 32-byte challenges passed. All four ECDSA checks passed. Verification accepted the five-event log and rejected the modified log and each of the five modified components. The Apple certificate chain was not verified, so these results are advisory.

The Stage 2 log measures U-Boot and lacks a Linux command-line event. The current signed reference format requires that event. An earlier synthetic command-line result therefore does not count as hardware evidence. These measurements do not qualify the final Linux boot or change the secure boot verdict. Follow [aurora-platform #57](https://github.com/aurora-silicon/aurora-platform/issues/57).

## Saved return

The machine returned to the saved Fedora 45 boot with Linux `7.3.0+` (`07adaadd88ab`) and Aura `dev-8785b07e4bf4`. The saved kernel and Stage 2 checksums matched the preflight values. Boot success was set, the next entry was empty, SELinux was enforcing and zero units failed. The one-time files were gone.
