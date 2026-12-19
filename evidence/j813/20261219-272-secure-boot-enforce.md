# J813 (Apple MacBook Air (13-inch, M5, 2026), T8142) — 27.2 Secure Boot Enforce Chain Verification

- **Date:** 2026-12-19 (CET)
- **Board:** `j813` (Apple MacBook Air (13-inch, M5, 2026), T8142, OS fw `27.2`, system fw `27.2`)
- **Kernel:** `7.3.0-10-aurora` (Debian `linux-image-7.3.0-10-aurora 7.3.0-21`, rtb-1 `87d21ba7`)
- **Bootloader:** Stage 1 `1.0.0b20-gfaaeed17` (unchanged); production Stage 2 `1.0.0b23` (`boot-ctxr.bin` `d94ab96f398f4365`, `uboot-aurora 2026.07.aurora15-2`); trial Stage 2 head built from Aura `v1.0.0b23` (`11f47bfd`) with `ESP_STAGE2=1 CHAINLOADING=1 SECBOOT=enforce SECBOOT_FLAVOUR=secure` (`f39328e65d1560bb`) composed onto the live J813 27.2 DTB and U-Boot seeded with disposable owner TEST PK/KEK/db keys via `aurora-secboot 0.1.13-12`.
- **Method:** Guarded `aura-try` one-shot trials (production Stage 1, LocalPolicy, and `boot-ctxr.bin` untouched). Each negative trial self-reverts to production Stage 2 when refused; `BOOTAA64.EFI` (saved GRUB `bc56214cb95b3615`) and `/boot/efi/aura-try` restored after every trial, and all disposable test keys and trial files removed before the final plain reboot.

## Summary Matrix

| Trial | Image / UKI | Outcome | Boot time / `boot_id` | Key observations |
|---|---|---|---|---|
| `prod-control` | Production Stage 2 `1.0.0b23` + GRUB | Baseline | `ff3de830` | `SecureBoot=0`, `SetupMode=1`, `lockdown=[none]`, `NEG module-unsigned ALLOWED`, `NEG kexec_file_load ALLOWED (EBADF)` |
| `e1-signed` | `j813-sb-enforce.bin` (`6b587ee6`) + `uki-signed.efi` (`d765c2c4`) + 3 cmdline addons | **PASS (ON TRIAL)** | `35.5 s` / `e1013643` | `SecureBoot=1`, `SetupMode=0`, `lockdown=[integrity]`, `uefi_secure_boot=enforcing`, `lockdown=UEFI Secure Boot`, `aurora.vendorfw=sha256:c81f4...` bound, `30/30` DMA IOMMU groups (`findings: none`), signed addon applied (`measurement@5: verified`), unsigned & stranger addons excluded (`measurement@6..7: bad-signature`), **7/7 runtime refusals PASS**, signed `dummy.ko` control loads |
| `e2-unsigned` | `j813-sb-enforce.bin` + `uki-unsigned.efi` (`a45889ea`) | **PASS (REFUSED)** | `30.4 s` / `35670490` | Refused by enforcing U-Boot; self-fell-back to production Stage 2 (`trial=none`, `SecureBoot=0`) |
| `e3-stranger` | `j813-sb-enforce.bin` + `uki-stranger.efi` (`d035354e`) | **PASS (REFUSED)** | `51.6 s` / `01bc0598` | Refused by enforcing U-Boot; self-fell-back to production Stage 2 (`trial=none`, `SecureBoot=0`) |
| `e4-tampered-uki` | `j813-sb-enforce.bin` + `uki-tampered.efi` (`e9748324`, `.cmdline` `lockdown=integrity` -> `lockdown=none`) | **PASS (REFUSED)** | `51.5 s` / `690aae88` | Refused by enforcing U-Boot; self-fell-back to production Stage 2 (`trial=none`, `SecureBoot=0`) |
| `e5-tampered-stage2` | `j813-sb-tamper.bin` (`bf93f80d`, 1-byte flip `"model"` -> `"Model"` in J813 DTB strings under payload sig, valid outer trailer) + `uki-signed.efi` | **PASS (REFUSED)** | `51.0 s` / `dad007e6` | Refused by enforcing Stage 2 payload verification; self-fell-back to production Stage 2 (`trial=none`, `SecureBoot=0`) |
| `e5c-tamperctl` | `j813-sb-tamperctl.bin` (`6d2e02db`, same 1-byte DTB flip re-signed) + `uki-signed.efi` | **PASS (ON TRIAL)** | `46.2 s` / `a465cf9a` | `SecureBoot=1`, `SetupMode=0`, `lockdown=[integrity]`, `uefi_secure_boot=enforcing`, **7/7 runtime refusals PASS** — proves `e5` refusal was signature verification, not DTB corruption |
| `final-prod` | Plain reboot after restore & key/kit deletion | **PASS (RESTORED)** | `35.6 s` / `b8c45760` | `boot-ctxr.bin` `d94ab96f398f4365`, `BOOTAA64.EFI` `bc56214cb95b3615`, `aura-try=none`, `SecureBoot=0`, `lockdown=[none]`, `failed=0` |

## Runtime Refusals Verified on `e1-signed` and `e5c-tamperctl`

- `NEG module-unsigned`: `REFUSED` (`insmod: ERROR: could not insert module ... unsigned.ko: Key was rejected by service`)
- `NEG module-tampered`: `REFUSED` (`insmod: ERROR: could not insert module ... tampered.ko: Key was rejected by service`)
- `POS module-signed`: `loaded (control)` (`dummy.ko`, unloaded cleanly)
- `NEG kexec_file_load`: `REFUSED` (`Operation not permitted`)
- `NEG kexec_load`: `REFUSED` (`Function not implemented`, `CONFIG_KEXEC` compiled out)
- `NEG lockdown-lift` (`echo none > /sys/kernel/security/lockdown`): `REFUSED` (`Operation not permitted`)
- `NEG devmem-read` (`dd if=/dev/mem`): `REFUSED` (`Operation not permitted`)
- `NEG kexec-reenable` (`sysctl -w kernel.kexec_load_disabled=0`): `REFUSED` (`Invalid argument`)
- Cmdline hardening: `lockdown=integrity`, `module.sig_enforce=1`, `sysctl.kernel.kexec_load_disabled=1`, `iommu.passthrough=0`, `aurora.vendorfw=sha256:c81f4144134d3f1d26482a51da960c14302fb758535c6f6c5d37d32e57d30fba`, `aurora.sbtest_addon_signed=1` present; `aurora.sbtest_addon_unsigned=1`, `aurora.sbtest_addon_stranger=1`, and all rescue words absent.

## Notes

- `uboot-aurora 2026.07.aurora15-2` populates `/sys/firmware/aurora/boot_security/uefi_secure_boot=enforcing` and `policy=u-boot enforce, stage2 enforce, stage1 off`, with `measurement@4..7` explicitly recording `verified` for the signed UKI + signed addon and `bad-signature` for the unsigned and stranger-signed addons.
- Production default remains dev Stage 1 (no LocalPolicy/Stage 1 enrolment change); full shipping enablement (enforcing Stage 1 enrolment, release keys, installer option, read-only root) remains tracked in `aurora-platform#57`.
