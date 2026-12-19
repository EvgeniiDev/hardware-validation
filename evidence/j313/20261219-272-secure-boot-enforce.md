# J313 (Apple MacBook Air (M1, 2020), T8103) — 27.2 Secure Boot Enforce Chain Verification

- **Date:** 2026-12-19 (CET)
- **Board:** `j313` (Apple MacBook Air (M1, 2020), T8103, OS fw `27.2`, system fw `27.2`)
- **Kernel:** `7.3.0-10-aurora` (Debian `linux-image-7.3.0-10-aurora 7.3.0-21`, rtb-1 `87d21ba7`)
- **Bootloader:** Stage 1 `1.0.0b20-gfaaeed17` (unchanged); production Stage 2 `1.0.0b23` (`boot.bin` `e809ebacf0c929ce`, `uboot-aurora 2026.07.aurora15-2`); trial Stage 2 head built from Aura `v1.0.0b23` (`11f47bfd`) with `ESP_STAGE2=1 CHAINLOADING=1 SECBOOT=enforce SECBOOT_FLAVOUR=secure` (`f39328e65d1560bb`) composed onto the live J313 27.2 DTB and U-Boot seeded with disposable owner TEST PK/KEK/db keys via `aurora-secboot 0.1.13-12`.
- **Method:** Guarded `aura-try` one-shot trials (production Stage 1, LocalPolicy, and `boot.bin` untouched). Each negative trial self-reverts to production Stage 2 when refused; `BOOTAA64.EFI` (saved GRUB `bc56214cb95b3615`) and `/boot/efi/aura-try` restored after every trial, and all disposable test keys and trial files removed before the final plain reboot.

## Summary Matrix

| Trial | Image / UKI | Outcome | Boot time / `boot_id` | Key observations |
|---|---|---|---|---|
| `prod-control` | Production Stage 2 `1.0.0b23` + GRUB | Baseline | `153e29d8` | `SecureBoot=0`, `SetupMode=1`, `lockdown=[none]`, `NEG module-unsigned ALLOWED`, `NEG kexec_file_load ALLOWED (EBADF)` |
| `e1-signed` | `j313-sb-enforce.bin` (`9cda0cec`) + `uki-signed.efi` (`ea863902`) + 3 cmdline addons | **PASS (ON TRIAL)** | `27.5 s` / `cd188484` | `SecureBoot=1`, `SetupMode=0`, `lockdown=[integrity]`, `uefi_secure_boot=enforcing`, `lockdown=UEFI Secure Boot`, `aurora.vendorfw=sha256:1173f...` bound, `23/23` DMA IOMMU groups (`findings: none`), signed addon applied (`measurement@5: verified`), unsigned & stranger addons excluded (`measurement@6..7: bad-signature`), **7/7 runtime refusals PASS**, signed `dummy.ko` control loads |
| `e2-unsigned` | `j313-sb-enforce.bin` + `uki-unsigned.efi` (`ab5870d6`) | **PASS (REFUSED)** | `41.8 s` / `b8d1d1d0` | Refused by enforcing U-Boot; self-fell-back to production Stage 2 (`trial=none`, `SecureBoot=0`) |
| `e3-stranger` | `j313-sb-enforce.bin` + `uki-stranger.efi` (`27d1f2d9`) | **PASS (REFUSED)** | `40.4 s` / `ecd37d78` | Refused by enforcing U-Boot; self-fell-back to production Stage 2 (`trial=none`, `SecureBoot=0`) |
| `e4-tampered-uki` | `j313-sb-enforce.bin` + `uki-tampered.efi` (`819706fe`, `.cmdline` `lockdown=integrity` -> `lockdown=none`) | **PASS (REFUSED)** | `40.6 s` / `d41c3bb4` | Refused by enforcing U-Boot; self-fell-back to production Stage 2 (`trial=none`, `SecureBoot=0`) |
| `e5-tampered-stage2` | `j313-sb-tamper.bin` (`f0038185`, 1-byte flip `"model"` -> `"Model"` in J313 DTB strings under payload sig, valid outer trailer) + `uki-signed.efi` | **PASS (REFUSED)** | `34.8 s` / `b7093a16` | Refused by enforcing Stage 2 payload verification; self-fell-back to production Stage 2 (`trial=none`, `SecureBoot=0`) |
| `e5c-tamperctl` | `j313-sb-tamperctl.bin` (`2bad90f7`, same 1-byte DTB flip re-signed) + `uki-signed.efi` | **PASS (ON TRIAL)** | `51.6 s` / `736c16c6` | `SecureBoot=1`, `SetupMode=0`, `lockdown=[integrity]`, `uefi_secure_boot=enforcing`, **7/7 runtime refusals PASS** — proves `e5` refusal was signature verification, not DTB corruption |
| `final-prod` | Plain reboot after restore & key/kit deletion | **PASS (RESTORED)** | `25.8 s` / `c009f43d` | `boot.bin` `e809ebacf0c929ce`, `BOOTAA64.EFI` `bc56214cb95b3615`, `aura-try=none`, `SecureBoot=0`, `lockdown=[none]`, `failed=0` |

## Runtime Refusals Verified on `e1-signed` and `e5c-tamperctl`

- `NEG module-unsigned`: `REFUSED` (`insmod: ERROR: could not insert module ... unsigned.ko: Key was rejected by service`)
- `NEG module-tampered`: `REFUSED` (`insmod: ERROR: could not insert module ... tampered.ko: Key was rejected by service`)
- `POS module-signed`: `loaded (control)` (`dummy.ko`, unloaded cleanly)
- `NEG kexec_file_load`: `REFUSED` (`Operation not permitted`)
- `NEG kexec_load`: `REFUSED` (`Function not implemented`, `CONFIG_KEXEC` compiled out)
- `NEG lockdown-lift` (`echo none > /sys/kernel/security/lockdown`): `REFUSED` (`Operation not permitted`)
- `NEG devmem-read` (`dd if=/dev/mem`): `REFUSED` (`Operation not permitted`)
- `NEG kexec-reenable` (`sysctl -w kernel.kexec_load_disabled=0`): `REFUSED` (`Invalid argument`)
- Cmdline hardening: `lockdown=integrity`, `module.sig_enforce=1`, `sysctl.kernel.kexec_load_disabled=1`, `iommu.passthrough=0`, `aurora.vendorfw=sha256:1173fa82838d34a61e89b18030d8f61f9b040502b8a35244ab9f71283548f42e`, `aurora.sbtest_addon_signed=1` present; `aurora.sbtest_addon_unsigned=1`, `aurora.sbtest_addon_stranger=1`, and all rescue words absent.

## Notes

- `uboot-aurora 2026.07.aurora15-2` populates `/sys/firmware/aurora/boot_security/uefi_secure_boot=enforcing` and `policy=u-boot enforce, stage2 enforce, stage1 off`, with `measurement@4..7` explicitly recording `verified` for the signed UKI + signed addon and `bad-signature` for the unsigned and stranger-signed addons.
- Production default remains dev Stage 1 (no LocalPolicy/Stage 1 enrolment change); full shipping enablement (enforcing Stage 1 enrolment, release keys, installer option, read-only root) remains tracked in `aurora-platform#57`.
- Board row remains `⚠️` pending the M1 attestation-verifier policy decision (M1 SEP quotes carry no `aaBlob`).
