# Mesa contributor trials on J313, J713, J716c and J616s

Recorded on 14 December 2026 from the linked reports. Each head is the revision identified by the contributor. No independent device rerun or grade change is implied.

## Standalone Vulkan comparisons

| PR | Head | Library SHA-256 prefix | Machine | Cases | Passed |
| --- | --- | --- | --- | ---: | ---: |
| [2605 · NIR optimizations](https://github.com/aurora-silicon/mesa/pull/2605) | `edf714b04c90` | `ffebedfced67` | J313 M1 | 2,820 | 1,635 |
| [2606 · AGX compiler](https://github.com/aurora-silicon/mesa/pull/2606) | `ce64877f2743` | `5462926cae95` | J313 M1 | 2,820 | 1,635 |
| [2607 · pipeline prelink](https://github.com/aurora-silicon/mesa/pull/2607) | `0ace3e8af9f1` | `eb7172d8b6d2` | J313 M1 | 2,820 | 1,635 |
| [2608 · Aurora UAPI](https://github.com/aurora-silicon/mesa/pull/2608) | `7d4b70002e9d` | `eb8ea40bbee6` | J713 M4 | 2,081 | 1,080 |

Each dEQP-VK comparison reports zero failures, crashes, device losses, differences and GPU errors. The reports leave the remaining cases unclassified. J713 used the fallback path with kernel feature bits 17–19 absent. The compiler comparisons do not resolve the outstanding source findings on 2605 and 2606.

## J716c M5 Max · combined libraries

The same four PRs and [2609](https://github.com/aurora-silicon/mesa/pull/2609) share a combined run at `f6aae2dec4d` with library `39c74defdc0f`. The [earlier record](20261214-gpu-vulkan-gallium.md) lists the Vulkan comparisons with feature bits 17–19 active and the Cyberpunk results on both kernels. Count these trials once. The UAPI comparison used `eb8ea40bbee6` separately as well.

On kernel `676b9c1db0b9` the T2 Fossilize replay with `BRL_PRELINK=fragment,unusedr8` compiled 3,904 graphics, 667 compute and 52 ray tracing pipelines in 30.65 seconds.

## J616s M4 Pro · G17P

The contributor identifies Mesa base `45ec2bd35`. The table preserves the distinction between the PR head and local builds carrying the same changes. The reports give zero GPU recoveries.

| PR and head | Kernel | Device observations |
| --- | --- | --- |
| [2615 · image operations](https://github.com/aurora-silicon/mesa/pull/2615) `b575bb23ba93` | `7.3.0-m4.285` | Local build with identical commits. Across 5,674 Vulkan cases, zero differences. All 4,032 atomic texels passed with no torn loads. GLES 3.1 passed 1,001/1,001 and GLES 3 passed 392/392. No reported gVDM_SSD_SP faults in ten D3D12 stress runs. |
| [2616 · sparse buffers](https://github.com/aurora-silicon/mesa/pull/2616) `ba91de988503` | `7.3.0-m4.273` | Both DXIL and SM5.1 buffer feedback tests changed from device loss to pass. The author reports full D3D12 counts of 486/53/5 vs 485/55/4 without labeling the three categories. |
| [2617 · minimum LOD](https://github.com/aurora-silicon/mesa/pull/2617) `ca842baaf033` | `7.3.0-m4.273` | With emulation seeded, all 344 previously failing vertex gradient cases and the cube-array shadow case passed. The 13,302-case sweep reported no failures or packer refusals. GLES 3 passed 392/392. |
| [2618 · constant data](https://github.com/aurora-silicon/mesa/pull/2618) `08aa63bfc14e` | `7.3.0-m4.273` through `m4.287` | Constant data passed 1,600/1,600. The contributor reports clean dq-fast, D3D12, vulkaninfo and Fossilize checks across m4-mesa.61 through .64. |

Both 2615 and 2617 report three of three GL texture probes passing. The paired 2615 measurements moved Face Detection from 682.6 to 685.6 ms and Q4_0 prompt processing from 529.9 to 530.0 tokens/s. Generation moved from 56.93 to 56.95 tokens/s. No performance conclusion is drawn from these small differences.
