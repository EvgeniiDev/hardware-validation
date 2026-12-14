# J616s · Asahi Gen9/Gen10 lowered texel-buffer image atomic PBE blocksize guard (`aurora-silicon/mesa#2667`)

- **Date:** 2026-12-14
- **Machine:** J616s (Apple M4 Pro, GPU `G16S B1`, Gen9)
- **Kernel:** `7.3.0-735485e60c8c-49092825627.1-aurora-edge` (`#1797154114`, Fedora 45, saved-only silent, zero reboots or package installs)
- **PR / Issue:** [aurora-silicon/mesa#2667](https://github.com/aurora-silicon/mesa/pull/2667) (Fixes [aurora-silicon/mesa#2664](https://github.com/aurora-silicon/mesa/issues/2664))
- **Candidate head:** `e9ad2bd9a828dfb20e5b02e15dd1d4ca77e4d980` (native Fedora 45 aarch64 `clang 23.1.6` release `-Db_ndebug=true` overlay `libvulkan_asahi.so` SHA-256 `77995ff090f7a17ecb793e9e3d269fb3924d61074851b90a4267b2546c947df2`, driver string `Mesa 27.0.0-devel (git-e9ad2bd9a8)`)
- **Baseline:** Stock installed Borealis (`Mesa 26.3.0-devel (git-07d1abe6e6)`)
- **Workload:** Standalone Vulkan compute reproducer (`repro_2664`): matching `R32_UINT` add/CAS control + narrow `R8_UINT` add and `R16_UINT` CAS canary guards at byte offset 60.

## Results

| Subtest | Stock (`git-07d1abe6e6`) | PR `#2667` (`e9ad2bd9a828`) | Verdict |
| --- | --- | --- | --- |
| `CONTROL_R32_ADD` | `ret=0x0000100f`, `word15=0x0000110f` PASS | `ret=0x0000100f`, `word15=0x0000110f` PASS | PASS (no regression) |
| `CONTROL_R32_CAS` | `ret=0x0000100e`, `word14=0x0000200e` PASS | `ret=0x0000100e`, `word14=0x0000200e` PASS | PASS (no regression) |
| `GUARD_R8_ADD` | `ret=0xcafe000f`, `canary15=0xcafe010f` (corrupted) | `ret=0x00000000`, `canary15=0xcafe000f` (untouched) | PASS |
| `GUARD_R16_CAS` | `ret=0xcafe000f`, `canary15=0xbad00001` (corrupted) | `ret=0x00000000`, `canary15=0xcafe000f` (untouched) | PASS |

- **Kernel log (`sudo dmesg`):** `1,643 -> 1,643` total lines, `0 -> 0` GPU fault/error/timeout lines.
- **Overall:** PASS (`e9ad2bd9a828` on J616s).
