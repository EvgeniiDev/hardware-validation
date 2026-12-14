# K114s · Borealis direct geometry-shader draw 32-bit overflow guard (`aurora-silicon/mesa#2666`)

- **Date:** 2026-12-14
- **Machine:** K114s (Apple M5 Pro, GPU `G17S B1`, Gen10)
- **Kernel:** `7.3.0-735485e60c8c-49092825627.1-aurora-edge` (`#1797154114`, Fedora 44, saved-only silent, zero reboots or package installs)
- **PR / Issue:** [aurora-silicon/mesa#2666](https://github.com/aurora-silicon/mesa/pull/2666) (Fixes [aurora-silicon/mesa#2665](https://github.com/aurora-silicon/mesa/issues/2665))
- **Candidate head:** `b5797a01c763c1c0e34defa93c78074f1a79bd8b` (Fedora 44 aarch64 `ghcr.io/aurora-silicon/mesa-ci:fedora44` `clang 22.1.8` release `-Db_ndebug=true` overlay `libvulkan_asahi.so` SHA-256 `24962fcc8f5300e6c860bc59584491ad1c828c93c088058a429d140bb89526d3`, driver string `Mesa 27.0.0-devel (git-b5797a01c7)`)
- **Baseline:** Stock installed Borealis (`Mesa 26.3.0-devel (git-e186063e44)`)
- **Workload:** Standalone Vulkan geometry-shader reproducer (`repro_2665`): valid direct dynamic-indexed GS draw + readback control and 3 record-only 32-bit overflow cases (`OVERFLOW_GS_COUNT_INDEX`, `OVERFLOW_VS_OUTPUT`, `OVERFLOW_INPUT_PRIMS`).

## Results

| Subtest | Stock (`git-e186063e44`) | PR `#2666` (`b5797a01c763`) | Verdict |
| --- | --- | --- | --- |
| `CONTROL_GS_DRAW` | `rgba=(0,255,0,255)` PASS | `rgba=(0,255,0,255)` PASS | PASS (no regression) |
| `OVERFLOW_GS_COUNT_INDEX` | `vkEndCommandBuffer = VK_SUCCESS (0)` (wrapped) | `vkEndCommandBuffer = VK_ERROR_OUT_OF_DEVICE_MEMORY (-2)` (`hk_cmd_draw.c:9194`) | PASS |
| `OVERFLOW_VS_OUTPUT` | `vkEndCommandBuffer = VK_SUCCESS (0)` (wrapped) | `vkEndCommandBuffer = VK_ERROR_OUT_OF_DEVICE_MEMORY (-2)` (`hk_cmd_draw.c:9059`) | PASS |
| `OVERFLOW_INPUT_PRIMS` | `vkEndCommandBuffer = VK_SUCCESS (0)` (wrapped) | `vkEndCommandBuffer = VK_ERROR_OUT_OF_DEVICE_MEMORY (-2)` (`hk_cmd_draw.c:9194`) | PASS |

- **Kernel log (`sudo dmesg`):** `1,577 -> 1,577` total lines, `0 -> 0` GPU fault/error/timeout lines.
- **Overall:** PASS (`b5797a01c763` on K114s Gen10).
