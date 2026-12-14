# J316S native GL and Borealis comparison

The [installed graphics measurements](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j316s/20261214-edge-488bd033-gpu-ave.md) remain the reference for desktop defaults and clock coverage. This comparison ran two unprivileged process overlays on the same saved Fedora 45 EDGE boot on 14 December 2026.

- Kernel 488bd03352d9604fe7fc4d70fd19891f556ecb0a, Aura dev-0b0660152462, OS firmware 27.2.
- Apple M1 Pro (G13S C0), DRM `aurora` 1.0.0. Both APIs used the same render node and mapped the expected binaries from each archive.
- Same [Mesa revisions, case lists and readback method](../j700/20261214-mesa-aurora-comparison.md) as J700. Each native process started with a clean environment, selecting the overlay vendor, ICD, library and DRI paths.

| Mesa | GL pixels correct | Vulkan bytes correct | GL CTS | Vulkan CTS |
|---|---:|---:|---|---|
| [3b7c4d81836c](https://github.com/aurora-silicon/cloud-build/actions/runs/49173447414) | 4,096/4,096 | 65,536/65,536 | 127 pass, 1 warning | 458 pass, 38 unsupported |
| [92830932f301](https://github.com/aurora-silicon/cloud-build/actions/runs/49172980493) | 4,096/4,096 | 65,536/65,536 | 127 pass, 1 warning | 458 pass, 38 unsupported |

All 624 individual outcomes matched. Both arms reported a compatibility warning for `dEQP-GLES3.functional.rasterization.fbo.rbo_multisample_4.primitives.lines_wide`. No test failed, no new kernel entries or AVCs appeared, and the saved default stayed unchanged with zero failed units. Installed package discovery and the new kernel driver need separate qualification.
