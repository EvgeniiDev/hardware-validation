# J616s · pipeline caching, compiler changes and multisampling

The contributor reports below cover G17P on an M4 Pro with Mesa comparator `45ec2bd35`. The runs are separate. No independent rerun or grade change is implied.

| Revision | Scope and reported result |
| --- | --- |
| [2625](https://github.com/aurora-silicon/mesa/pull/2625) `430ced1d774d` | On `7.3.0-m4.285` and `m4.287`, 149 pipeline cache, feedback, control and binary tests passed. Cold preload of 83,660 pipelines fell from 529.5 to 510.7 seconds. The separate 8,000-pipeline shim replay matched the unique binary set. |
| [2626](https://github.com/aurora-silicon/mesa/pull/2626) `d5c101ab4229` | The three texture probes and 392 GLES 3 checks passed. A ten-thread shim replay with caching disabled gave byte-identical output over 2,567 compute pipelines. Compute replay CPU time fell from 2,007.1 to 1,875.9 seconds. This timing measures compilation. |
| [2627](https://github.com/aurora-silicon/mesa/pull/2627) `bc7e742e213a` | On `7.3.0-m4.269`, the sum of medians over twelve FSR 4.1 ML passes fell from 24.04 to 11.73 ms. The cooperative matrix comparison had 51,717 cases, 3,102 passes and no differences. Three texture probes and 392 GLES 3 checks passed. |
| [2628](https://github.com/aurora-silicon/mesa/pull/2628) `7e3b39575e4e` | At 4× multisampling, strips, fans and indexed lists corrected the shared diagonal from a 4/0 sample assignment to 2/2. Mean primitive ID plus one fell from 2.0 to 1.5. The cost depends on the shader, as shown below. |
| [2629](https://github.com/aurora-silicon/mesa/pull/2629) `2af4c9f14656` | The report cites the cumulative `m4-mesa.1` through `.64` Vulkan, GL, D3D12 and replay gates with zero recoveries. It gives no isolated hardware result for this query change. |

## 2628 · 1920 × 1088 indexed grid

Three interleaved rounds of 60 frames gave these times. Non-derivative 4× color work slowed by 14.5–29%.

| Workload | Base ms | Candidate ms |
| --- | ---: | ---: |
| 1× color | 7.10 | 7.10 |
| 4× color with derivatives | 11.30 | 11.43 |
| 4× trivial color with derivatives | 1.080 | 1.075 |
| 4× depth only | 0.452 | 0.454 |
| 4× color, 32-pixel cells | 6.13 | 7.02 |
| 4× trivial color, 8-pixel cells | 0.858 | 1.031 |
| 4× color, 8-pixel cells, 32 ALU iterations | 8.89 | 11.49 |
