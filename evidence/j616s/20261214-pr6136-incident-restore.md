# J616s guarded trial incident & verified restoration (`2026-12-14`, `MAC-J413`)

## Summary

- **Machine**: `J616s` (`MacBook Pro 16" M4 Pro`, `apple,t6040`, `G16S B1`, firmware `27.2`)
- **Context**: Cross-family regression attempt for `aurora-silicon/linux#6136` (`0d1de2dd19b5`, `cloud-build` run `49198400677`, `7.3.0+`; PR `#6136` hardware evidence was separately satisfied by `J413` + `J316s` and did **not** claim `J616s`).
- **Outcome**: Proxy hang during trial boot due to staging atop inactive `/boot/efi/m1n1/boot.bin` (`3fe02289`) instead of active `/boot/efi/m1n1/boot-ctxr.bin` (`6549c122`); operator power-cycled `J616s` at the proxy (`~16:15:59 AEDT`); saved system restored and independently verified byte-identical to baseline (`boot_id=15fc0c68`, `Enforcing`, `failed=0`, zero trial remnants).

## Incident Timeline (`AEDT`)

1. **16:01–16:02**: `run-2nd-6079.sh` read `/boot/efi/m1n1/boot.bin` (`3fe02289`, inactive older U-Boot image) instead of `J616s`'s active `/boot/efi/m1n1/boot-ctxr.bin` (`6549c122`, `dev-048369eb64c8` + `2026.07-g5c0d5fe1a222`), swapped in `t6040-j616s.dtb` + `t6040-j616s-tether.dtb`, armed one-shot `aura-try` + `grub2-reboot` for `7.3.0+`, and rebooted `J616s` (`boot_id=8539ae4f`).
2. **16:02–16:15**: `J616s` stalled at the proxy on the trial image built from inactive `boot.bin`; SSH stayed unreachable. `MAC-J413` held `j616s` + `j616s-linux` locks throughout and logged the incident in `MAC-J616S.md`.
3. **~16:15:59**: Operator manually power-cycled `J616s` at the proxy. With `aura-try` already consumed, Stage 1 booted saved `boot-ctxr.bin` (`dev-048369eb64c8` + `2026.07-g5c0d5fe1a222`), which booted GRUB's one-shot `7.3.0+` entry (`boot_id=bc530214`, `Enforcing`, `failed=0`, `aurora,trial` absent, `j616s-verify-boot.log` empty — saved-DT kernel smoke only, no candidate-DT or unattended-boot credit).
4. **16:17–16:18**: `J616s` rebooted cleanly back onto saved `7.3.0-735485e60c8c-49092825627.1-aurora-edge` (`boot_id=15fc0c68`), `stage-and-test.sh restore` removed all trial files, and locks were released.

## Verified Restoration State (`16:18–16:19 AEDT`, independent check + restore log)

- **Boot ID**: `15fc0c68-8598-4fb1-864a-b5ac7044a5e5`
- **Kernel**: `7.3.0-735485e60c8c-49092825627.1-aurora-edge` (`saved_entry` unchanged, `next_entry` empty, `boot_success=1`)
- **Stage 2 / U-Boot**: `dev-048369eb64c8` / `2026.07-g5c0d5fe1a222`
- **Production ESP checksums**:
  - `/boot/efi/m1n1/boot.bin`: `3fe02289...` (exact baseline match)
  - `/boot/efi/m1n1/boot-ctxr.bin`: `6549c122...` (exact baseline match)
- **Cleanup**: No trial BLS entry, no trial `.bin`, no `7.3.0+` kernel/initramfs/modules, no `/boot/efi/aura-try`, no pending dead-man; SELinux `Enforcing`, `0` failed systemd units.

## Remediation Applied (`16:31 AEDT`)

- Applied `UBOOT-KBD-M5`'s `peer-harness.patch` cleanly to `work/swarm/MAC-J413/verify-5537/run-2nd-6079.sh` and `verify-6047/stage-and-test.sh` (`bash -n` PASS):
  - Targets `/boot/efi/m1n1/boot-ctxr.bin` on `J616s`.
  - Verifies DTB `compatible` via `fdtget`, live `/sys/class/dmi/id/board_name`, live `/proc/device-tree/compatible`, and confirms the selected saved Stage 2 image contains both the running `aurora,aura-stage2-version` and `u-boot,version` before any stage/arm write.
  - Uses target-tagged `<board>-gpu-trial.bin` filenames and GRUB entries instead of a hardcoded `j413-6047` tag.
