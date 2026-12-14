# J700 (MacBook Neo, T8140) — 27.2 Secure Boot Enforce Chain Verification

- **Date:** 2026-12-14 (AEDT)
- **Board:** `j700` (Apple MacBook Neo, T8140, OS fw `27.2`, system fw `27.2`)
- **Kernel:** `7.3.0-735485e60c8c-49092825627.1-aurora-edge` (saved default, `47103b933898412ab1e82c0e42c27a6c-7.3.0-735485e60c8c-49092825627.1-aurora-edge`)
- **Bootloader:** Stage 1 `1.0.0b20-179-gb8c198bd` (unchanged); production Stage 2 `dev-048369eb64c8` (`boot-ctxr.bin` `278026f95eb8fa98`, U-Boot `0eb95ea8`); trial Stage 2 head built from Aura `048369eb64c8` with `ESP_STAGE2=1 SECBOOT=enforce SECBOOT_FLAVOUR=secure` (`1.0.0b20-185-g048369eb`, `8a3d96830ceb8848`) composed onto the live J700 27.2 DTB and U-Boot seeded with disposable owner TEST PK/KEK/db keys via `aurora-secboot` (`aurora-platform` `main`).
- **Method:** Guarded `aura-try` one-shot trials (production Stage 1, LocalPolicy, and `boot-ctxr.bin` untouched). Each negative trial self-reverts to production Stage 2 when refused; `BOOTAA64.EFI` (saved shim `24320d316702ae9a`) and `/boot/efi/aura-try` restored after every trial, and all test keys and trial files removed before the final plain reboot.

## Summary Matrix

| Trial | Image / UKI | Outcome | Boot time / `boot_id` | Key observations |
|---|---|---|---|---|
| `prod-control` | Production Stage 2 `dev-048369eb64c8` + shim/GRUB | Baseline | `cfb21bd7` | `SecureBoot=0`, `SetupMode=1`, `lockdown=[none]`, `NEG module-unsigned ALLOWED`, `NEG kexec_load ALLOWED` |
| `e1-signed` | `j700-272-enforce.bin` (`c0c2820e`) + `uki-signed.efi` (`ee5ae7f1`) + 3 cmdline addons | **PASS (ON TRIAL)** | `33 s` / `6de3741f` | `SecureBoot=1`, `SetupMode=0`, `lockdown=[integrity]`, `integrity: secureboot mode enabled`, owner db X.509 cert loaded, `aurora.vendorfw=sha256:1eafa6944e3e8e80...` bound & verified, `30/30` DMA IOMMU groups, signed addon applied, unsigned & stranger addons excluded, **7/7 runtime refusals PASS**, signed `dummy.ko` control loads |
| `e2-unsigned` | `j700-272-enforce.bin` + `uki-unsigned.efi` (`7ad8b7c0`) | **PASS (REFUSED)** | `52 s` / `5b370757` | Refused by enforcing U-Boot; self-fell-back to production Stage 2 (`trial=none`, `SecureBoot=0`) |
| `e3-stranger` | `j700-272-enforce.bin` + `uki-stranger.efi` (`e904885d`) | **PASS (REFUSED)** | `50 s` / `d43bf0fc` | Refused by enforcing U-Boot; self-fell-back to production Stage 2 (`trial=none`, `SecureBoot=0`) |
| `e4-tampered-uki` | `j700-272-enforce.bin` + `uki-tampered.efi` (`9a65bc1b`, `.cmdline` `lockdown=integrity` -> `lockdown=none`) | **PASS (REFUSED)** | `51 s` / `7ad8aa4d` | Refused by enforcing U-Boot; self-fell-back to production Stage 2 (`trial=none`, `SecureBoot=0`) |
| `e5-tampered-stage2` | `j700-272-tamper.bin` (`7e519b6f`, 1-byte flip `"model"` -> `"Model"` in J700 DTB strings under payload sig, valid outer trailer) + `uki-signed.efi` | **PASS (REFUSED)** | `50 s` / `a6c027a1` | Refused by enforcing Stage 2 payload verification; self-fell-back to production Stage 2 (`trial=none`, `SecureBoot=0`) |
| `e5c-tamperctl` | `j700-272-tamperctl.bin` (`cd8da55c`, same 1-byte DTB flip re-signed) + `uki-signed.efi` | **PASS (ON TRIAL)** | `49 s` / `ceead9c0` | `SecureBoot=1`, `SetupMode=0`, `lockdown=[integrity]`, **7/7 runtime refusals PASS** — proves `e5` refusal was signature verification, not DTB corruption |
| `final-prod` | Plain reboot after restore & key/kit deletion | **PASS (RESTORED)** | `58 s` / `938f2fb5` | `boot-ctxr.bin` `278026f95eb8fa98`, `BOOTAA64.EFI` `24320d316702ae9a`, `boot_success=1`, `next_entry` empty, `marker=none`, `Enforcing`, `failed=0` |

## Runtime Refusals Verified on `e1-signed` and `e5c-tamperctl`

- `NEG module-unsigned`: `REFUSED` (`insmod: ERROR: could not insert module ... unsigned.ko: Key was rejected by service`)
- `NEG module-tampered`: `REFUSED` (`insmod: ERROR: could not insert module ... tampered.ko: Key was rejected by service`)
- `POS module-signed`: `loaded (control)` (`dummy.ko`, unloaded cleanly)
- `NEG kexec_file_load`: `REFUSED` (`Operation not permitted`)
- `NEG kexec_load`: `REFUSED` (`Operation not permitted`)
- `NEG lockdown-lift` (`echo none > /sys/kernel/security/lockdown`): `REFUSED` (`Operation not permitted`)
- `NEG devmem-read` (`dd if=/dev/mem`): `REFUSED` (`Operation not permitted`)
- `NEG kexec-reenable` (`sysctl -w kernel.kexec_load_disabled=0`): `REFUSED` (`Invalid argument`)
- Cmdline hardening: `lockdown=integrity`, `module.sig_enforce=1`, `sysctl.kernel.kexec_load_disabled=1`, `iommu.passthrough=0`, `aurora.vendorfw=sha256:1eafa6944e3e8e80a7339ddc58a4d502b8f69a04257846f8c61cb18ee7b698c5`, `aurora.sbtest_addon_signed=1` present; `aurora.sbtest_addon_unsigned=1`, `aurora.sbtest_addon_stranger=1`, and all rescue words absent.

## Notes

- The live Neo Stage 2 currently embeds U-Boot `0eb95ea8` (2026-12-02), which predates `u-boot#86` (`65cb8c2d`), so `fdt_shrink_to_minimum(blob, 0)` omitted U-Boot's FDT boot-security measurements (`record.uefi_secure_boot=unknown`), while UEFI Secure Boot enforcement (`SecureBoot=1`, `SetupMode=0`, `integrity: secureboot mode enabled`, owner db X.509 certificate loaded, `lockdown=UEFI Secure Boot`, and all UKI/addon rejections) ran and enforced cleanly.
- Production default remains dev Stage 1 (no LocalPolicy/Stage 1 enrolment change); full shipping enablement (enforcing Stage 1 enrolment, release keys, installer option, read-only root) remains tracked in `aurora-platform#57`.
