# J813 (MacBook Air 13" M5, T8142) — Geekbench 6.7.1 CPU & GPU Vulkan

- **Date:** 2026-12-16 22:01–22:08 UTC
- **Machine:** Apple MacBook Air 13" M5, `apple,j813` / `apple,t8142`, 10-core CPU, GPU `Apple M5 (G17G C0)`
- **Firmware:** System fw `27.2`
- **Bootloader:** Aura Stage 1 `1.0.0b20-gfaaeed17`, Stage 2 `1.0.0b21.3-ga50b4a4c`
- **Kernel:** `7.3.0-10-aurora` (`linux-image-7.3.0-10-aurora 7.3.0-10`, default installed boot)
- **Userspace / Mesa:** Debian Testing (ARM64), `mesa-vulkan-drivers 26.3.0~devel.202612070125.73256d5c5e0-3` (`Borealis`, derived from Honeykrisp)
- **Power & idle preconditions:** AC power online (`macsmc-ac/online=1`), battery `100% Full`, `power-profile: performance` (restored to `balanced` after run), quiet idle soak 90 s (`load average: 0.02, 0.01, 0.00`) before CPU run; 60 s thermal cooldown before GPU Vulkan run.

## Benchmark results

| Benchmark | Command / Device | Workloads | Exit | Result URL |
| --- | --- | --- | --- | --- |
| Geekbench 6.7.1 Preview CPU | `geekbench6 --cpu` (Apple M5, 10 cores) | 32/32 (16 SC + 16 MC) | `0` | https://browser.geekbench.com/v6/cpu/19606614 |
| Geekbench 6.7.1 Preview GPU Vulkan | `VK_DRIVER_FILES=/usr/share/vulkan/icd.d/asahi_icd.json geekbench6 --gpu Vulkan` (`Apple M5 (G17G C0)`, Borealis) | 8/8 | `0` | https://browser.geekbench.com/v6/compute/7018898 |
| Geekbench 6.7.1 Preview GPU OpenCL | N/A | N/A | N/A | OpenCL (Rusticl) not installed (`/etc/OpenCL/vendors/` empty) |

## Post-run health

- `dmesg` line count unchanged across both runs (`1824` -> `1824`, `0` new kernel, GPU, MMU, or DART messages).
- `0` failed systemd units (`systemctl --failed`).
