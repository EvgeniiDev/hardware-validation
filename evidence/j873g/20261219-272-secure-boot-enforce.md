# J873g (Apple Mac mini (M6, 2026), T8152) — 27.2 Secure Boot Enforce Chain Verification

- **Date:** 2026-12-19 (CET)
- **Board:** `j873g` (Apple Mac mini (M6, 2026), T8152, OS fw `27.2`, system fw `27.2`)
- **Kernel:** `7.3.0-sep-dart+` (Aurora `main` + `aurora-silicon/linux#6911` `4fdf64f14feb`, built from Debian `linux-image-7.3.0-10-aurora 7.3.0-21` config with `CONFIG_MODULE_SIG_ALL=y`, `CONFIG_APPLE_AURORA_BOOT_SECURITY_LOCKDOWN=y`, `CONFIG_SECURITY_LOCKDOWN_LSM=y`, `CONFIG_KEXEC_FILE=y`, `# CONFIG_KEXEC is not set`, `CONFIG_STRICT_DEVMEM=y`)
- **Bootloader:** Stage 1 `1.0.0b23` (unchanged); production Stage 2 `1.0.0b21.3-ga50b4a4c` (`boot-ctxr.bin` `23c19b1081c3d171`, `uboot-aurora 2026.07.aurora15-2`); trial Stage 2 head built from Aura `1.0.0b23-4-g772fbfdd` (merged `aurora-silicon/aura#944`) with `ESP_STAGE2=1 CHAINLOADING=1 SECBOOT=enforce SECBOOT_FLAVOUR=secure` (`dd0433d08f046c0f`) composed onto the shipped T8152 `t8152-j873g.dtb` (with `aurora,sep-handoff-version = <1>`) and U-Boot seeded with disposable owner TEST PK/KEK/db keys via `aurora-secboot 0.1.13-12`.
- **Method:** Guarded `aura-try` one-shot trials (production Stage 1, LocalPolicy, and `boot-ctxr.bin` untouched). Each negative trial self-reverts to production Stage 2 when refused; `BOOTAA64.EFI` (saved GRUB `bc56214cb95b3615`) and `/boot/efi/aura-try` restored after every trial, and all disposable test keys, trial files, and the test kernel removed before the final plain reboot.

## Summary Matrix

| Trial | Image / UKI | Outcome | Boot time / `boot_id` | Key observations |
|---|---|---|---|---|
| `prod-control` | Stage 2 `aura#944` dev + GRUB | Baseline | `b75a3efd` | `SecureBoot=0`, `SetupMode=1`, `lockdown=[none]`, `apple_sep` bound (`handoff_active=1`, `csr_slot_flags=0x00000006`, `mbl=728 B`), `failed=0` |
| `e1-signed` | `j873g-sb-enforce.bin` (`16ac873d`) + `uki-signed.efi` (`33f79092`) + 3 cmdline addons | **PASS (ON TRIAL)** | `33.5 s` / `220ca59d` | `SecureBoot=1`, `SetupMode=0`, `lockdown=[integrity]`, `uefi_secure_boot=enforcing`, `lockdown=UEFI Secure Boot`, `aurora.vendorfw=sha256:cb5b3...` bound, `31/31` DMA IOMMU groups (`32` controllers, `findings: none`), signed addon applied (`measurement@5: verified`), unsigned & stranger addons excluded (`measurement@6..7: bad-signature`), **7/7 runtime refusals PASS**, signed `dummy.ko` control loads; `apple_sep` bound (`handoff_active=1`, `csr_slot_flags=0x00000006`, `mbl=728 B`, `/dev/sep-attest` present), `failed=0` |
| `e2-unsigned` | `j873g-sb-enforce.bin` + `uki-unsigned.efi` (`d7fa88da`) | **PASS (REFUSED)** | `56.5 s` / `f1d0d4ee` | Refused by enforcing U-Boot; self-fell-back to production Stage 2 (`trial=none`, `SecureBoot=0`) |
| `e3-stranger` | `j873g-sb-enforce.bin` + `uki-stranger.efi` (`4812981b`) | **PASS (REFUSED)** | `56.5 s` / `7f41d5f7` | Refused by enforcing U-Boot; self-fell-back to production Stage 2 (`trial=none`, `SecureBoot=0`) |
| `e4-tampered-uki` | `j873g-sb-enforce.bin` + `uki-tampered.efi` (`de033ac2`, `.cmdline` `lockdown=integrity` -> `lockdown=none`) | **PASS (REFUSED)** | `56.5 s` / `f9dd4b86` | Refused by enforcing U-Boot; self-fell-back to production Stage 2 (`trial=none`, `SecureBoot=0`) |
| `e5-tampered-stage2` | `j873g-sb-tamper.bin` (`c3119ea9`, 1-byte flip `"model"` -> `"Model"` in J873g DTB strings under payload sig, valid outer trailer) + `uki-signed.efi` | **PASS (REFUSED)** | `50.5 s` / `6f614828` | Refused by enforcing Stage 2 payload verification; self-fell-back to production Stage 2 (`trial=none`, `SecureBoot=0`) |
| `e5c-tamperctl` | `j873g-sb-tamperctl.bin` (`7fc63991`, same 1-byte DTB flip re-signed) + `uki-signed.efi` | **PASS (ON TRIAL)** | `52.6 s` / `2bf81a52` | `SecureBoot=1`, `SetupMode=0`, `lockdown=[integrity]`, `uefi_secure_boot=enforcing`, `31/31` DMA IOMMU, `apple_sep` bound (`handoff_active=1`, `csr_slot_flags=0x00000006`, `mbl=728 B`), **7/7 runtime refusals PASS** — proves `e5` refusal was signature verification, not DTB corruption |
| `final-prod` | Plain reboot after restore & key/kit deletion | **PASS (RESTORED)** | `33.5 s` / `34deef09` | `boot-ctxr.bin` `23c19b1081c3d171`, `BOOTAA64.EFI` `bc56214cb95b3615`, `aura-try=none`, `SecureBoot=0`, `lockdown=[none]`, `failed=0` |

