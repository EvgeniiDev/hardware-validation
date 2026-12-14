# J413 · Asahi Gen9/Gen10 lowered texel-buffer image atomic PBE blocksize guard — AGX2 regression control (`aurora-silicon/mesa#2667`)

- **Date:** 2026-12-14
- **Machine:** J413 (Apple M2, GPU `G14G B0`, AGX2)
- **Kernel:** `7.3.0-735485e60c8c-49092825627.1-aurora-edge` (`#1797154114`, Fedora 45, saved-only silent, zero reboots or package installs)
- **PR / Issue:** [aurora-silicon/mesa#2667](https://github.com/aurora-silicon/mesa/pull/2667) (Fixes [aurora-silicon/mesa#2664](https://github.com/aurora-silicon/mesa/issues/2664))
- **Candidate head:** `e9ad2bd9a828dfb20e5b02e15dd1d4ca77e4d980` (native Fedora 45 aarch64 `clang 23.1.6` release `-Db_ndebug=true` overlay `libvulkan_asahi.so` SHA-256 `77995ff090f7a17ecb793e9e3d269fb3924d61074851b90a4267b2546c947df2`, driver string `Mesa 27.0.0-devel (git-e9ad2bd9a8)`)
- **Baseline:** Stock installed Borealis (`Mesa 26.3.0-devel (git-e186063e44)`)
- **Workload:** AGX2 regression control with `repro_2664` (`lower_agx3_bindless_image_atomic()` is Gen9/Gen10-only; verifies matching `R32_UINT` storage texel buffer atomics and swaps remain unaffected on AGX2).

## Results

| Subtest | Stock (`git-e186063e44`) | PR `#2667` (`e9ad2bd9a828`) | Verdict |
| --- | --- | --- | --- |
| `CONTROL_R32_ADD` | `ret=0x0000100f`, `word15=0x0000110f` PASS | `ret=0x0000100f`, `word15=0x0000110f` PASS | PASS (bit-for-bit identical) |
| `CONTROL_R32_CAS` | `ret=0x0000100e`, `word14=0x0000200e` PASS | `ret=0x0000100e`, `word14=0x0000200e` PASS | PASS (bit-for-bit identical) |

- **Kernel log (`sudo dmesg`):** `1,838 -> 1,838` total lines, `0 -> 0` GPU fault/error/timeout lines.
- **Overall:** PASS (`e9ad2bd9a828` AGX2 regression control on J413).
