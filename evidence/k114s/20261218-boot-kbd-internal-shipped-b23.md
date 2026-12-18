# K114s internal boot keyboard initialization on shipped `stage1b23` Stage 2 payloads (18 December 2026)

Paired single-boot U-Boot and Linux MTP keyboard initialization receipts for MacBook Pro 14-inch M5 Pro (`k114s`, T6050, system firmware `27.2`) across all three published `stage1b23` fresh-install distro Stage 2 payloads (Arch, Debian, NixOS), witnessed by reversible one-shot `/boot/efi/aura-try` trials over saved EDGE kernel `7.3.0+` (`07adaadd88ab`) with zero modifications to saved Stage 1, saved Stage 2 (`boot-ctxr.bin` / `boot.bin` SHA-256 `78f374d3`), or GRUB `saved_entry`.

This supersedes the 2026-12-14 `broken` entry recorded against U-Boot `2026.07-g5c0d5fe1a222` (tracked in [aurora-silicon/u-boot#100](https://github.com/aurora-silicon/u-boot/issues/100)) now that the shipped Stage 2 payloads carry U-Boot `2026.07-aurora-src.20261217203151-g2b7cca5bb0c8` (with `u-boot#133`, `u-boot#141`, and `u-boot#142`).

## Shipped Stage 2 trials (3/3 distros PASS)

| Distro payload | Boot ID | Aura Stage 2 | U-Boot | `bootstage` | Linux MTP handoff & inputs | Errors |
|---|---|---|---|---|---|---|
| Arch (`payload-arch-minimal-50205075115-stage1b23`, `boot-ctxr-k114s.bin` `e675700d`) | `856d3829-be58-4c89-970d-1673c946b7a5` | `1.0.0b21.3` | `2026.07-aurora-src.20261217203151-g2b7cca5bb0c8` | `mtpkbd ready` | `mtp-dart-pt` + `mtp-rtkit` retained, 3 buffers adopted, `Apple MTP keyboard` (`event6`), `multi-touch` (`event7`), `Force Click` (`event4`), `touch screen` (`event5`) | `0` MTP / `0` fatal |
| Debian (`payload-debian-minimal-50211715251-stage1b23`, `boot-ctxr-k114s.bin` `cd25b71e`) | `48516ba3-3da4-45e3-a350-6f0ceeb397e5` | `1.0.0b21.3-ga50b4a4c` | `2026.07-aurora-src.20261217203151-g2b7cca5bb0c8` | `mtpkbd ready` | `mtp-dart-pt` + `mtp-rtkit` retained, 3 buffers adopted, `Apple MTP keyboard` (`event6`), `multi-touch` (`event7`), `Force Click` (`event4`), `touch screen` (`event5`) | `0` MTP / `0` fatal |
| NixOS (`payload-nixos-minimal-50212948813-stage1b23`, `boot-ctxr-k114s.bin` `d9c4f863`) | `76677b9f-f668-410f-983c-6cd728797c09` | `1.0.0b21-gf05476d7` | `2026.07` (`4fbeba8c79ef`, unstamped `2b7cca5bb0c8` Nix build) | `mtpkbd ready` | `mtp-dart-pt` + `mtp-rtkit` retained, 3 buffers adopted, `Apple MTP keyboard` (`event6`), `multi-touch` (`event7`), `Force Click` (`event4`), `touch screen` (`event5`) | `0` MTP / `0` fatal |

*Note on NixOS version strings:* `nixos-aurora` (`cfac43b279d2`) builds the same `u-boot` `2b7cca5bb0c8` source (`Dec 17 2026 - 20:31:51 +0000`, `u-boot-nodtb.bin` SHA-256 `4fbeba8c79ef5215b79979227bc0c2ba1f59545b1ed2135daced530597d24d7d`) without a `.git` commit suffix in `PLAIN_VERSION`, so the U-Boot banner reports `U-Boot 2026.07 (Dec 17 2026 - 20:31:51 +0000) 2026.07-2-asahi` (`chosen/u-boot,version = 2026.07`) and Stage 2 reports `1.0.0b21-gf05476d7`.

## Representative same-boot U-Boot and Linux excerpts (`856d3829-be58-4c89-970d-1673c946b7a5`)

1. **U-Boot initialization (`/proc/device-tree/bootstage`):**
   `reset` -> `board_init_f` -> `dm_f` -> `board_init_r` -> `dm_r` -> **`mtpkbd ready`** -> `main_loop` -> `efi_install_fdt`.
2. **DMI and Linux MTP handoff (same boot):**
   - `DMI: Apple Inc. MacBook Pro (14-inch PROLED XDR, M5 Pro)/K114s, BIOS aura 1.0.0b21.3 / U-Boot 2026.07-aurora-src.20261217203151-g2b7`
   - `OF: reserved mem: ... nomap non-reusable mtp-dart-pt@...` (3 regions) and `mtp-rtkit@...` (3 regions)
   - `rtkit-helper 294600000.mtp: adopted the running RTKit session (3 retained buffers)`
   - `dockchannel-hid 294b30000.input: Interface keyboard is now ready`
   - `input: Apple MTP keyboard as /devices/platform/soc@200000000/294b14000.fifo/294b30000.input/0019:05AC:0361.0003/input/input8`
   - `apple 0019:05AC:0361.0003: input,hidraw2: HOST HID v7.10 Keyboard [Apple MTP keyboard] on 294b30000.input-2 (keyboard)`
   - `input: Apple MTP touch screen`, `Apple MTP multi-touch`, and `Apple MTP multi-touch Force Click` all live; `mtp_error_count = 0`, `kernel_fatal_count = 0`.
3. **Saved boot restore:**
   Returned cleanly to saved boot `546f9831-b815-4922-a109-141e3c941489` (`7.3.0+`, Stage 2 `dev-8785b07e4bf4`, saved `boot.bin` / `boot-ctxr.bin` `78f374d3` untouched, `Enforcing`, `0` failed units, `/boot/efi/aura-try` and `m1n1/adopttry.bin` removed).

## Scope and limits

- Initialization is proven from paired U-Boot (`mtpkbd ready`) and Linux (`Apple MTP keyboard`) logs on the same boot without an interactive keypress on these automated trials. `boot-kbd-internal` moves from `broken` to `partial` (keeping `u-boot#100`) pending one physical arrow/Enter selection in GRUB at `2b7cca5bb0c8`.
- USB boot keyboard (`boot-kbd-usb`) remains untested separately.
