# J316s (MacBook Pro 16" M1 Pro, `apple,t6000`, G13S C0) — Saved `07adaadd88ab` Mesa GL + Vulkan Verification (`2026-12-16`)

- **Scope:** Zero-reboot, no-install, no-overlay verification of the default installed Mesa OpenGL, OpenGL ES, and Vulkan (Borealis) stack on the promoted saved default boot (`boot_id=6764ab8f-75b6-4d86-9b4f-6833a22f38c4`) for the 2026-12-15 20:59 / 21:01 `STABLE-DRIVER` / `RELEASE-STABLE` saved-Mesa rerun check.
- **Note on signed-package gate:** The 6 installed `mesa-aurora-*` RPMs on this Fedora 45 system are still **unsigned** (`RSAHEADER=(none)`, `SIGPGP=(none)`, `1:26.3.0-46.fc45.aurora`). The signed-Mesa release gate stays separate and will be re-verified once signed Fedora 45 `mesa-aurora` RPMs publish.

## Saved Boot Pins (Unchanged Throughout)

- **Boot ID:** `6764ab8f-75b6-4d86-9b4f-6833a22f38c4` (identical before and after all runs)
- **Kernel:** `7.3.0+` (`aurora-silicon/linux@07adaadd88abfb8a267ce1dbe38487df10395319`)
  - `/boot/vmlinuz-7.3.0+` SHA-256: `8797f741980601da87e34906928d8f6816f9b9b08d17d0440057944b9ecdfd37`
  - `/lib/modules/7.3.0+/kernel/drivers/gpu/drm/asahi/aurora.ko` SHA-256: `f91c8d40a39fbdb05dc73c0385e95980f26bc9a245dec2763b167145a5cf521f`
- **Stage 2 & Firmware:** `dev-8785b07e4bf4`, `/boot/efi/m1n1/boot.bin` SHA-256 `0096324e9263dd7139ce94bb1b7d4c39ba3614461c48155d320ef80e00ed3886`, `asahi,os-fw-version=27.2`, `asahi,system-fw-version=27.2`, `chosen/aurora,trial` absent, `/boot/efi/aura-try` absent.
- **Boot & Health:** `saved_entry=aurora-ref-7.3.0+`, `next_entry` empty, `boot_success=1`, `SELinux=Enforcing`, `failed=0`, `AC=1`, `battery=100%`, `396400000.sep/diag/pnon=read`.

## Installed Mesa Packages & Digests (No Overlay)

- **Packages (`rpm -V`: `CLEAN`, `rc=0`):**
  - `mesa-aurora-dri-drivers-1:26.3.0-46.fc45.aurora.aarch64` (`RSAHEADER=(none)`, `SIGPGP=(none)`)
  - `mesa-aurora-fex-guest-1:26.3.0-46.fc45.aurora.noarch` (`RSAHEADER=(none)`, `SIGPGP=(none)`)
  - `mesa-aurora-filesystem-1:26.3.0-46.fc45.aurora.aarch64` (`RSAHEADER=(none)`, `SIGPGP=(none)`)
  - `mesa-aurora-libOpenCL-1:26.3.0-46.fc45.aurora.aarch64` (`RSAHEADER=(none)`, `SIGPGP=(none)`)
  - `mesa-aurora-vulkan-drivers-1:26.3.0-46.fc45.aurora.aarch64` (`RSAHEADER=(none)`, `SIGPGP=(none)`)
  - `mesa-aurora-vulkan-lavapipe-1:26.3.0-46.fc45.aurora.aarch64` (`RSAHEADER=(none)`, `SIGPGP=(none)`)
