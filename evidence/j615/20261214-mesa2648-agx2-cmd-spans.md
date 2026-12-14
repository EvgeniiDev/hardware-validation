# J615 · Borealis AGX2 command and stream slab spans regression control (`aurora-silicon/mesa#2648`)

- **Date:** 2026-12-14
- **Machine:** J615 (`apple,j615 apple,t8122 apple,arm-platform`, Apple M3, GPU `G15G C0`, AGX3B)
- **Kernel:** `7.3.0-735485e60c8c-49092825627.1-aurora-edge` (`#1797154114`, Fedora 45, SELinux `Enforcing`, saved-only silent, zero reboots or package installs)
- **PR / Issue:** [aurora-silicon/mesa#2648](https://github.com/aurora-silicon/mesa/pull/2648) (Fixes [aurora-silicon/mesa#2647](https://github.com/aurora-silicon/mesa/issues/2647))
- **Candidate head:** `1a0cfaab237b1ebb9af966758b57c58062609ea4` (`overlay-build.yml` run `49180772694`, `mesa-overlay-1a0cfaab237b-fc45-aarch64.tar.zst` SHA256 `59acd5a763c23615984843a4ca0991647d283e26296644f849d41ef7d6b8741a`, `usr/lib64/libvulkan_asahi.so` SHA256 `715469d71b653c7b9c33a23f4f2998eae906a9272cbdabe6f18e053edc835505`)
- **Baseline:** Stock installed Borealis (`Mesa 26.3.0-devel (git-e186063e44)`)
- **Workload:** Same `repro_2647` Vulkan suite (1-pass, 4-pass, and 500-draw modes, 64×64 RGBA8 readback at `(32,32)` expected `(32,191,96,255)`).

## Results

| Workload | Stock (`git-e186063e44`) | PR `#2648` (`git-1a0cfaab23`) | Change |
| --- | --- | --- | --- |
| **1,024 CBs × 1 pass × 1 draw** | `delta_total=+52`, `delta_128k=+5`, `+134,912 KiB`, pixel PASS | `delta_total=+52`, `delta_128k=+5`, `+134,912 KiB`, pixel PASS | Bit-for-bit identical |
| **1,024 CBs × 4 passes × 1 draw** | `delta_total=+1,075`, `delta_128k=+1,028`, `+265,856 KiB`, pixel PASS | `delta_total=+1,075`, `delta_128k=+1,028`, `+265,856 KiB`, pixel PASS | Bit-for-bit identical |
| **16 CBs × 1 pass × 500 draws** | `delta_total=+12`, `delta_128k=+5`, `+3,072 KiB`, pixel PASS | `delta_total=+12`, `delta_128k=+5`, `+3,072 KiB`, pixel PASS | Bit-for-bit identical |

- **Kernel log (`dmesg`):** `0 -> 0` GPU fault/error/timeout lines. No AGX3B regression.
