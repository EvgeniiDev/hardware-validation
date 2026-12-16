# J313 (MacBook Air 13" M1, T8103) — Geekbench 6.7.1 CPU & GPU Vulkan

- **Date:** 2026-12-16 20:15–20:24 UTC (2026-12-17 local)
- **Machine:** Apple MacBook Air 13" M1 (2020), `apple,j313` / `apple,t8103`, 16 GiB RAM, 8-core CPU (4x Icestorm 600–2064 MHz + 4x Firestorm 600–3204 MHz), 7-core GPU (`Apple M1 (G13G B1)`, 7 active cores of 8)
- **Firmware:** System fw `27.2` (`mBoot-20457.41.3`), OS fw `13.5` stub (`iBoot-8422.141.2`)
- **Bootloader:** Aura Stage 2 `1.0.0b21-g7cbf02da` / U-Boot `2026.07-g84382f65f672-dirty` (Stage 1 `v1.6.1-dirty`)
- **Kernel:** `7.3.0-18-1-ARCH` (`linux-aurora 7.3.0.aurora18-1`, `omacom/linux-aurora` `18caeca80831`, synced to `aurora-silicon/linux` `main` `1ade2939537b`), default installed boot
- **Userspace / Mesa:** Omarchy Linux (Arch ARM64), `mesa-aurora` and `vulkan-aurora` `1:27.0.0_devel.20261215.243611.3373905f2dc-1` (`libvulkan_aurora.so`)
- **Power & idle preconditions:** AC power online (`macsmc-ac/online=1`), battery `Full` (`100%`), `power-profile: performance`, idle desktop (`load average: 0.02, 0.08, 0.08` after 120 s quiet idle soak before CPU run; 60 s thermal cooldown before GPU Vulkan run)

## Benchmark results

| Benchmark | Command / Device | Workloads | Exit | Result URL |
| --- | --- | --- | --- | --- |
| Geekbench 6.7.1 Preview CPU | `geekbench6` (Apple M1, 8 cores) | 32/32 (16 SC + 16 MC) | `0` | https://browser.geekbench.com/v6/cpu/19606353 |
| Geekbench 6.7.1 Preview GPU Vulkan | `geekbench6 --gpu Vulkan` (`Apple M1 (G13G B1)`, `vulkan-aurora`) | 8/8 | `0` | https://browser.geekbench.com/v6/compute/7018819 |
| Geekbench 6.7.1 Preview GPU OpenCL | N/A | N/A | N/A | OpenCL (Rusticl) not packaged in Omarchy `mesa-aurora` |

## Notes & post-run health

- Direct HTTP fetches of `browser.geekbench.com` returned HTTP 403; completion and uploaded public result URLs are recorded without inferred scores.
- Post-run state: AC online (`100% Full`), `0` failed systemd units, `0` new kernel, GPU, MMU, or DART messages in `dmesg` across both benchmark runs.
