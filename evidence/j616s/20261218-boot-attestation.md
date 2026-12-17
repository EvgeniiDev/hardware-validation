# J616s boot attestation on 18 December 2026

**Partial.** The kernel-only trial confirmed that valid signatures alone cannot satisfy the measured boot verifier. The [previous paired diagnostic trial](20261217-boot-attestation.md) used a different Stage 2 and kernel.

The one-time boot used [Linux #6705](https://github.com/aurora-silicon/linux/pull/6705) at `c8ac7b988c5a487da6bf1caf6f09560b988ffa2d` and Aura `1.0.0b21-ga50b4a4c`. The SHA-256 of the kernel was `8ac8a5cab9acd21c1abeddbc6c6fa8da9a2d66b80ab925c69622b7b60d753bba`. The trial booted `7.3.0-aurora-6705` with SELinux enforcing and zero failed units.

The probe matched the trial boot ID. Linux attached to the SEP without a Stage 2 handoff. The device was root-only and denied access to an unprivileged caller. The measured boot log read returned ENODATA. The lab key matched the previous J616s capture.

| Trial nonce | Signature checks | Strict check without log | Earlier J616s log substituted offline |
|---|---|---|---|
| 16 bytes | 4/4 passed | Rejected | Rejected, slot absent |
| 32 bytes | 4/4 passed | Rejected | Rejected, slot absent |

Both substitutions used the genuine log from a previous boot of this Mac. The current signed data lacked its slot. The paired classifier therefore failed as expected on this control. The saved kernel returned on a distinct boot with boot success set. After cleanup the saved snapshot and guard state matched preflight, the trial paths were absent and the next entry was empty.

This trial establishes no default boot acceptance, remote freshness or Apple-backed proof of key origin. See [tracking issue #57](https://github.com/aurora-silicon/aurora-platform/issues/57).
