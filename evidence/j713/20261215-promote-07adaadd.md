# J713 Saved-Default Promotion to 07adaadd88ab (7.3.0+ + aura dev-8785b07e4bf4)

- **Date:** 2026-12-15
- **Board:** J713 (M4 MacBook Air / T8132, 27.2)
- **Kernel:** `7.3.0+` (`aurora-silicon/linux` `07adaadd88abfb8a267ce1dbe38487df10395319`, `vmlinuz-7.3.0+` SHA-256 `8797f741980601da87e34906928d8f6816f9b9b08d17d0440057944b9ecdfd37`, `aurora.ko` SHA-256 `f91c8d40a39fbdb05dc73c0385e95980f26bc9a245dec2763b167145a5cf521f`)
- **Stage 2:** `dev-8785b07e4bf4` (`aura.bin` `03e90f8dae614df5e1bdb56faaf06d9b73430a538ad9e66201935e20d4b13100`, U-Boot `5c0d5fe1`, DTBs `dtbs-full`)
- **Boot chain:** `4c26cd4a` (before: `735485e6` / `dev-048369eb64c8`) -> `d0ece86f` (guarded Stage 2 trial: 2-line spent marker `spent` + `aura/edgetry.bin`, GPU 3/3, compute.heavy 4/4, s2idle PASS) -> `5872d247` (plain reboot into promoted saved default `ff2dc8b6098d48e3bee7933f68d3f4c4-7.3.0+`, `boot_success=1`, `Enforcing`, `failed=0`, `trial=none`, `marker=none`)
- **ESP `aura/stage2.bin` SHA-256:** `504183f4f7a2856dd2d3ea09d0ea8dd7bd1c99ca1d1687b0e08d90b3cf5ffd65` -> `322fcc45b02c8f137a65462e2e390528219a2c5bc5b6776ac78b58ec48ca877f` (rollback backup retained)

## Promoted Saved Boot Readback (`5872d247`)
```text
FEAT boot_id=5872d247-e8f1-4aa2-b364-a98a930d68c9
FEAT aurora,os-fw-version=27.2
FEAT aurora,system-fw-version=27.2
FEAT stage2=dev-8785b07e4bf4
FEAT trial=none
FEAT mesa=26.3.0-46.fc45.aurora
FEAT enforce=Enforcing
FEAT failed_units=[]
FEAT system=running
FEAT aurora_sep=active/success
FEAT conn.eDP-1=connected/enabled/2560x1664
FEAT connectors_connected=1
FEAT drm_drivers=apple-drm,aurora-g16,
FEAT dcp_bound=3/3
FEAT backlight=apple-panel-bl,
FEAT simpledrm_active=0
FEAT handoff_errors=0
FEAT gdm=active
FEAT gnome_shell_running=yes
FEAT gnome_shell_cpu=0
FEAT input_keyboard="Apple MTP keyboard";
FEAT input_trackpad="Apple MTP keyboard";"Apple MTP multi-touch";"Apple MTP multi-touch Force Click";
FEAT libinput_internal=Apple MTP keyboard;Apple MTP multi-touch;Apple MTP multi-touch Force Click;Apple SMC power/lid events;
FEAT wifi_state=connected
FEAT wifi_driver=brcmfmac
FEAT wifi_ping=ok
FEAT bt=1
FEAT typec_ports=3
FEAT typec_partners=2
FEAT usb_devices_nonroot=0
FEAT tb_domains=2
FEAT gpu_render_driver=aurora-g16,
FEAT vulkan_device=Apple M4 (G16G B0)
FEAT gpu_kernel_errors=0
FEAT ane_accel=accel0,
FEAT ane_kernel_errors=0
FEAT video_nodes=12
FEAT sound_cards=5
FEAT sgv2=speakerguardd-v2-seat.path,speakerguardd-v2.service,
FEAT speakersafetyd=inactive
FEAT hwmon=15
FEAT cpus_online=0-9
FEAT kerr_count=1
FEAT oops=0
FEAT dart_faults=0
GPU-SMOKE PASS vkcube 300 frames rc=0 gpu=Apple M4 (G16G B0)
GPU-SMOKE PASS vkcube 300 frames rc=0 gpu=Apple M4 (G16G B0)
GPU-SMOKE PASS vkcube 300 frames rc=0 gpu=Apple M4 (G16G B0)
COMPUTE-HEAVY PASS 4/4 (3xD4+1xD1) gpu=Apple M4 (G16G B0) boot_id=5872d247-e8f1-4aa2-b364-a98a930d68c9
rtcwake_rc=0 wall=20s success_delta=1 fail_delta=0 last_hw_sleep=
SLEEP PASS
GPU-SMOKE PASS vkcube 300 frames rc=0 gpu=Apple M4 (G16G B0)
```