- **Mapped Driver SHA-256:**
  - `/usr/lib64/libvulkan_asahi.so`: `c5df436ebe955fc24c160f019f181a57c7bd84208737ea131636961a902fbf70`
  - `/usr/lib64/dri/asahi_dri.so`: `3199bdce46f8a8a0b94f4c6f1b19af4b07fa13ff78c13bfcc8c1bec1552bda39`
  - `/usr/lib64/libgallium-26.3.0-devel.so`: `1cea20790f9408428f16e867845381a444a162ccb9107bde1990e232c496f464`
  - `/usr/lib64/libEGL_mesa.so.0.0.0`: `cb716231c151670b165f2a4eda57578e649f54bfd03095f8e1a0bcc38e94c302`
  - `/usr/lib64/libGLX_mesa.so.0.0.0`: `145e330ab3d6059481f4c47ee39e4a3df9ca58280fd915a8f3efa9aa601d9597`
  - `/usr/share/vulkan/icd.d/asahi_icd.aarch64.json`: `5d4804f4a540be6d376d11ca6a9d34fec703b84aea97dd04a392b01d3bb1ead3`

## Hardware Execution Results (Default GL + Vulkan, All `rc=0`)

| API / Tool | Renderer / Driver | Workload | Result | Return Code |
| --- | --- | --- | --- | --- |
| Vulkan (`vulkaninfo --summary`) | `Apple M1 Pro (G13S C0)` / `Borealis` (`Mesa 26.3.0-devel (git-e186063e44)`, API `1.4.363`) | Enumerate GPU0 | PASS (`deviceID=0x6000`) | `0` |
| Vulkan (`gpubench-vk`) | `Apple M1 Pro (G13S C0)` / `Borealis` | `render.light` (`kind=tri`, depth 4, 3 runs) | `status=ok`, `1829` submits, median `448.0 us/submit` | `0` |
| Vulkan (`gpubench-vk`) | `Apple M1 Pro (G13S C0)` / `Borealis` | `compute.heavy` (depth 1, 3 runs) | `status=ok`, `389` submits, median `1923.1 us/submit` (`1116.7 GFLOP/s`) | `0` |
| Vulkan (`gpubench-vk`) | `Apple M1 Pro (G13S C0)` / `Borealis` | `compute.heavy` (depth 4, 3 runs) | `status=ok`, `300` submits, median `2500.0 us/submit` (`859.0 GFLOP/s`) | `0` |
| OpenGL (`gpubench-gl`) | `Apple M1 Pro (G13S C0)` (`4.6 (Core Profile) Mesa 26.3.0-devel (git-e186063e44)`) | `render.light` (depth 4, 3 runs) | `status=ok`, `2344` submits, median `318.9 us/submit` | `0` |
| OpenGL (`gpubench-gl`) | `Apple M1 Pro (G13S C0)` (`4.6 (Core Profile) Mesa 26.3.0-devel (git-e186063e44)`) | `compute.heavy` (depth 1, 3 runs) | `status=ok`, `401` submits, median `1938.0 us/submit` (`1108.1 GFLOP/s`) | `0` |
| OpenGL (`gpubench-gl`) | `Apple M1 Pro (G13S C0)` (`4.6 (Core Profile) Mesa 26.3.0-devel (git-e186063e44)`) | `compute.heavy` (depth 4, 3 runs) | `status=ok`, `300` submits, median `2500.0 us/submit` (`859.0 GFLOP/s`) | `0` |
| OpenGL (`glmark2-gbm --off-screen`) | `Apple M1 Pro (G13S C0)` (`4.6 (Compatibility Profile) Mesa 26.3.0-devel (git-e186063e44)`) | `build` + `shading` (2 s each, 800x600) | `build 4176 FPS`, `shading 2237 FPS`, score `3205` | `0` |
| EGL 1.5 surfaceless (`GLES2` + `OpenGL`) | `Apple M1 Pro (G13S C0)` (`OpenGL ES 3.2` / `4.6`) | 3-frame color clear + `glReadPixels` readback each | `6/6` exact pixel match, `glGetError=0` | `0` |

## Post-Run Health

- `boot_id` unchanged (`6764ab8f-75b6-4d86-9b4f-6833a22f38c4`), `SELinux=Enforcing`, `failed=0`, `AVCs: 0 -> 0`, `journalctl -b -k -p err`: `4 -> 4` (`0` new errors during run), `0` GPU faults or timeouts.
