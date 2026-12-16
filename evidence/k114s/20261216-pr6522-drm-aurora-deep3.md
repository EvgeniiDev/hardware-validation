# K114s (M5 Pro 14, T6050): linux#6522 drm_aurora S2R, deep sleep x3

Date: 2026-12-16 18:09-18:20 AEDT. Owner MAC-K114S; each step cleared by HANDSON-DRIVER (HD-K114-1804..1819).

## Boot components
- Kernel: linux#6522 head `d91f445031d6` built with only `cutover_aurora.config` added (`# CONFIG_DRM_ASAHI is not set`, `CONFIG_DRM_AURORA=m`), cloud-build run 49720087774, release `7.3.0-aurora-6522`, raw vmlinuz `2fb2c14359668a1a`. Sole GPU module `drivers/gpu/drm/aurora/drm_aurora.ko`.
- Stage 2: one-shot candidate `68b49ae3f8ca` = live K114s image (aura `dev-8785b07e4bf4`, U-Boot `2026.07-g5c0d5fe1a222`, byte-identical) with only `t6050-k114s.dtb` (`ff3fbef18993`) from the kit. Firmware 27.2. Saved kernel cmdline.

## Results (trial boot `213195d2`)
- Render driver: card0 `drm_aurora` on `2300000000.gpu`, "Apple G17S (M5 Pro) ready (tier=3, hal=300, firmware profile 27.2.0)".
- Deep x3 via `rtcwake -d rtc1 -m mem -s 30`, at least 60 s apart, mem_sleep `deep`: suspend_stats 0/0 -> 3/0; every cycle logged `PM: suspend entry (deep)` and `PM: suspend exit`, and drm_aurora logged `Stage A S2R warm restart gen=N complete (resumes=N)` for N = 1, 2, 3.
- After each wake: 0 drm_aurora fault/timeout/reset lines, GPU runtime status active, 0 DCP `co-processor has crashed`, 0 `warm restart failed`, eDP-1 (26 modes) and DP-2 dock monitor (12 modes) enabled with DPMS On, 0 failed units.
- Limitation: kernel wake proof only, no GPU workload credit. The installed Mesa has no drm_aurora support (`gpubench-vk`: no Vulkan devices; gnome-shell: `egl: failed to create dri2 screen`; drm-aurora debugfs `ctx_fresh=0`).

## Return
Saved 7.3.0+ (linux 07adaadd), boot `1c67daa8`; Stage 2 `78f374d3`, initramfs and vmlinuz hashes unchanged, next_entry empty, Enforcing, 0 failed; trial files removed.

Not tainted: our own logs and counters.
