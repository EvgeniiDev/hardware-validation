# J700 native GL and Borealis comparison

On 14 December 2026 the saved Fedora 45 EDGE installation on J700 ran two Mesa overlays in separate unprivileged processes during a single boot. The [installed graphics results](20261214-edge-735485e6-graphics.md) still describe the desktop default and full clock measurements.

The kernel was 735485e60c8cc28bd195ea846793cd54a53c916c with Aura dev-048369eb64c8 and OS firmware 27.2. The existing DRM driver reported `aurora` 1.0.0. GL and Vulkan both used the Apple A18 Pro (G17P B1) render node 226,128. This comparison leaves qualification of the opt-in `aurora-agx` 3.3 kernel driver and installed package discovery open.

| Fedora 45 ARM64 build | GL pixels correct | Vulkan bytes correct | GL CTS | Vulkan CTS |
|---|---:|---:|---|---|
| [3b7c4d81836c](https://github.com/aurora-silicon/cloud-build/actions/runs/49173447414) | 4,096/4,096 | 65,536/65,536 | 127 pass, 1 warning | 458 pass, 38 unsupported |
| [92830932f301](https://github.com/aurora-silicon/cloud-build/actions/runs/49172980493) | 4,096/4,096 | 65,536/65,536 | 127 pass, 1 warning | 458 pass, 38 unsupported |

Each probe matched the live Gallium and Vulkan library hashes to its archive and verified the embedded revision. GL read back a scissored two-colour image from a 64 by 64 framebuffer. Vulkan read back a buffer fill after a fence. The candidate loaded libvulkan_aurora.so.

The initial surfaceless GL CTS attempt inherited the installed Zink override and failed EGL initialization before executing cases. Both native runs then used clean child environments with the matching library, DRI, GBM, EGL vendor and Vulkan paths. The installed desktop configuration stayed unchanged.

All 624 case outcomes matched. The shared GL compatibility warning was for multisampled wide lines in `dEQP-GLES3.functional.rasterization.fbo.rbo_multisample_4.primitives.lines_wide`. No case failed. GL CTS used release e2724713 and Vulkan CTS used 3fd4ea31. These are short subsets. No kernel messages appeared during the measurements. The saved default and boot stayed unchanged with SELinux enforcing, no new AVCs, no pending boot entry and zero failed units.

## SHA256 receipts

| Input | SHA256 |
|---|---|
| Baseline archive | `523b6439a76fa42660aa8352172138c2959bcadea101b5d2e1911179e348fea1` |
| Candidate archive | `5b735c10d9390da318a97de894cda65b6a62fffac18fee182f77b666dddaac0c` |
| Candidate Gallium | `82f977f0e2e983fd89bd2e607d8614559e9bf71b09d6b86ca0c58c7bcbdb47e3` |
| Candidate Vulkan | `7d078fc770bb673b5427c6ac0120862a26171202429818b4e19f29cc2a06e47a` |
| GL list | `7c86956eb7cab392ea8ec78571ea4ce125be772d29271183fd14adcede6578f9` |
| Vulkan list | `433b917273b86a6ebb3bcf809060f70dade7b7517e095b300470df2421891a83` |
