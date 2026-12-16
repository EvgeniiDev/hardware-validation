# J615 Vulkan smoke on the saved system

At 14:36 UTC on 16 December 2026 (17 December in Sydney), the Apple M3 (G15G C0) completed both offscreen Vulkan checks with the [Mesa development build](https://github.com/aurora-silicon/mesa/actions/runs/49793772861/attempts/2). The saved kernel was `07adaadd88ab` (7.3.0+) with Aura `dev-8785b07e4bf4` and 27.2 firmware. This run used a temporary Vulkan driver for the benchmark process only. See the [installed driver tests](20261216-saved-gpu.md) and [separate Vulkan feature results](20261217-mesa-rt.md#mesa-development-branch).

The runtime came from artifact 17009850579, source `4b5e037d776d98b41b2331be42e153accd574857`. The test checked the archive and library hashes and selected the packaged `aurora_icd.aarch64.json` with its relative path to `libvulkan_aurora.so`. The library SHA-256 was `368684031a7314124e0740c324a47bb25b878e2d319f8faca4b47adfe022c1f6`.

Both gpubench-vk tests used queue depth 4, 300 ms warmup and five 250 ms runs. Each exited zero and returned the expected CRC.

| Test | Submits | Median µs per submit | CRC |
| --- | ---: | ---: | --- |
| render.light, triangle | 17,053 | 73.3353 | f8ba9b0a |
| compute.light | 32,183 | 38.844 | 6b6a16c2 |

Before and after the tests the kernel journal showed zero GPU faults, kernel oopses or coprocessor crashes. The boot ID, saved entry, kernel and Stage 2 hashes stayed unchanged. SELinux remained enforcing, no units failed, boot success was set and the next entry was empty. The display stayed off and the temporary files were removed. There was no sleep, reboot or EDGE trial.
