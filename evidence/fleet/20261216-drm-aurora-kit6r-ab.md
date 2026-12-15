# Matched A/B qualification: `drm/aurora` vs `drm/asahi` (Kit 6R — J713, J615, J700)

On 16 December 2026 we ran matched same-base A/B one-shot GPU cutover rows on three 27.2-stub Macs (`J713` M4, `J615` M3, `J700` MacBook Neo) comparing legacy `drivers/gpu/drm/asahi` (`aurora.ko`, UAPI 1.0.0) against opt-in `drivers/gpu/drm/aurora` (`drm_aurora.ko`, UAPI 3.3.0) built from the identical kernel commit, device tree blobs, Stage 2 loader, and Fedora 45 `src/aurora` Mesa overlay.

All three boards passed `compare-ab.py` (`VERDICT: PASS`, 624/624 CTS cases matched with 0 regressions), achieved hardware deep-sleep wake (`boot object resumes 0 -> 1` on every arm, `Stage A S2R warm restart gen=1` on every Arm B), recorded 0 kernel oopses / 0 GPU faults / 0 SELinux AVCs / 0 failed units, restored byte-identically to the saved `7.3.0+` installation, and showed `drm/aurora` outperforming `drm/asahi` on every board (`+8.4%` on J713, `+21.1%` on J615, `+7.3%` on J700).

## Matched inputs

| Component | Arm A (`drm/asahi`) | Arm B (`drm/aurora`) |
|---|---|---|
| Common kernel commit | `422127c1b914286e245685caf83f591bfc3c71d5` | `422127c1b914286e245685caf83f591bfc3c71d5` |
| Hosted build run | [cloud-build#49583990386](https://github.com/aurora-silicon/cloud-build/actions/runs/49583990386) | [cloud-build#49583999099](https://github.com/aurora-silicon/cloud-build/actions/runs/49583999099) |
| Kernel release | `7.3.0-asahi-k6r` | `7.3.0-aurora-k6r` |
| GPU driver module | `drivers/gpu/drm/asahi/aurora.ko` (`f03a7715abb7`) | `drivers/gpu/drm/aurora/drm_aurora.ko` (`81ef613e2894`) |
| `vmlinuz` SHA-256 | `27f69833adc8bb030675566a857509663b342359465bfb5f2d7394112dcac283` | `e3f1a96898ac37303838de4cdb569c2ce53e5dcb3db9e6778bf1dc6ca4a66744` |
| Stage 2 (`aura.bin`) | `dev-8785b07e4bf4` (`03e90f8dae614df5e1bdb56faaf06d9b73430a538ad9e66201935e20d4b13100`) | identical |
| Fedora 45 Mesa overlay | `b1866b40098ce17927a7673756095c72dc4e79dd` (`ROW_DRIVER=aurora`, tarball `419dc8fbe3554c80...`) | identical |
| Kernel KUnit (`aurora*`) | ARM64 LLVM QEMU 322/322 PASS, 0 warnings | same tree |

Tree `422127c1b914` layers `linux` `main` `9250adf4c15e8` (including `#6402`, `#6414`, `#6413`, `#6426`, `#6399`) with `#6451` (`290797da14a59` Classic ASC-cached firmware hot-path PTEs; superseded upstream by `#6457`), `#6453` (`73ac3ace1bd43` sleep commit-stop MMIO readback guards, merged), `#6099` (`08891893ee5e8` T8122 G15G + commit-time S2R; coordinated with `#6462`+`#6463`), `#6205` (`68fbc79155ada` J700 Common26), `#6116`, and `#6104`. `pair-preflight.py` passed 8/8 boards with byte-identical DTBs across Arm A and Arm B.

## Per-board matched A/B results

| Board | SoC / GPU | Matched DTB (`A == B`) | Arm A `drm/asahi` `glmark2` (post-wake) | Arm B `drm/aurora` `glmark2` (post-wake) | Delta (B vs A) | CTS (624 cases, GL 128 + VK 496) | Soak & Multi-client | Sleep (`s2idle` + `deep`) | Faults / Oops / AVC |
|---|---|---|---|---|---|---|---|---|---|
| **`J713`** | M4 (`T8132`, G16G Classic 27.2) | `t8132-j713.dtb` (`444a8741c893`) | `12033 / 12148 / 12199` (med `12148`, pw `12043`) | **`13181 / 13165 / 13160`** (med **`13165`**, pw **`14073`**) | **`+8.4%`** (pw `+16.9%`) | GL `127P / 1W / 0F`, VK `458P / 38NS / 0F` both arms (`0` reg) | 8 GL + 8 VK + 10 short VK + 4x multi-client + 3x `vkcube`: 0 fails | `resumes 0 -> 1` both arms (`Stage A gen=1` on B; 0 refusals) | `0 / 0 / 0` |
| **`J615`** | M3 (`T8122`, G15G Classic 27.2) | `t8122-j615.dtb` (`75f3d34805fe`) | `11512 / 11547 / 11464` (med `11512`, pw `11367`) | **`13940 / 13865 / 13952`** (med **`13940`**, pw **`13955`**) | **`+21.1%`** (pw `+22.8%`) | GL `127P / 1W / 0F`, VK `458P / 38NS / 0F` both arms (`0` reg) | 8 GL + 8 VK + 10 short VK + 4x multi-client + 3x `vkcube`: 0 fails | `resumes 0 -> 1` both arms (`Stage A stopped: idle_us=250/0`, `gen=1` on B) | `0 / 0 / 0` |
| **`J700`** | A18 Pro (`T8140`, G17P Common26 27.2) | `t8140-j700.dtb` (`af456adec44f`) | `17399 / 17204 / 17309` (med `17309`, pw `16823`, `1.47 GHz`) | **`18554 / 18822 / 18567`** (med **`18567`**, pw **`18529`**, `1.47 GHz`) | **`+7.3%`** (pw `+10.1%`) | GL `127P / 1W / 0F`, VK `458P / 38NS / 0F` both arms (`0` reg) | 8 GL + 8 VK + 10 short VK + 4x multi-client + 3x `vkcube`: 0 fails | `resumes 0 -> 1` both arms (`Stage A gen=1` on B) | `0 / 0 / 0` |

## Notes and restore verification

- Classic ASC-cached firmware hot-path mapping closed the prior ~46% Classic `glmark2-gbm` regression (`J713`: `5640 -> 13165`, `2.33x`; `J615`: `5321 -> 13940`, `2.62x`).
- All six arms verified SELinux `Enforcing`, `modules_object_t` module labels, both radio PCI functions recorded before `deep` sleep, hardware `boot object resumes 0 -> 1` in boot-scoped ordered kernel journals, post-wake `vkinfo` + `vkcube` + `glmark2` pass, and byte-exact restoration to the saved `7.3.0+` installation (`saved-verified-before.txt == saved-verified-after.txt`, `boot_success=1`, empty `next_entry`, 0 failed units).
- Remaining boards for the 8-Mac cutover matrix (`J616s`, `K114s`, and the Tier 3 M1/M2 set `J413`/`J473`/`J316s` pending `#6384`+`#6465`) will be recorded separately; the default kernel DRM switch remains held until the matrix completes.
- Lab traces: `traces/gpu/20261216-aurora-cutover-kit6r/` (`compare-{j713,j615,neo}.txt`, per-arm `row.log`, `saved-verified-{before,after}.txt`, and `boot-*-resume-journal.txt`).
- Related PR comments: [linux#6451](https://github.com/aurora-silicon/linux/pull/6451#issuecomment-7747317199), [linux#6099](https://github.com/aurora-silicon/linux/pull/6099#issuecomment-7747317786).
