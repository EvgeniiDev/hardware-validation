# Fleet Hardware Validation: GX-ROWS #555 & Mesa Borealis Batch (2026-12-15)

- **#555** `aurora-silicon/fedora-aurora#799` (`3581600b3060`, refreshed): 2-family native `aarch64` zero-reboot PASS on `K114s` + `J413`, `126/126`, `DMESG_DELTA=0`. Evidence: https://github.com/aurora-silicon/fedora-aurora/pull/799#issuecomment-7713862345
- **mesa#2765** (`9d43a66ed9cc`): 2-family native Borealis build (`J616s`, `sha256:ae43877ce8e9`) + `--suite asahi` 317 PASS + 496-case Vulkan CTS A/B PASS (`J615` `458/496`, 0 reg). Evidence: https://github.com/aurora-silicon/mesa/pull/2765#issuecomment-7713900879
- **mesa#2755** (`a31b811b82f1`): 2-family native Borealis build (`J700`, `sha256:3c6a52a9fab4`) + `--suite asahi` 317 PASS + 496-case Vulkan CTS A/B PASS (`J473` `458/496`, 0 reg). Evidence: https://github.com/aurora-silicon/mesa/pull/2755#issuecomment-7713961906
- **mesa#2764** (`4b2cad702aa2`): 2-family native Borealis build (`J616s`, `sha256:9806ffb4050f`) + `--suite asahi` 317 PASS + 496-case Vulkan CTS A/B PASS (`J615` `458/496`, 0 reg). Evidence: https://github.com/aurora-silicon/mesa/pull/2764#issuecomment-7713969210
- **mesa#2727** (`c1bc4bf34ef0`): 2-family native Borealis build (`J700`, `sha256:206d133c01f1`) + `--suite asahi` 317 PASS + 496-case Vulkan CTS A/B PASS (`J473` `458/496`, 0 reg). Evidence: https://github.com/aurora-silicon/mesa/pull/2727#issuecomment-7714087928
