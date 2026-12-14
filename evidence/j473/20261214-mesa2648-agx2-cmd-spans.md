# J473 · Borealis AGX2 command and stream slab spans (`aurora-silicon/mesa#2648`)

- **Date:** 2026-12-14
- **Machine:** J473 (`apple,j473 apple,t8112 apple,arm-platform`, Apple M2, GPU `G14G B0`, AGX2)
- **Kernel:** `7.3.0-735485e60c8c-49092825627.1-aurora-edge` (`#1797154114`, Fedora 45, SELinux `Enforcing`, saved-only silent, zero reboots or package installs)
- **PR / Issue:** [aurora-silicon/mesa#2648](https://github.com/aurora-silicon/mesa/pull/2648) (Fixes [aurora-silicon/mesa#2647](https://github.com/aurora-silicon/mesa/issues/2647))
- **Candidate head:** `1a0cfaab237b1ebb9af966758b57c58062609ea4` (`overlay-build.yml` run `49180772694`, `mesa-overlay-1a0cfaab237b-fc45-aarch64.tar.zst` SHA256 `59acd5a763c23615984843a4ca0991647d283e26296644f849d41ef7d6b8741a`, `usr/lib64/libvulkan_asahi.so` SHA256 `715469d71b653c7b9c33a23f4f2998eae906a9272cbdabe6f18e053edc835505`)
- **Baseline:** Stock installed Borealis (`Mesa 26.3.0-devel (git-e186063e44)`)
- **Workload:** Standalone Vulkan reproducer (`repro_2647`, 4 command pools × 256 live primary command buffers = 1,024 live recordings, measuring `/proc/self/maps` `/dev/dri/renderD*` total mappings, exact 128 KiB (`HK_CMD_BO_SIZE`) BO mappings, total mapped KiB, and 64×64 RGBA8 render-pass pixel readback at `(32,32)` expected `(32,191,96,255)`).

## Results

| Workload | Stock (`git-e186063e44`) | PR `#2648` (`git-1a0cfaab23`) | Change |
| --- | --- | --- | --- |
| **1,024 CBs × 1 pass × 1 draw** | `delta_total=+2,051`, `delta_128k=+2,049`, `+262,400 KiB` (`256.25 MiB`), pixel PASS | `delta_total=+36`, `delta_128k=+2`, `+106,368 KiB` (`103.88 MiB`), pixel PASS | 128 KiB BOs `-99.90%` (`1,025×` fewer), total mappings `57×` fewer, pinned RAM `2.47×` smaller |
| **1,024 CBs × 4 passes × 1 draw** | `delta_total=+5,123`, `delta_128k=+5,121`, `+655,616 KiB` (`640.25 MiB`), pixel PASS | `delta_total=+37`, `delta_128k=+3`, `+106,496 KiB` (`104.00 MiB`), pixel PASS | 128 KiB BOs `-99.94%` (`1,707×` fewer), total mappings `138×` fewer, pinned RAM `6.16×` smaller |
| **16 CBs × 1 pass × 500 draws (`VDM_STREAM_LINK` overflow)** | `delta_total=+35`, `delta_128k=+33`, `+4,352 KiB`, pixel PASS | `delta_total=+24`, `delta_128k=+18`, `+4,480 KiB`, pixel PASS | Live AGX2 16 KiB -> 64 KiB `VDM_STREAM_LINK` PASS |
| **4 CBs × 1 pass × 2,000 draws (multi-chunk `VDM_STREAM_LINK`)** | — | `delta_total=+9`, `delta_128k=+6`, `+1,152 KiB`, pixel PASS | Multi-chunk AGX2 `VDM_STREAM_LINK` PASS |

- **Kernel log (`sudo dmesg`):** `1,407 -> 1,407` total lines, `0 -> 0` GPU fault/error/timeout lines across 4-pass and 2,000-draw overlay runs.
- **Intermediate commit 1 check (`40fa18916283dc`, WC MAIN/USC spans before `uploader.streams` + 16 KiB AGX2 root):** 1-pass/CB dropped `delta_128k` `+2,049 -> +1,026` and `+262,400 -> +151,680 KiB` (USC sub-allocated while MAIN still fell back on 64 KiB roots), confirming commit 2 (`1a0cfaab237b`) closes the remaining half.