## Runtime Refusals Verified on `e1-signed` and `e5c-tamperctl`

- `NEG module-unsigned`: `REFUSED` (`insmod: ERROR: could not insert module ... unsigned.ko: Key was rejected by service`)
- `NEG module-tampered`: `REFUSED` (`insmod: ERROR: could not insert module ... tampered.ko: Key was rejected by service`)
- `POS module-signed`: `loaded (control)` (`dummy.ko`, unloaded cleanly)
- `NEG kexec_file_load`: `REFUSED` (`Operation not permitted`)
- `NEG kexec_load`: `REFUSED` (`Function not implemented`, `CONFIG_KEXEC` compiled out)
- `NEG lockdown-lift` (`echo none > /sys/kernel/security/lockdown`): `REFUSED` (`Operation not permitted`)
- `NEG devmem-read` (`dd if=/dev/mem`): `REFUSED` (`Operation not permitted`)
- `NEG kexec-reenable` (`sysctl -w kernel.kexec_load_disabled=0`): `REFUSED` (`Invalid argument`)
- Cmdline hardening: `lockdown=integrity`, `module.sig_enforce=1`, `sysctl.kernel.kexec_load_disabled=1`, `iommu.passthrough=0`, `aurora.vendorfw=sha256:cb5b334f3974ab290b25ffda9b884dd289ce25cf2ad89e296807232e9973017f`, `aurora.sbtest_addon_signed=1` present; `aurora.sbtest_addon_unsigned=1`, `aurora.sbtest_addon_stranger=1`, and all rescue words absent.

## Notes

- Verified on the shipped T8152 SEP CSR handoff path (`aurora,sep-handoff-version = <1>`): `aura#944` (`772fbfdd`, merged) fixes `src/asc.c` `"iop-sep,ascwrap-v8"` mailbox matching in Stage 2, and `linux#6911` (`4fdf64f14feb`) accepts Stage-2-enabled SID 0 in `apple,t8152-sep-dart` (`cold_sep`) when `/chosen/aurora,sep-handoff` is present.
- `uboot-aurora 2026.07.aurora15-2` populates `/sys/firmware/aurora/boot_security/uefi_secure_boot=enforcing` and `policy=u-boot enforce, stage2 enforce, stage1 off`, with `measurement@4..7` explicitly recording `verified` for the signed UKI + signed addon and `bad-signature` for the unsigned and stranger-signed addons.
- Production default remains dev Stage 1 (no LocalPolicy/Stage 1 enrolment change); full shipping enablement (enforcing Stage 1 enrolment, release keys, installer option, read-only root) remains tracked in `aurora-platform#57`.
