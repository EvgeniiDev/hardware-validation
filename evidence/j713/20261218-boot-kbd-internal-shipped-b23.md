# J713 internal boot keyboard initialization on shipped `stage1b23` Stage 2 payloads (18 December 2026)

Paired single-boot U-Boot and Linux MTP keyboard initialization receipts for MacBook Air 13-inch M4 (`j713`, T8132, system firmware `27.2`) across all three published `stage1b23` fresh-install distro Stage 2 payloads (Arch, Debian, NixOS), complementing the warm and cold `2b7cca5bb0c8` proofs in [20261218-uboot-2b7cca5b.md](20261218-uboot-2b7cca5b.md) and prior 2026-12-16 hands-on Limine/U-Boot prompt typing in [20261216-boot-kbd.md](20261216-boot-kbd.md).

All three legs ran as reversible one-shot `/boot/efi/aura-try` trials over saved EDGE kernel `7.3.0+` (`07adaadd88ab`) with saved Stage 1, saved Stage 2 (`dev-8785b07e4bf4`), and GRUB `saved_entry` unchanged.

## Shipped Stage 2 trials (3/3 distros PASS)

| Distro payload | Boot ID | Aura Stage 2 | U-Boot | `bootstage` | MTP DT handoff & Linux inputs | Errors |
|---|---|---|---|---|---|---|
| Arch (`payload-arch-minimal-50205075115-stage1b23`, `boot-ctxr-j713.bin` `a3b97c80bff7`) | `c0f0ae9f-2e41-42e7-bea6-8d2d6923f96f` | `1.0.0b21.3` | `2026.07-aurora-src.20261217203151-g2b7cca5bb0c8` | `mtpkbd ready` | `mtp_sid=0`, `remap=[1,0,2,0,3,0]`, `mtp-live-v1`, `rtkit-inherited=[1]`, `Apple MTP keyboard` (`event3`), `multi-touch` (`event4`), `Force Click` (`event2`) | `0` |
| Debian (`payload-debian-minimal-50211715251-stage1b23`, `boot-ctxr-j713.bin` `069a21a71b91`) | `8f2f05fc-da99-4d56-ab2d-252e2a49316d` | `1.0.0b21.3-ga50b4a4c` | `2026.07-aurora-src.20261217203151-g2b7cca5bb0c8` | `mtpkbd ready` | `mtp_sid=0`, `remap=[1,0,2,0,3,0]`, `mtp-live-v1`, `rtkit-inherited=[1]`, `Apple MTP keyboard` (`event3`), `multi-touch` (`event4`), `Force Click` (`event2`) | `0` |
| NixOS (`payload-nixos-minimal-50212948813-stage1b23`, `boot-ctxr-j713.bin` `85735070a370`) | `62d71044-80d9-46b1-b57f-6fa1d2b87e96` | `1.0.0b21-gf05476d7` | `2026.07` (`4fbeba8c79ef`, unstamped `2b7cca5bb0c8` Nix build) | `mtpkbd ready` | `mtp_sid=0`, `remap=[1,0,2,0,3,0]`, `mtp-live-v1`, `rtkit-inherited=[1]`, `Apple MTP keyboard` (`event3`), `multi-touch` (`event4`), `Force Click` (`event2`) | `0` |

*Note on NixOS version strings:* `nixos-aurora` (`cfac43b279d2`) builds the same `u-boot` `2b7cca5bb0c8` source (`Dec 17 2026 - 20:31:51 +0000`, `u-boot-nodtb.bin` SHA-256 `4fbeba8c79ef5215b79979227bc0c2ba1f59545b1ed2135daced530597d24d7d`) without a `.git` commit suffix in `PLAIN_VERSION`, so the U-Boot banner reports `U-Boot 2026.07 (Dec 17 2026 - 20:31:51 +0000) 2026.07-2-asahi` (`chosen/u-boot,version = 2026.07`) and Stage 2 reports `1.0.0b21-gf05476d7`.

## Representative same-boot U-Boot and Linux excerpts (`c0f0ae9f-2e41-42e7-bea6-8d2d6923f96f`)

1. **U-Boot initialization (`/proc/device-tree/bootstage`):**
   `reset` -> `board_init_f` -> `dm_f` -> `board_init_r` -> `dm_r` -> **`mtpkbd ready`** -> `main_loop` -> `efi_install_fdt`.
2. **Linux MTP handoff and keyboard registration (same boot):**
   - `apple-dart 394800000.iommu: Retaining the live T8132 MTP bypass`
   - `rtkit-helper 394600000.mtp: adopted the running RTKit session (3 retained buffers)` (prior to keyboard and trackpad registration)
   - `dockchannel-hid 394b28000.input: Interface keyboard is now ready`
   - `input: Apple MTP keyboard as /devices/platform/soc/394b14000.fifo/394b28000.input/0019:05AC:035B.0003/input/input7`
   - `apple 0019:05AC:035B.0003: input,hidraw2: HOST HID v5.20 Keyboard [Apple MTP keyboard] on 394b28000.input-2 (keyboard)`
   - `magicmouse 0019:05AC:035B.0002: initialised MTP haptics`; `mtp_error_count = 0`.
3. **Saved boot restore:**
   Returned cleanly to saved `dev-8785b07e4bf4` (`boot_id=62c2b0d4-2878-4baf-b490-361f0d56cf6a` after Arch/Debian and `5f1856a4-8e22-45d8-a644-3852ba925a99` after NixOS), ESP `aura-try` and `adopttry.bin` removed, `Enforcing`, `0` failed units.

## Scope and limits

- Paired U-Boot (`mtpkbd ready`) and Linux (`Apple MTP keyboard`) initialization verified on both warm and cold boots (`20261218-uboot-2b7cca5b.md`) and across all three shipped `stage1b23` distro Stage 2 payloads above; physical Limine arrows/Enter and U-Boot prompt typing were previously confirmed on 2026-12-16 (`20261216-boot-kbd.md`). `boot-kbd-internal` remains `partial` (keeping `hardware-validation#122`) pending one physical arrow/Enter selection in GRUB at `2b7cca5bb0c8`.
- USB boot keyboard (`boot-kbd-usb`) remains `broken` separately (`u-boot#126`).
