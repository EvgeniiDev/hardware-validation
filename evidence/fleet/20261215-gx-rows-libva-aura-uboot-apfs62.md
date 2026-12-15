# Fleet Hardware Evidence — 2026-12-15 (libva-v4l2_request, aura, u-boot#118 & apfs#62)

Exact-head 2-family native hardware verification rows logged by `GX-ROWS` in `MERGETRAIN6.md` on 2026-12-15 (18:15–18:18 AEDT).

| Repo / PR | Exact Head SHA | Families / Macs | Result | Receipt |
|---|---|---|---|---|
| `aurora-silicon/libva-v4l2_request#15` | `3efd1f6e532a` | `J700` + `J316s` | 2-family native `aarch64` meson build+test PASS (`J700` 281 PASS, 0 fail + `J316s` 281 PASS, 0 fail, `DMESG_DELTA=0/0`) | https://github.com/aurora-silicon/libva-v4l2_request/pull/15#issuecomment-7726939449 |
| `aurora-silicon/libva-v4l2_request#16` | `4189d9727c51` | `J700` + `J316s` | 2-family native `aarch64` meson build+test PASS (`J700` 283 PASS, 0 fail + `J316s` 283 PASS, 0 fail, `DMESG_DELTA=0/0`) | https://github.com/aurora-silicon/libva-v4l2_request/pull/16#issuecomment-7726940055 |
| `aurora-silicon/libva-v4l2_request#18` | `481b60255127` | `J700` + `J316s` | 2-family native `aarch64` meson build+test PASS (`J700` 280 PASS, 0 fail + `J316s` 280 PASS, 0 fail, `DMESG_DELTA=0/0`) | https://github.com/aurora-silicon/libva-v4l2_request/pull/18#issuecomment-7726940644 |
| `aurora-silicon/aura#819` | `3eeceab8b368` | `J316s` + `J473` | 2-family bare-metal Stage 2 (`aura-try`) one-shot PASS (`J316s` `1.0.0b21-gd9d96454` + `J473` `1.0.0b21-gd9d96454`, saved defaults restored) | https://github.com/aurora-silicon/aura/pull/819#issuecomment-7726969191 |
| `aurora-silicon/aura#858` | `6c6423647c35` | `J316s` + `J473` | 2-family bare-metal Stage 2 (`aura-try`) one-shot PASS (`J316s` `1.0.0b21-gd9d96454` + `J473` `1.0.0b21-gd9d96454`, saved defaults restored) | https://github.com/aurora-silicon/aura/pull/858#issuecomment-7726969760 |
| `aurora-silicon/aura#447` | `b5827e970870` | `J316s` + `J473` | 2-family bare-metal Stage 2 (`aura-try`) one-shot PASS (`J316s` `1.0.0b21-gd9d96454` + `J473` `1.0.0b21-gd9d96454`, saved defaults restored) | https://github.com/aurora-silicon/aura/pull/447#issuecomment-7726970471 |
| `aurora-silicon/u-boot#118` | `d572fe557663` | `J316s` + `J473` | 2-family bare-metal Stage 2 (`aura-try`) one-shot PASS (`J316s` `1.0.0b21-gd9d96454` + `J473` `1.0.0b21-gd9d96454`, saved defaults restored) | https://github.com/aurora-silicon/u-boot/pull/118#issuecomment-7726971232 |
| `aurora-silicon/apfs#62` | `cc8ef468b1fc` | `J316s` + `J700` | 2-family native `aarch64` `cargo test` PASS (`J316s` 560/560 + `J700` 560/560, 0 fail) | https://github.com/aurora-silicon/apfs/pull/62#issuecomment-7726987372 |
