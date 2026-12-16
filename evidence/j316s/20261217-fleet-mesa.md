# J316s Vulkan smoke on Mesa 93158233

At 18:30 UTC on 16 December 2026 (17 December in Sydney), the Apple M1 Pro (G13S C0) passed both offscreen Vulkan checks with [Mesa 93158233](https://github.com/aurora-silicon/mesa/commit/931582332502f268b993d647b4a91dbb6a63796b). A temporary driver under `/run` applied only to the benchmark processes. The [saved kernel](20261216-saved-07adaadd-mesa-gl-vk.md) was `07adaadd88ab` (7.3.0+) with Aura `dev-8785b07e4bf4`.

The [asahi workflow](https://github.com/aurora-silicon/mesa/actions/runs/49869193059) produced artifact 17031554238. The ZIP SHA-256 matched `a7ee554ece7261553ac49b709d0499c397fabc1fb1366101ca0044065f21e1d2`. The collector checked the embedded source commit and the relative ICD path. The Vulkan library SHA-256 matched `da4741a35ab0928cda039698a0d241206390449e80904d569789fdc54a863a6c`.

Each gpubench-vk test used queue depth 4, a 300 ms warmup and five 250 ms runs. Both exited zero.

| Test | Submits | Median µs per submit | Expected CRC | Observed CRC |
| --- | ---: | ---: | --- | --- |
| render.light, triangle | 5,028 | 252.2704 | dd691784 | dd691784 |
| compute.light | 21,316 | 58.548 | 9d44b46a | 9d44b46a |

The overlay was removed. Before and after the tests, the boot ID and hashes of the kernel, boot image and GRUB configuration matched. SELinux was enforcing with zero failed units. Both kernel journal checks found zero GPU faults, oopses or coprocessor crashes. All eight DRM connectors reported disconnected and disabled throughout the two snapshots.

This smoke test covers the saved system only. It provides no dedicated coverage of the [fragment discard change](https://github.com/aurora-silicon/mesa/pull/2889), new kernel, sleep or display. The [b21.3 release results](20261217-b21.3-hosted-e5ad5200-gpu-deep.md) remain the GPU cell evidence.
