# J413 · Borealis direct geometry-shader draw 32-bit overflow guard (`aurora-silicon/mesa#2666`)

- **Date:** 2026-12-14
- **Machine:** J413 (Apple M2, GPU `G14G B0`, AGX2)
- **Kernel:** `7.3.0-735485e60c8c-49092825627.1-aurora-edge` (`#1797154114`, Fedora 45, saved-only silent, zero reboots or package installs)
- **PR / Issue:** [aurora-silicon/mesa#2666](https://github.com/aurora-silicon/mesa/pull/2666) (Fixes [aurora-silicon/mesa#2665](https://github.com/aurora-silicon/mesa/issues/2665))
- **Candidate head:** `b5797a01c763c1c0e34defa93c78074f1a79bd8b` (native Fedora 45 aarch64 `clang 23.1.6` release `-Db_ndebug=true` overlay `libvulkan_asahi.so` SHA-256 `8f213254671cbb3fd81230dfdf255e8adcca0277b6dca81883f6f68d54369424`, driver string `Mesa 27.0.0-devel (git-b5797a01c7)`)
- **Baseline:** Stock installed Borealis (`Mesa 26.3.0-devel (git-e186063e44)`)
- **Workload:** Standalone Vulkan geometry-shader reproducer (`repro_2665`):
  1. `CONTROL_GS_DRAW`: normal valid direct dynamic-indexed GS draw (`vkCmdDraw(1, 1)`) into 64x64 RGBA8 render target with readback at `(32, 32)` expecting `(0, 255, 0, 255)`.
  2. `OVERFLOW_GS_COUNT_INDEX`: record-only `vkCmdDraw(0x40000004, 1)` on a dynamic-indexed point-out GS (`max_indices = 4`, no VS outputs; wraps count and index products in 32 bits).
  3. `OVERFLOW_VS_OUTPUT`: record-only `vkCmdDraw(0x10000004, 1)` on a static GS with 1 non-constant VS output (`gl_Position = vec4(float(gl_VertexIndex), ...)`; wraps `verts * 16` in 32 bits).
  4. `OVERFLOW_INPUT_PRIMS`: record-only `vkCmdDraw(0x40000004, 4)` (wraps `input_primitives` in 32 bits).

## Results

| Subtest | Stock (`git-e186063e44`) | PR `#2666` (`b5797a01c763`) | Verdict |
| --- | --- | --- | --- |
| `CONTROL_GS_DRAW` | `rgba=(0,255,0,255)` PASS | `rgba=(0,255,0,255)` PASS | PASS (no regression) |
| `OVERFLOW_GS_COUNT_INDEX` | `vkEndCommandBuffer = VK_SUCCESS (0)` (wrapped) | `vkEndCommandBuffer = VK_ERROR_OUT_OF_DEVICE_MEMORY (-2)` (`hk_cmd_draw.c:9194`) | PASS |
| `OVERFLOW_VS_OUTPUT` | `vkEndCommandBuffer = VK_SUCCESS (0)` (wrapped) | `vkEndCommandBuffer = VK_ERROR_OUT_OF_DEVICE_MEMORY (-2)` (`hk_cmd_draw.c:9059`) | PASS |
| `OVERFLOW_INPUT_PRIMS` | `vkEndCommandBuffer = VK_SUCCESS (0)` (wrapped) | `vkEndCommandBuffer = VK_ERROR_OUT_OF_DEVICE_MEMORY (-2)` (`hk_cmd_draw.c:9194`) | PASS |

- **Kernel log (`sudo dmesg`):** `1,838 -> 1,838` total lines, `0 -> 0` GPU fault/error/timeout lines.
- **Overall:** PASS (`b5797a01c763` on J413).
