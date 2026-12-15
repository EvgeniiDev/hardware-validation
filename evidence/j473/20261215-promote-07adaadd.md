# J473 Saved-Default Promotion to 07adaadd88ab (7.3.0+ + aura dev-8785b07e4bf4)

- **Date:** 2026-12-15
- **Board:** J473 (M2 Mac mini / T8112, 27.2)
- **Kernel:** `7.3.0+` (`aurora-silicon/linux` `07adaadd88abfb8a267ce1dbe38487df10395319`, `vmlinuz-7.3.0+` SHA-256 `8797f741980601da87e34906928d8f6816f9b9b08d17d0440057944b9ecdfd37`, `aurora.ko` SHA-256 `f91c8d40a39fbdb05dc73c0385e95980f26bc9a245dec2763b167145a5cf521f`)
- **Stage 2:** `dev-8785b07e4bf4` (`aura.bin` `03e90f8dae614df5e1bdb56faaf06d9b73430a538ad9e66201935e20d4b13100`, U-Boot `5c0d5fe1`, DTBs `dtbs-full`; saved DTB updated `2acf532d` -> `7ce50e18`)
- **Boot chain:** `f6d46b6c` (before: `735485e6` / `dev-048369eb64c8`) -> `91421fd6` (guarded Stage 2 trial: 2-line spent marker `spent` + `m1n1/edgetry.bin`, GPU 3/3, compute.heavy 4/4, s2idle PASS) -> `4a0898ed` (plain reboot into promoted saved default `7.3.0+`, `boot_success=1`, `Enforcing`, `failed=0`, `trial=none`, `marker=none`)
- **ESP `m1n1/boot.bin` SHA-256:** `b3ab5cec7eedad52...` -> `a0c3b9cc41846dd8...` (rollback backup retained)

## Promoted Saved Boot Readback (`4a0898ed`)
```text
FEAT boot_id=4a0898ed-c266-45b1-b17f-32d9eb0dd261
FEAT aurora,os-fw-version=27.2
FEAT aurora,system-fw-version=27.2
FEAT stage2=dev-8785b07e4bf4
FEAT trial=none
FEAT mesa=26.3.0-46.fc45.aurora
FEAT enforce=Enforcing
FEAT failed_units=[]
FEAT system=running
FEAT aurora_sep=active/success
FEAT conn.HDMI-A-1=connected/enabled/1920x1080
FEAT connectors_connected=1
FEAT drm_drivers=apple-drm,aurora,
FEAT dcp_bound=2/2
FEAT backlight=
FEAT simpledrm_active=0
FEAT handoff_errors=0
FEAT gdm=active
FEAT gnome_shell_running=yes
FEAT gnome_shell_cpu=0
FEAT input_keyboard="Ryan's Magic Keyboard";
FEAT input_trackpad="Apple Inc. Magic Trackpad";
FEAT libinput_internal=Apple Inc. Magic Trackpad;Apple SMC power/lid events;
FEAT wifi_state=disconnected
FEAT wifi_driver=brcmfmac
FEAT wifi_ping=n/a
FEAT bt=3
FEAT typec_ports=2
FEAT typec_partners=1
FEAT usb_devices_nonroot=3
FEAT tb_domains=2
FEAT gpu_render_driver=aurora,
FEAT vulkan_device=Apple M2 (G14G B0)
FEAT gpu_kernel_errors=0
FEAT ane_accel=accel0,
FEAT ane_kernel_errors=0
FEAT video_nodes=9
FEAT sound_cards=3
FEAT sgv2=speakerguardd-v2-seat.path,speakerguardd-v2.service,
FEAT speakersafetyd=inactive
FEAT hwmon=8
FEAT cpus_online=0-7
FEAT kerr_count=2
FEAT oops=0
FEAT dart_faults=0
GPU-SMOKE PASS vkcube 300 frames rc=0 gpu=Apple M2 (G14G B0)
GPU-SMOKE PASS vkcube 300 frames rc=0 gpu=Apple M2 (G14G B0)
GPU-SMOKE PASS vkcube 300 frames rc=0 gpu=Apple M2 (G14G B0)
COMPUTE-HEAVY PASS 4/4 (3xD4+1xD1) gpu=Apple M2 (G14G B0) boot_id=4a0898ed-c266-45b1-b17f-32d9eb0dd261
rtcwake_rc=0 wall=21s success_delta=1 fail_delta=0 last_hw_sleep=
SLEEP PASS
GPU-SMOKE PASS vkcube 300 frames rc=0 gpu=Apple M2 (G14G B0)
```
