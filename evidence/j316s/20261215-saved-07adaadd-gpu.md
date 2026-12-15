# J316s (M1 Pro, `apple,t6000`, G13S C0) — Promoted Saved Default `07adaadd88ab` Independent GPU & Mesa Provenance Verification (`2026-12-15`)

- **Scope:** Zero-reboot independent owner verification on the **promoted saved default** boot (`boot_id=c6aec32c-bfac-435c-ac30-137cbcc4c620`) after `FLEET-CADENCE` promoted J316s from `488bd03352d9` to `07adaadd88ab` (`evidence/j316s/20261215-promote-07adaadd.md`). Kept distinct from the earlier standalone hosted trial (`evidence/j316s/20261215-cand-07adaadd-hosted-s3.md`).

## Saved Default Boot State (`c6aec32c-bfac-435c-ac30-137cbcc4c620`)

- **Kernel:** `7.3.0+` (`aurora-silicon/linux@07adaadd88abfb8a267ce1dbe38487df10395319`, carrying `#6154` M1 Pro cold-boot GPU fix)
  - `/boot/vmlinuz-7.3.0+` SHA-256: `8797f741980601da87e34906928d8f6816f9b9b08d17d0440057944b9ecdfd37`
  - `/lib/modules/7.3.0+/kernel/drivers/gpu/drm/asahi/aurora.ko` SHA-256: `f91c8d40a39fbdb05dc73c0385e95980f26bc9a245dec2763b167145a5cf521f`
- **Stage 2 & Firmware:** `dev-8785b07e4bf4`, `/boot/efi/m1n1/boot.bin` SHA-256 `0096324e9263dd7139ce94bb1b7d4c39ba3614461c48155d320ef80e00ed3886`, `asahi,os-fw-version=27.2`, `asahi,system-fw-version=27.2`, `aurora,trial=none`, `/boot/efi/aura-try` absent.
- **Boot & Health:** `saved_entry=aurora-ref-7.3.0+`, `next_entry` empty, `boot_success=1`, `SELinux=Enforcing`, `failed=0`, `/dev/dri/renderD128` present, `396400000.sep/diag/pnon=read`.

## Installed Mesa Provenance (No Overlay)

- **Packages (`rpm -V`: `CLEAN` on all 6 `mesa-aurora` packages):**
  - `mesa-aurora-vulkan-drivers-26.3.0-46.fc45.aurora.aarch64` (`SOURCERPM=mesa-aurora-26.3.0-46.fc45.aurora.src.rpm`, `RSAHEADER:pgpsig=(none)`, `SIGPGP=(none)` — unsigned F45 testing RPM; signed-package release gate remains separate and tracked by `STABLE-DRIVER`)
  - `mesa-aurora-dri-drivers-26.3.0-46.fc45.aurora.aarch64` (`rpm -V`: CLEAN)
  - `mesa-aurora-libOpenCL-26.3.0-46.fc45.aurora.aarch64` (`rpm -V`: CLEAN)
- **Mapped Driver Digests:**
  - `/usr/share/vulkan/icd.d/asahi_icd.aarch64.json` -> `/usr/lib64/libvulkan_asahi.so` (`SHA-256 c5df436ebe955fc24c160f019f181a57c7bd84208737ea131636961a902fbf70`)
  - `/usr/lib64/dri/asahi_dri.so` (`SHA-256 3199bdce46f8a8a0b94f4c6f1b19af4b07fa13ff78c13bfcc8c1bec1552bda39`)
  - `/usr/lib64/libgallium-26.3.0-devel.so` (`SHA-256 1cea20790f9408428f16e867845381a444a162ccb9107bde1990e232c496f464`)
- **`vulkaninfo --summary`:** `GPU0 = Apple M1 Pro (G13S C0)` (`Borealis`, `Mesa 26.3.0-devel (git-e186063e44)`, API `1.4.363`); `VK_LOADER_DEBUG=driver` confirmed `Using "Apple M1 Pro (G13S C0)" with driver: "/usr/lib64/libvulkan_asahi.so"`.

## `gpubench-vk` Render + Compute Results (9/9 PASS)

| Workload | Depth | Runs | Status | `check.valid` | CRC (`got` / `expected`) | Submits | Median `us/submit` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `render.light` (`kind=tri`, `--verify`) | 4 | 3/3 | `ok` | `true` (3/3) | exact (`33c002c4`, `ea535d4d`, `39a57787`) | `2896, 2824, 2933` | `438.6, 446.4, 432.5` |
| `compute.heavy` (`--verify`) | 4 | 3/3 | `ok` | `true` (3/3) | `6d0d8609` / `90d091b8` | `492, 496, 503` | `2500.0` (`~859 GFLOP/s`) |
| `compute.heavy` (`--verify`) | 1 | 3/3 | `ok` | `true` (3/3) | `6d0d8609` / `90d091b8` | `655, 642, 651` | `1953.1, 1938.0, 1923.1` (`~1108 GFLOP/s`) |

- **Post-run Health:** `boot_id` unchanged (`c6aec32c-bfac-435c-ac30-137cbcc4c620`), `SELinux=Enforcing`, `failed=0`, `0` kernel errors during run, `0` SELinux audit AVCs, `0` GPU faults.
- **Note on `display`:** Lab J316s has a physically broken/disconnected internal panel (`connectors_connected=0`); `display` remains `na` in `status/j316s.yml`.
