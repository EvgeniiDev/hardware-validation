# K114s boot attestation on 17 December 2026

**Partial.** One diagnostic boot on the 14-inch M5 Pro MacBook Pro (T6050) attached Stage 2 to the Secure Enclave, kept the existing Touch ID enrolment and passed both quote checks. The default installation still has no attestation run, so the verdict moves from broken to partial and no further.

## Tested builds and results

The 11:18-11:28 AEDT trial was a one-shot boot under the ORCH5 07:34 slot, with HANDSON witnessing every phase.

| Input | Build | SHA-256 / id |
| --- | --- | --- |
| Stage 2 | [Aura #904](https://github.com/aurora-silicon/aura/pull/904) at `3924ed24`, `aura.bin` | `e2809440b7f6027d...` (prefix) |
| Linux | [#6536](https://github.com/aurora-silicon/linux/pull/6536) `fbdfe8e19eb1` with logging, `7.3.0-aurora-6536dbg` | `8b771bfb6158342143cea9de9097a009215e80e422ff01a1a0bc09da11482518` |
| Device tree | `t6050-k114s.dtb` carrying the [#6653](https://github.com/aurora-silicon/linux/pull/6653) `aurora,sep-handoff-version = <1>` property | `90bf9aa9...` (prefix) |

On the trial boot `/chosen` had the SEP handoff and `sep-csr-xarm`, `/dev/sep-attest` was present, and the SEP attach advertised 13 endpoints in one message. The key store opened in 827 ms, all three enrolment loads returned zero, Touch ID was restored and no unit failed.

The verifier accepted both the 16-byte and the 32-byte challenge. Each verified four of four ECDSA signatures, matched the measured boot log and rejected the tampered input. The Apple certificate chain was not checked.

## Saved return

The machine returned to the saved kernel and Aura (boot `4e478c62`, 7.3.0+). The final boot snapshot matched preflight, Touch ID loaded again and no attestation test ran on the saved kernel.

## Still open

- Default installation attestation (needs the Stage 2 and kernel in the saved boot, not a one-shot).
- Apple certificate chain.
- `secure-boot` stays broken: default boot has UEFI Secure Boot off and no enforcing Stage 1 enrolment ([#57](https://github.com/aurora-silicon/aurora-platform/issues/57)).

Raw trial logs: `traces/boot/20261217-secboot-aura904-k114s-r11b/` on the swarm store (not tainted).
