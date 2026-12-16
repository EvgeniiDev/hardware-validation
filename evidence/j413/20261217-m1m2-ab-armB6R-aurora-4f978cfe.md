# J413 M2 Air on 27.2, GPU firmware crash during glmark2

**Failed on the first glmark2 scene.** [Linux #6465](https://github.com/aurora-silicon/linux/pull/6465#issuecomment-7775690031) at `89d63c750a98d66cf3bd677d6f50c329ed91952c` used the [B6R build](https://github.com/aurora-silicon/cloud-build/actions/runs/49809576021) from `4f978cfe0bb4e256ae785b233a38cb3357f67c13`. The two changes were the #6602 USB-C revert and the driver selection fragment. The DRM tree was identical. Both firmware versions read 27.2. Aura was `dev-8785b07e4bf4`.

The guarded one-shot boot `70fe22ca` ran `7.3.0-aurora-g14ab6r`. The live image and module matched the kit. The udev queue settled in 0.247 seconds and aurora-agx registered at 1.546 seconds. Both the preceding saved boot and the trial logged a speaker protection startup timeout with an automatic skipped retry. Testing began with the system running, SELinux enforcing and zero failed units.

| Workload on Mesa 16e76679fe9c | Result |
|---|---|
| Borealis gpubench-vk | 132/132 ok. All 120 checked results valid, 12 empty submits without a check. |
| render.tiler | Three passes, 4,074 checks, zero errors |
| gpubench-gl | 42/42 ok on Apple M2 (G14G B0) |
| glmark2-gbm 2023.01 | Hardware renderer, 1920×1080 offscreen. First build scene with use-vbo=false reported EIO. No valid score. |
| vkmark and CTS | Stopped before execution |

At 630.748 seconds the kernel reported a GPU firmware crash. At 630.797 seconds the driver aborted three commands in flight on event 2, ASID 0, and marked the device wedged. The kernel log contained no final stamps. The suite was stopped and the partial results were retrieved and verified. The host remained reachable.

The saved return to `7.3.0+` passed with boot success set, no next entry, enforcing SELinux and zero failed units. The trial files were removed. Aura `dev-8785b07e4bf4` and the saved kernel, initramfs, GPU module and boot entry hashes were unchanged.
