# J413 (M2 Air, T8112): RTB-2 paired Stage 2 + kernel diagnostic row, 2026-12-17

Diagnostic repro of the J713 finding (evidence/j713/20261216-rtb2-paired-b22-6536.md). No release credit.

- Stage 2: Aura v1.0.0b22 (SEP CSR measured boot on by default; Stage 2 SEP attach + handoff to Linux)
- Kernel: linux#6536 `fbdfe8e19eb1` (`7.3.0-aurora-6536v5`)
- Method: one-shot `aura-try` trial of the candidate Stage 2 plus a non-default kernel entry; saved default (Stage 2 `dev-8785b07e4bf4`, kernel `7.3.0+`) untouched; existing fleet dead-man timer only (no added boot units); exact pre-reboot readback; witnessed per phase.

| Boot | Stage 2 | Kernel | SEP handoff | Touch ID restore |
|---|---|---|---|---|
| saved, before | dev-8785b07e4bf4 | 7.3.0+ | no | master/owner/user Catacomb loaded (status 0), 1 identity |
| trial | 1.0.0b22 | 7.3.0-aurora-6536v5 | yes (`handoff_active=1`) | master `LOAD_CATACOMB` refused, status 0x6; enrolment refused |
| saved, after | dev-8785b07e4bf4 | 7.3.0+ | no | master/owner/user Catacomb loaded (status 0), 1 identity |

- Same signature as J713 (M4): the failure follows the Stage 2 SEP attach + Linux handoff, on two SoC families.
- Trial: SELinux Enforcing, `boot_success=1`; `aurora-sep-ready.service` failed. No SEP host state file was written on the trial boot.
- Return: restore reboot to the saved default; trial kernel, entry and one-shot files removed; saved state identical to before.
- Attestation probe not run (restore-only diagnostic).
