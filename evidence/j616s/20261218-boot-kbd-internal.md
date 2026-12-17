# J616s internal boot keyboard initialization on firmware 27.2 (18 December 2026)

Paired single-boot initialization receipt for MacBook Pro 16-inch M4 Pro (`j616s`, T6040) on exact-head [aurora-silicon/u-boot#141](https://github.com/aurora-silicon/u-boot/pull/141#issuecomment-7818857355) (`461a9369ff78b19d3bb7623df3ea201bcb96ff18`, merged to `u-boot` `main` as `1f43cd77e1c9faf46593b1d6f52da8aa9c9e901c` with identical tree `d8e85e88`, and retained in `main` `2b7cca5bb0c8`).

## Boot identity and versions

| Field | Trial boot | Restored saved boot |
|---|---|---|
| Boot ID | `74c2a447-bd84-4169-b412-92d0446520aa` | `05465f90-e9f1-4b33-bc77-40874a1268b2` |
| OS firmware | `27.2` | `27.2` |
| Aura Stage 1 | `1.0.0b20-179-gb8c198bd` | `1.0.0b20-179-gb8c198bd` |
| Aura Stage 2 | `dev-8785b07e4bf4` (`m1n1/kbd141try.bin`, SHA-256 `bd19f7ca377f6428b3276b3d6e0e69226a1b6255414b3b0b4954c2c1cdbe0cd2`) | `dev-8785b07e4bf4` (`/boot/efi/m1n1/boot-ctxr.bin`, SHA-256 `a8729cf9c99b82f691a28d6b259abc8dfd7b0ab3b3ed28a0a88c4ab7934a4bb0`) |
| U-Boot | `2026.07-g461a9369ff78` (`u-boot-nodtb.bin` SHA-256 `80a1417cd497f3e18c2ba72de3f5bf8f8a8a86abfd2ea94c52f179092a28b974`) | `2026.07-g5c0d5fe1a222` |
| Kernel | `7.3.0+` (`07adaadd88ab`, `/boot/vmlinuz-7.3.0+` SHA-256 `8797f741980601da87e34906928d8f6816f9b9b08d17d0440057944b9ecdfd37`) | `7.3.0+` (`07adaadd88ab`) |
| SELinux / failed units | `Enforcing` / `0` | `Enforcing` / `0` |

## Same-boot U-Boot and Linux evidence (`74c2a447-bd84-4169-b412-92d0446520aa`)

1. **U-Boot initialization (`/proc/device-tree/bootstage`):**
   `reset` -> `board_init_f` -> `dm_f` -> `board_init_r` -> `dm_r` -> **`mtpkbd ready`** -> `main_loop` -> `efi_install_fdt`.
   DMI line verified in the persistent kernel journal for boot `74c2a447-bd84-4169-b412-92d0446520aa`:
   `DMI: Apple Inc. MacBook Pro (16-inch, M4 Pro)/J616s, BIOS aura dev-8785b07e4bf4 / U-Boot 2026.07-g461a9369ff78 07/01/2026`.
2. **Linux MTP handoff and keyboard registration (same boot `74c2a447`, persistent journal replay):**
   - `[0.596739] apple-dart 514800000.iommu: Retaining the live MTP bypass`
   - `[1.678017] rtkit-helper 514600000.mtp: adopted the running RTKit session (3 retained buffers)` (`[1.683239]` in live `dmesg`)
   - `[1.717009] dockchannel-hid 514b28000.input: Interface keyboard is now ready` (`[1.721536]` in live `dmesg`)
   - `[1.846033] input: Apple MTP keyboard as /devices/platform/514b14000.fifo/514b28000.input/0019:05AC:035A.0003/input/input5` (`/sys/class/input/input5/name:Apple MTP keyboard`)
   - `[1.872036] apple 0019:05AC:035A.0003: input,hidraw2: HOST HID v5.10 Keyboard [Apple MTP keyboard] on 514b28000.input-2 (keyboard)`
   - Zero DART faults, kernel `BUG:`/`Oops:`/`Call Trace` lines across the boot (`fault_count = 0`).
3. **Saved boot restore:**
   Restored saved boot `05465f90-e9f1-4b33-bc77-40874a1268b2` returned to `saved_entry=d00050d0adac442e80636d5a96d20cd4-7.3.0+`, `boot_success=1`, empty `next_entry`, saved `boot-ctxr.bin` SHA-256 `a8729cf9c99b82f691a28d6b259abc8dfd7b0ab3b3ed28a0a88c4ab7934a4bb0` unchanged, and `chosen/u-boot,version=2026.07-g5c0d5fe1a222`.

## Scope and limits

- Initialization is inferred from paired U-Boot (`mtpkbd ready`) and Linux (`Apple MTP keyboard`) logs on the same boot without a physical keypress on this trial (physical Limine menu input was separately confirmed on 2026-12-17 in `evidence/j616s/20261217-boot-kbd-limine.md`).
- Packaged distro U-Boot verification remains pending repin and beta roll.
- USB boot keyboard (`boot-kbd-usb`) remains untested (zero USB HID boot keyboards attached).
