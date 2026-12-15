# K114s Saved-Default Promotion to 07adaadd88ab (7.3.0+ + aura dev-8785b07e4bf4)

- **Date:** 2026-12-15
- **Board:** K114s (M5 Pro MacBook Pro 14 / T6050, 27.2, awake-only per MAC-K114S s2idle #4447/#4487)
- **Kernel:** `7.3.0+` (`aurora-silicon/linux` `07adaadd88abfb8a267ce1dbe38487df10395319`, `vmlinuz-7.3.0+` SHA-256 `8797f741980601da87e34906928d8f6816f9b9b08d17d0440057944b9ecdfd37`, `aurora.ko` SHA-256 `f91c8d40a39fbdb05dc73c0385e95980f26bc9a245dec2763b167145a5cf521f`)
- **Stage 2:** `dev-8785b07e4bf4` (`aura.bin` `03e90f8dae614df5e1bdb56faaf06d9b73430a538ad9e66201935e20d4b13100`, U-Boot `5c0d5fe1`, DTBs `dtbs-full`)
- **Boot chain:** `93bd74d4` (before: `735485e6` / `dev-048369eb64c8`) -> `776328c4` (guarded Stage 2 trial: 2-line spent marker `spent` + `m1n1/edgetry.bin`, GPU 3/3, compute.heavy 4/4, awake-only) -> `44097090` (plain reboot into promoted saved default `7.3.0+`, `boot_success=1`, `Enforcing`, `failed=0`, `trial=none`, `marker=none`)
- **ESP `m1n1/boot-ctxr.bin` (and `m1n1/boot.bin` invariant) SHA-256:** `7abed0c55cb42bc4...` -> `78f374d3eff92c72...` (rollback backup retained)

## Promoted Saved Boot Readback (`44097090`)
```text
FEAT boot_id=44097090-d126-4015-a37f-2f69b49e7119
FEAT aurora,os-fw-version=27.2
FEAT aurora,system-fw-version=27.2
FEAT stage2=dev-8785b07e4bf4
FEAT trial=none
FEAT mesa=26.3.0-46.fc44.aurora
FEAT enforce=Enforcing
FEAT failed_units=[]
FEAT system=running
FEAT aurora_sep=active/success
FEAT conn.eDP-1=connected/enabled/3024x1986
FEAT connectors_connected=1
FEAT drm_drivers=apple-drm,aurora,
FEAT dcp_bound=5/5
FEAT backlight=apple-panel-bl,
FEAT simpledrm_active=0
FEAT handoff_errors=0
FEAT gdm=active
FEAT gnome_shell_running=yes
FEAT gnome_shell_cpu=0
FEAT input_keyboard="Apple MTP keyboard";
FEAT input_trackpad="Apple MTP keyboard";"Apple MTP multi-touch";"Apple MTP multi-touch Force Click";"Apple MTP touch screen";
FEAT libinput_internal=Apple MTP keyboard;Apple MTP multi-touch;Apple MTP multi-touch Force Click;Apple SMC power/lid events;
FEAT wifi_state=connected
FEAT wifi_driver=apple_centauri_t6050
FEAT wifi_ping=ok
FEAT bt=1
FEAT typec_ports=4
FEAT typec_partners=3
FEAT usb_devices_nonroot=3
FEAT tb_domains=3
FEAT gpu_render_driver=aurora,
FEAT vulkan_device=
FEAT gpu_kernel_errors=0
FEAT ane_accel=accel0,
FEAT ane_kernel_errors=0
FEAT video_nodes=10
FEAT sound_cards=5
FEAT sgv2=speakerguardd-v2-seat.path,speakerguardd-v2.service,
FEAT speakersafetyd=inactive
FEAT hwmon=15
FEAT cpus_online=0-17
FEAT kerr_count=27
FEAT oops=0
FEAT dart_faults=0
GPU-SMOKE PASS gpubench-vk render.light verify rc=0 gpu=Apple M5 Pro (G17S B1)
GPU-SMOKE PASS gpubench-vk render.light verify rc=0 gpu=Apple M5 Pro (G17S B1)
GPU-SMOKE PASS gpubench-vk render.light verify rc=0 gpu=Apple M5 Pro (G17S B1)
COMPUTE-HEAVY PASS 4/4 (3xD4+1xD1) gpu=Apple M5 Pro (G17S B1) boot_id=44097090-d126-4015-a37f-2f69b49e7119
```
