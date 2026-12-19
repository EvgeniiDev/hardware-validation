# J274 (Apple Mac mini (M1, 2020), T8103) — 27.2 Secure Boot Enforce Chain Verification

- **Date:** 2026-12-19 (CET)
- **Board:** `j274` (Apple Mac mini (M1, 2020), T8103, OS fw `27.2`, system fw `27.2`)
- **Kernel:** `7.3.0-10-aurora` (Debian `linux-image-7.3.0-10-aurora 7.3.0-21`, rtb-1 `87d21ba7`)
- **Bootloader:** Stage 1 `1.0.0b20-gfaaeed17` (unchanged); production Stage 2 `1.0.0b23` (`boot.bin` `e809ebacf0c929ce`, `uboot-aurora 2026.07.aurora15-2`); trial Stage 2 head built from Aura `v1.0.0b23` (`11f47bfd`) with `ESP_STAGE2=1 CHAINLOADING=1 SECBOOT=enforce SECBOOT_FLAVOUR=secure` (`f39328e65d1560bb`) composed onto the live J274 27.2 DTB and U-Boot seeded with disposable owner TEST PK/KEK/db keys via `aurora-secboot 0.1.13-12`.
- **Method:** Guarded `aura-try` one-shot trials (production Stage 1, LocalPolicy, and `boot.bin` untouched). Each negative trial self-reverts to production Stage 2 when refused; `BOOTAA64.EFI` (saved GRUB `bc56214cb95b3615`) and `/boot/efi/aura-try` restored after every trial, and all disposable test keys and trial files removed before the final plain reboot.

## Summary Matrix

| Trial | Image / UKI | Outcome | Boot time / `boot_id` | Key observations |
|---|---|---|---|---|
| `prod-control` | Production Stage 2 `1.0.0b23` + GRUB | Baseline | `7570eaa2` | `SecureBoot=0`, `SetupMode=1`, `lockdown=[none]`, `NEG module-unsigned ALLOWED`, `NEG kexec_file_load ALLOWED (EBADF)` |
| `e1-signed` | `j274-sb-enforce.bin` (`c8cbc2a7`) + `uki-signed.efi` (`c3fedb66`) + 3 cmdline addons | **PASS (ON TRIAL)** | `35.7 s` / `31c2a4e7` | `SecureBoot=1`, `SetupMode=0`, `lockdown=[integrity]`, `uefi_secure_boot=enforcing`, `lockdown=UEFI Secure Boot`, `aurora.vendorfw=sha256:fedf6...` bound, `22/22` DMA IOMMU groups (`findings: none`), signed addon applied (`measurement@5: verified`), unsigned & stranger addons excluded (`measurement@6..7: bad-signature`), **7/7 runtime refusals PASS**, signed `dummy.ko` control loads |
| `e2-unsigned` | `j274-sb-enforce.bin` + `uki-unsigned.efi` (`f2bf7dce`) | **PASS (REFUSED)** | `51.2 s` / `65106b68` | Refused by enforcing U-Boot; self-fell-back to production Stage 2 (`trial=none`, `SecureBoot=0`) |
| `e3-stranger` | `j274-sb-enforce.bin` + `uki-stranger.efi` (`37c37446`) | **PASS (REFUSED)** | `52.2 s` / `ceef1b69` | Refused by enforcing U-Boot; self-fell-back to production Stage 2 (`trial=none`, `SecureBoot=0`) |
| `e4-tampered-uki` | `j274-sb-enforce.bin` + `uki-tampered.efi` (`63f1de69`, `.cmdline` `lockdown=integrity` -> `lockdown=none`) | **PASS (REFUSED)** | `56.8 s` / `28bc3dd0` | Refused by enforcing U-Boot; self-fell-back to production Stage 2 (`trial=none`, `SecureBoot=0`) |
| `e5-tampered-stage2` | `j274-sb-tamper.bin` (`f1a266fe`, 1-byte flip `"model"` -> `"Model"` in J274 DTB strings under payload sig, valid outer trailer) + `uki-signed.efi` | **PASS (REFUSED)** | `48.8 s` / `af981a32` | Refused by enforcing Stage 2 payload verification; self-fell-back to production Stage 2 (`trial=none`, `SecureBoot=0`) |
| `e5c-tamperctl` | `j274-sb-tamperctl.bin` (`2c382e0e`, same 1-byte DTB flip re-signed) + `uki-signed.efi` | **PASS (ON TRIAL)** | `58.9 s` / `73d3b371` | `SecureBoot=1`, `SetupMode=0`, `lockdown=[integrity]`, `uefi_secure_boot=enforcing`, **7/7 runtime refusals PASS** — proves `e5` refusal was signature verification, not DTB corruption |
| `final-prod` | Plain reboot after restore & key/kit deletion | **PASS (RESTORED)** | `36.0 s` / `50be21d0` | `boot.bin` `e809ebacf0c929ce`, `BOOTAA64.EFI` `bc56214cb95b3615`, `aura-try=none`, `SecureBoot=0`, `lockdown=[none]`, `failed=0` |

## Runtime Refusals Verified on `e1-signed` and `e5c-tamperctl`

- `NEG module-unsigned`: `REFUSED` (`insmod: ERROR: could not insert module ... unsigned.ko: Key was rejected by service`)
- `NEG module-tampered`: `REFUSED` (`insmod: ERROR: could not insert module ... tampered.ko: Key was rejected by service`)
- `POS module-signed`: `loaded (control)` (`dummy.ko`, unloaded cleanly)
- `NEG kexec_file_load`: `REFUSED` (`Operation not permitted`)
- `NEG kexec_load`: `REFUSED` (`Function not implemented`, `CONFIG_KEXEC` compiled out)
- `NEG lockdown-lift` (`echo none > /sys/kernel/security/lockdown`): `REFUSED` (`Operation not permitted`)
- `NEG devmem-read` (`dd if=/dev/mem`): `REFUSED` (`Operation not permitted`)
- `NEG kexec-reenable` (`sysctl -w kernel.kexec_load_disabled=0`): `REFUSED` (`Invalid argument`)
- Cmdline hardening: `lockdown=integrity`, `module.sig_enforce=1`, `sysctl.kernel.kexec_load_disabled=1`, `iommu.passthrough=0`, `aurora.vendorfw=sha256:fedf68dc3c2482493f8f0ce41a8c6477963c4e332999bfa93531edfbc63e0595`, `aurora.sbtest_addon_signed=1` present; `aurora.sbtest_addon_unsigned=1`, `aurora.sbtest_addon_stranger=1`, and all rescue words absent.

## Notes

- `uboot-aurora 2026.07.aurora15-2` populates `/sys/firmware/aurora/boot_security/uefi_secure_boot=enforcing` and `policy=u-boot enforce, stage2 enforce, stage1 off`, with `measurement@4..7` explicitly recording `verified` for the signed UKI + signed addon and `bad-signature` for the unsigned and stranger-signed addons.
- Production default remains dev Stage 1 (no LocalPolicy/Stage 1 enrolment change); full shipping enablement (enforcing Stage 1 enrolment, release keys, installer option, read-only root) remains tracked in `aurora-platform#57`.
- Board row remains `⚠️` pending the M1 attestation-verifier policy decision (M1 SEP quotes carry no `aaBlob`).
