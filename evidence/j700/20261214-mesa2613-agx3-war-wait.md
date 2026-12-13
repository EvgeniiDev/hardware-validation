# J700 (Apple A18 Pro, G17P B1) — Mesa PR #2613 AGX3 WAR late-reader select-wait retirement

- **PR / head:** `aurora-silicon/mesa#2613` (`caf5c77785f9f2630100fac5be58c3fe1d4a19d5`)
- **Overlay build:** `aurora-silicon/cloud-build` run `49133223038` (`mesa-overlay-caf5c77785f9-fc44-aarch64.tar.zst`)
- **Loaded driver:** Borealis (`libvulkan_asahi.so` SHA256 `4c214bb7e1884f5805a4b132815d273761ab1202c348625b006432501981956e`, `vulkaninfo` `git-caf5c77785`, `Vulkan 1.4.370`)
- **Host / Kernel:** J700 (`Apple A18 Pro`, `G17P B1`), `7.3.0-735485e60c8c-49092825627.1-aurora-edge`, `SELinux=Enforcing`, `failed_units=0`, `dmesg` GPU lines unchanged (`0 -> 0`)
- **Mode:** Saved-only silent `deqp-vk` (`MESA_SHADER_CACHE_DISABLE=true`, `VK_DRIVER_FILES` pinned to staged overlay ICD), zero reboots, zero installs

## Vulkan CTS results (`MESA_SHADER_CACHE_DISABLE=true`)

| Suite | Passed | Failed | Not Supported |
|---|---:|---:|---:|
| `dEQP-VK.api.smoke.*` | 8 | 0 | 0 |
| `dEQP-VK.compute.pipeline.basic.*` | 81 | 0 | 0 |
| `dEQP-VK.glsl.texture_functions.texture.sampler2d*` | 23 | 0 | 0 |
| `dEQP-VK.image.load_store.with_format.2d.r32*` | 18 | 0 | 0 |
| `dEQP-VK.subgroups.partitioned.framebuffer.subgroupmul_*` | 176 | 0 | 44 (`longVector`) |
| **Total** | **306** | **0** | **44** |
