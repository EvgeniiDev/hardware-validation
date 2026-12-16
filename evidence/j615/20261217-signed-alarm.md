# J615 graphics on the signed ALARM Testing drivers

On the same M3 Air 15 boot, the [signed ALARM Testing 20261216.7](https://github.com/aurora-silicon/alarm-aurora/releases/tag/testing-20261216.7) libraries passed **80 Vulkan cases** that the installed Fedora 45 driver reported as unsupported. No passing case regressed. All 128 OpenGL ES outcomes matched. [View the 624 named results](20261217-signed-alarm.csv).

| Offscreen test | Installed Fedora 45 e186063e44 | ALARM 64e8a270a7 |
| --- | --- | --- |
| OpenGL ES, 128 | 127 pass, 1 compatibility warning | 127 pass, same warning |
| Vulkan, 496 | 378 pass, 118 unsupported | 458 pass, 38 unsupported |
| Pixel and buffer readback | 4,096 pixels and 65,536 bytes verified | 4,096 pixels and 65,536 bytes verified |

The original equality check returned 1 because it expects every case to be identical. A separate comparison verified all four test log hashes, parsed each XML result and required one outcome per listed case. Exactly 80 changed, all in `dEQP-VK.spirv_assembly.constant_data`. The installed driver reported `VK_KHR_shader_constant_data` unsupported on each. The shared GL warning was `dEQP-GLES3.functional.rasterization.fbo.rbo_multisample_4.primitives.lines_wide`. No test failed. The signed driver results also matched the earlier 15 December J615 comparison case for case.

## Reproduction and scope

At 15:27 UTC on 16 December (17 December in Sydney), the saved 27.2 system was running kernel `07adaadd88ab` (7.3.0+, digest `8797f7419806`) and Aura `dev-8785b07e4bf4` (Stage 2 digest `35147ed8e0be`). Used a surfaceless EGL pbuffer and the Vulkan CTS on Apple M3 (G15G C0). Both clients confirmed the mapped driver files and read back the output. The Vulkan render device was 226:128.

The signed GL binary differed from the PR build. This test used the released binary. Fedora lacked `libsensors.so.5`, so the first attempt stopped before candidate GL ran. The loader confirmed the missing dependency. Supplied it from the signed Arch Linux ARM lm_sensors 1:3.6.2-1 package only for the candidate process. The run used temporary files in /run with the shader cache disabled. Fedora remained installed throughout.

| Input | SHA-256 |
| --- | --- |
| mesa-aurora package | 7e0391cee6378450d467c31c9c93155b5dfc56c4de5519dee2a52645923f4c9a |
| libgallium | 5fbdf3c7ca44b757d39d38984f37d78a2e02e6d0bcf85f1f971428781cd3acf5 |
| vulkan-aurora package | c033a848d8d003c8a7b6a5b4f959148991614148f00f2b0c4fdb0f9a4a3eb715 |
| Borealis | f8be67af9ed5649fec177c8d82feadf8c2b5e9b8a68b916c0c371082b87badfa |
| libsensors.so.5 | 66f3ef8beae7a03ddb0d9d3732edb481552b929c19067ce32e67716a27bdfd01 |
| OpenGL ES case list | 7c86956eb7cab392ea8ec78571ea4ce125be772d29271183fd14adcede6578f9 |
| Vulkan case list | 433b917273b86a6ebb3bcf809060f70dade7b7517e095b300470df2421891a83 |
| GL CTS | 74373818b65e4270f8f4d1d45feffc499c833f384615c21cb998465e6b1eaa7c |
| Vulkan CTS | d3ef839af652df22ee79e3c9746ff43175feb4776ceb40cce94bbbe339ec3c7f |

After each suite the kernel journal showed zero GPU faults, oopses or coprocessor crashes. The saved boot, kernel and Stage 2 hashes, enforcing SELinux, zero failed units, successful boot flag and empty next entry were unchanged. Removed the temporary files. See also the [installed driver benchmarks](20261216-saved-gpu.md), [development build smoke test](20261217-fleet-mesa.md) and [acceleration structure retest](20261217-mesa-rt.md#signed-alarm-retest).

## Fedora 45 package comparison

At 15:31 UTC on the same boot, repeated both suites with [Fedora PR 861](https://github.com/aurora-silicon/fedora-aurora/pull/861) and the signed ALARM drivers in separate processes. Both use Mesa `64e8a270a7`. Verified the [Fedora CI archive](https://github.com/aurora-silicon/fedora-aurora/actions/runs/49791572125) 17008966963 and the DRI, filesystem and Vulkan RPMs against the build manifest. The Fedora process mapped libgallium `282aa1031781528fdd78fa8d350599c1e9f84610c3860c1faebcf7466309b408` and Borealis `ee7fa68d2f0d9db7d52dacd76317de78fd11f19c88f24e1ea78644339c7c440b`.

The strict equality test passed all 624 comparisons. Both drivers produced 127 GL passes, one GL compatibility warning, 458 Vulkan passes and 38 unsupported Vulkan cases. All four readbacks passed. The four kernel journal checks were clean. The saved system and the installed driver stayed unchanged. The Fedora files came from unsigned CI packages. A signed Fedora upgrade remains unverified.

### Fedora 45 main rebuild

The [native Fedora 45 job on 6dfdc29d](https://github.com/aurora-silicon/fedora-aurora/actions/runs/49818588501/job/153533424663) produced [artifact 17029095982](https://github.com/aurora-silicon/fedora-aurora/actions/runs/49818588501/artifacts/17029095982) with SHA-256 `a85023d6807f0ec291a2c68347625ccd99421978c99a01f5e7563a51dfb2f440`. Verified both archives against GitHub digests and the three RPMs in each against their respective manifests. The recipe input hashes matched.

Compared each extracted entry by path, type, permissions, link target and SHA-256 of regular files. All 90 entries matched the PR build above, including 76 in DRI, two in filesystem and 12 in Vulkan. Both mapped driver binaries were byte-identical. This ties the 624 comparisons to the rebuilt driver payloads. The comparison was offline and adds no boot, installation or signed publication result.
