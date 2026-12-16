# J615 Vulkan smoke on the saved system

At 14:36 UTC on 16 December 2026 (17 December in Sydney), the Apple M3 (G15G C0) completed both offscreen Vulkan checks with the [Mesa development build](https://github.com/aurora-silicon/mesa/actions/runs/49793772861/attempts/2). The saved kernel was `07adaadd88ab` (7.3.0+) with Aura `dev-8785b07e4bf4` and 27.2 firmware. This run used a temporary Vulkan driver for the benchmark process only. See the [installed driver tests](20261216-saved-gpu.md) and [separate Vulkan feature results](20261217-mesa-rt.md#mesa-development-branch).

The runtime came from artifact 17009850579, source `4b5e037d776d98b41b2331be42e153accd574857`. The test checked the archive and library hashes and selected the packaged `aurora_icd.aarch64.json` with its relative path to `libvulkan_aurora.so`. The library SHA-256 was `368684031a7314124e0740c324a47bb25b878e2d319f8faca4b47adfe022c1f6`.

Both gpubench-vk tests used queue depth 4, 300 ms warmup and five 250 ms runs. Each exited zero and returned the expected CRC.

| Test | Submits | Median µs per submit | CRC |
| --- | ---: | ---: | --- |
| render.light, triangle | 17,053 | 73.3353 | f8ba9b0a |
| compute.light | 32,183 | 38.844 | 6b6a16c2 |

Before and after the tests the kernel journal showed zero GPU faults, kernel oopses or coprocessor crashes. The boot ID, saved entry, kernel and Stage 2 hashes stayed unchanged. SELinux remained enforcing, no units failed, boot success was set and the next entry was empty. The display stayed off and the temporary files were removed. There was no sleep, reboot or EDGE trial.

## Mesa 182a0d4e on the saved system

At 15:33 UTC on 16 December, the same Apple M3 passed both checks again on a fresh saved boot with the same kernel and Aura hashes. The [new Mesa build](https://github.com/aurora-silicon/mesa/actions/runs/49827819956) was artifact 17015158672 at `182a0d4e62ac08047b22888fffb0ef5f054fd09e`. The archive SHA-256 was `396a47c22063c61e7daaedc47c2761fc7b06921f193dcca0191f9c3790366a4f` and the Borealis library SHA-256 was `a1d96881df4ccdf12f063b56caafc3843516a59bcce12e3074ff329e7f246afb`.

| Test | Submits | Median µs per submit | CRC matched |
| --- | ---: | ---: | --- |
| render.light, triangle | 17,071 | 73.2064 | 505e62e2 |
| compute.light | 32,134 | 38.9045 | 9c1312bd |

Both commands used the same parameters as above and exited zero. The before and after checks found zero GPU faults, kernel oopses or coprocessor crashes. The saved boot, entry, hashes, dark display, enforcing SELinux and zero failed units were unchanged. Boot success remained set and the next entry was empty. The temporary driver was removed. This test covered only the process-local driver. See the [separate 624-case comparison](20261217-signed-alarm.md) for the packaged drivers.

## Mesa b7768fc1 on the saved system

At 17:57 UTC on 16 December, the Apple M3 passed both offscreen checks on [Mesa b7768fc146d8](https://github.com/aurora-silicon/mesa/actions/runs/49863626677). Artifact 17031835570 came from `b7768fc146d8f781536d142358c583a74f965f87`. The archive SHA-256 was `5ebfbbbcfb3e4b9ebe13787acf1dd5a724f06cf551f9a73e3591c25c1c45eee5` and the Vulkan driver SHA-256 was `d56104a9885c263999173b80e4abe3e53b31a0aa95bee9aaef8dcec7a6e14a3b`.

| Test | Submits | Median µs per submit | CRC matched |
| --- | ---: | ---: | --- |
| render.light | 16,988 | 73.6377 | 73aec2ad |
| compute.light | 32,305 | 38.6937 | 871c24d8 |

Both commands exited zero at queue depth 4 with the same warmup and five runs per test. The saved boot ID, kernel and Stage 2 hashes stayed unchanged. SELinux was enforcing, boot success was set and the next entry was empty. Both checks found zero failed units, GPU faults, kernel oopses or coprocessor crashes. The panel and keyboard backlight remained off. The temporary driver was removed. This covers the process-local Vulkan driver on the saved Fedora 45 system only.
