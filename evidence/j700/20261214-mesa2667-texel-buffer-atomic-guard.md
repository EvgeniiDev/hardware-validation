# J700 · Asahi Gen9/Gen10 lowered texel-buffer image atomic PBE blocksize guard (`aurora-silicon/mesa#2667`)

- **Date:** 2026-12-14
- **Machine:** J700 (Apple A18 Pro, GPU `G17P B1`, Gen9)
- **Kernel:** `7.3.0-735485e60c8c-49092825627.1-aurora-edge` (`#1797154114`, Fedora 45, saved-only silent, zero reboots or package installs)
- **PR / Issue:** [aurora-silicon/mesa#2667](https://github.com/aurora-silicon/mesa/pull/2667) (Fixes [aurora-silicon/mesa#2664](https://github.com/aurora-silicon/mesa/issues/2664))
- **Candidate head:** `e9ad2bd9a828dfb20e5b02e15dd1d4ca77e4d980` (native Fedora 45 aarch64 `clang 23.1.6` release `-Db_ndebug=true` overlay `libvulkan_asahi.so` SHA-256 `77995ff090f7a17ecb793e9e3d269fb3924d61074851b90a4267b2546c947df2`, driver string `Mesa 27.0.0-devel (git-e9ad2bd9a8)`)
- **Baseline:** Stock installed Borealis (`Mesa 26.3.0-devel (git-e186063e44)`)
- **Workload:** Standalone Vulkan compute reproducer (`repro_2664`) with a 4,096-byte `STORAGE_TEXEL_BUFFER` containing an in-buffer canary at word 15 (byte offset 60 = `0xcafe000f`):
  1. `CONTROL_R32_ADD` & `CONTROL_R32_CAS`: 32-bit `imageAtomicAdd` and `imageAtomicCompSwap` on a matching `VK_FORMAT_R32_UINT` (64 B = 16 texels) view.
  2. `GUARD_R8_ADD`: 32-bit `imageAtomicAdd` at `coord = 15` on a narrow `VK_FORMAT_R8_UINT` (16 B = 16 texels) view (byte offset 60 is 44 bytes past view end).
  3. `GUARD_R16_CAS`: 32-bit `imageAtomicCompSwap` at `coord = 15` on a narrow `VK_FORMAT_R16_UINT` (32 B = 16 texels) view (byte offset 60 is 28 bytes past view end).

## Results

| Subtest | Stock (`git-e186063e44`) | PR `#2667` (`e9ad2bd9a828`) | Verdict |
| --- | --- | --- | --- |
| `CONTROL_R32_ADD` | `ret=0x0000100f`, `word15=0x0000110f` PASS | `ret=0x0000100f`, `word15=0x0000110f` PASS | PASS (no regression) |
| `CONTROL_R32_CAS` | `ret=0x0000100e`, `word14=0x0000200e` PASS | `ret=0x0000100e`, `word14=0x0000200e` PASS | PASS (no regression) |
| `GUARD_R8_ADD` | `ret=0xcafe000f`, `canary15=0xcafe010f` (corrupted) | `ret=0x00000000`, `canary15=0xcafe000f` (untouched) | PASS |
| `GUARD_R16_CAS` | `ret=0xcafe000f`, `canary15=0xbad00001` (corrupted) | `ret=0x00000000`, `canary15=0xcafe000f` (untouched) | PASS |

- **Kernel log (`sudo dmesg`):** `1,294 -> 1,294` total lines, `1 -> 1` GPU lines (delta `0`).
- **Overall:** PASS (`e9ad2bd9a828` on J700).
