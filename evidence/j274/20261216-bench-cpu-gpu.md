# J274 (Mac mini M1, T8103) — Geekbench 6.7.1 CPU & GPU Vulkan

- **Date:** 2026-12-16 21:45–21:55 UTC
- **Machine:** Apple Mac mini M1 (2020), `apple,j274` / `apple,t8103`, 8-core CPU, 8-core GPU (`Apple M1 (G13G B1)`)
- **Firmware:** System fw `27.2`
- **Bootloader:** Aura Stage 1 `1.0.0b20-gfaaeed17`, Stage 2 `1.0.0b21-g500e5111`
- **Kernel:** `7.3.0-10-aurora` (`linux-image-7.3.0-10-aurora 7.3.0-10`, default installed boot)
- **Userspace / Mesa:** Debian Testing (ARM64), `mesa-vulkan-drivers 26.3.0~devel.202612070125.73256d5c5e0-3` (`Borealis`, derived from Honeykrisp)
- **Power & idle preconditions:** Desktop AC, `power-profile: balanced` (highest desktop profile), quiet idle soak 90 s (`load average: 0.02, 0.05, 0.02`) before CPU run; 60 s thermal cooldown before GPU Vulkan run.

## Benchmark results

| Benchmark | Command / Device | Workloads | Exit | Result URL |
| --- | --- | --- | --- | --- |
| Geekbench 6.7.1 Preview CPU | `geekbench6 --cpu` (Apple M1, 8 cores) | 32/32 (16 SC + 16 MC) | `0` | https://browser.geekbench.com/v6/cpu/19606572 |
| Geekbench 6.7.1 Preview GPU Vulkan | `geekbench6 --gpu Vulkan` (`Apple M1 (G13G B1)`, Borealis) | 8/8 | `0` | https://browser.geekbench.com/v6/compute/7018884 |
| Geekbench 6.7.1 Preview GPU OpenCL | N/A | N/A | N/A | OpenCL (Rusticl) not installed (`/etc/OpenCL/vendors/` empty) |

## Post-run health

- `dmesg` line count unchanged across both runs (`895` -> `895`, `0` new kernel, GPU, MMU, or DART messages).
- `0` failed systemd units (`systemctl --failed`).
