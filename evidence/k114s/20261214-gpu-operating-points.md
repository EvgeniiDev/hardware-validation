# K114s GPU operating points on 27.2

[Linux 6120](https://github.com/aurora-silicon/linux/pull/6120) passed a guarded one-shot at [24ebf7be647b](https://github.com/aurora-silicon/linux/commit/24ebf7be647badbc2b936e044290b790ddd81a84). The [kernel build](https://github.com/aurora-silicon/cloud-build/actions/runs/49199152948) supplied its own matching device tree. Aura 048369eb64c8 and U-Boot were unchanged. The normal command line and drm/asahi driver remained in use.

All 14 GPU, 14 AFR and 14 CS rows matched the expected operating points. The driver reported 19 changed states. Crash logging was active before testing.

| Native readback with Mesa 3b7c4d81836c | Before sleep | After deep sleep |
|---|---|---|
| OpenGL ES | 4,096 pixels matched | 4,096 pixels matched |
| Borealis Vulkan | 65,536 bytes matched | 65,536 bytes matched |

Both checks matched the [saved 735485e6 results and earlier Mesa comparison](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/k114s/20261214-mesa-aurora-comparison.md). The PMU timer woke the machine after a 15-second sleep request. The kernel recorded deep suspend entry and exit. There were no GPU errors in the error-priority log. Separate display, input and wireless messages were present.

The trial files were removed. The original kernel, modules, saved entry and Stage 2 hashes matched after return. SELinux was enforcing, boot success was set, the next entry was empty and zero system units failed.

This run covers the default driver. Qualification of the opt-in drm/aurora driver and new CTS runs remain separate.
