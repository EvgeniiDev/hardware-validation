# J713 boot attestation on 18 December 2026

**Partial.** On the same kernel, trial challenges passed only when Stage 2 supplied the measured boot log. Both trials used one-time boot entries. The [previous diagnostic trial](20261217-boot-attestation.md) used a different kernel.

## What stayed the same

Both trials used [Linux #6705](https://github.com/aurora-silicon/linux/pull/6705) at `c8ac7b988c5a487da6bf1caf6f09560b988ffa2d`, release `7.3.0-aurora-6705`. The boot entry, kernel, device tree and U-Boot hashes matched across trials. Both boots reported SELinux enforcing, zero failed units and boot success.

| Input | SHA-256 |
|---|---|
| Kernel | `8ac8a5cab9acd21c1abeddbc6c6fa8da9a2d66b80ab925c69622b7b60d753bba` |
| Device tree | `0d1cf3d0f5aa98647055432d3ce4fc01c2f2ebeff5f5ed6cec2a122c7e5a140b` |
| U-Boot | `34df061ce229c79a0b5b1ae48b5cb193881bc3a7f9d947952f0847e23799c89d` |

## Kernel-only control

An initial file transfer stopped before reboot because an unused benchmark was missing. The retry used the same staged entry with Aura `1.0.0b21-ga50b4a4c`. Linux attached to the SEP without a Stage 2 handoff. The root-only interface returned ENODATA for the log. Each 16-byte and 32-byte challenge passed four signature checks. Strict verification rejected both captures without a log. Substituting the previous J713 log also failed twice because the signed data lacked its slot. The saved boot and guards matched after cleanup.

## Paired trial

With Aura `dev-c0f172cdac44` (SHA-256 `2525a0b2dfd49fdd49f8e42d2a121cf54ab756e837d504e04cf9e062d5113e18`), the probe reported an active handoff, a locked slot and a 728-byte log. The lab key matched the prior capture. The verifier accepted both trial challenges, including four signature checks each, log binding, device tree and U-Boot comparisons and a test CoRIM round trip.

| Offline change | Result |
|---|---|
| Wrong nonce, each length | Both rejected at the nonce check |
| Earlier J713 log, each length | Both rejected at the sealed digest check |
| Wrong device tree witness | Rejected |
| One changed byte in the U-Boot witness | Rejected |

The witness changes were offline comparisons. The measured kernel field here covers U-Boot. These checks do not prove Linux image, command line or module enforcement. One fingerprint enrolment was visible. No fingerprint authentication was attempted.

## Suspend and resume

The same trial boot completed two deep suspend cycles of 17 seconds each. The success counter advanced from zero to two and the failure counter stayed at zero. The SEP handoff remained active and one fingerprint enrolment was visible before and after each cycle. The quote checks above ran before suspend.

After cleanup the saved boot snapshot and guard state matched preflight. Boot success was set, the next entry was empty, the trial files were absent and zero units failed.

The challenges came from the trial collector. A fresh remote challenge on the default install, Apple-backed proof of key origin and release-signed reference values remain outside this result. See [tracking issue #57](https://github.com/aurora-silicon/aurora-platform/issues/57).
