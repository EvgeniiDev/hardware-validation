# J316s (M1 Pro) Saved-Default Promotion to 07adaadd88ab (7.3.0+ + aura dev-8785b07e4bf4)

- **Date:** 2026-12-15
- **Board:** J316s (M1 Pro MacBook Pro 16, 27.2, custom.cfg ref Mac)
- **Kernel:** `7.3.0+` (`aurora-silicon/linux` `07adaadd88abfb8a267ce1dbe38487df10395319`, `vmlinuz-7.3.0+` SHA-256 `8797f741980601da87e34906928d8f6816f9b9b08d17d0440057944b9ecdfd37`, `aurora.ko` SHA-256 `f91c8d40a39fbdb05dc73c0385e95980f26bc9a245dec2763b167145a5cf521f`)
- **Stage 2:** `dev-8785b07e4bf4` (`aura.bin` `03e90f8dae614df5e1bdb56faaf06d9b73430a538ad9e66201935e20d4b13100`, U-Boot `5c0d5fe1`, DTBs `dtbs-full`)
- **Boot chain:** `d12cdadf` (before) -> `a7541c8e` (guarded Stage 2 trial: 2-line spent marker `spent` + `m1n1/edgetry.bin`, GPU 3/3, compute.heavy 4/4, s2idle PASS) -> `c6aec32c` (plain reboot into promoted saved default `aurora-ref-7.3.0+`, `boot_success=1`, `Enforcing`, `failed=0`, `trial=none`, `marker=none`)
- **ESP `m1n1/boot.bin` SHA-256:** `edf891c02165b745...` -> `0096324e9263dd71...` (rollback backup retained)

## Promoted Saved Boot Readback (`c6aec32c`)
```text
FEAT boot_id=c6aec32c-bfac-435c-ac30-137cbcc4c620
FEAT aurora,os-fw-version=27.2
FEAT aurora,system-fw-version=27.2
FEAT stage2=dev-8785b07e4bf4
FEAT trial=none
FEAT mesa=26.3.0-46.fc45.aurora
FEAT enforce=Enforcing
FEAT failed_units=[]
FEAT system=running
FEAT aurora_sep=active/success
FEAT connectors_connected=0
FEAT drm_drivers=apple-drm,aurora,
FEAT dcp_bound=3/3
FEAT backlight=
FEAT simpledrm_active=0
FEAT handoff_errors=0
FEAT gdm=active
FEAT gnome_shell_running=yes
FEAT gnome_shell_cpu=0
FEAT input_keyboard="Apple SPI Keyboard";
FEAT input_trackpad="Apple SPI Trackpad";"Apple SPI Trackpad Force Click";
FEAT libinput_internal=Apple SMC power/lid events;Apple SPI Keyboard;Apple SPI Trackpad;Apple SPI Trackpad Force Click;
FEAT wifi_state=connected
FEAT wifi_driver=brcmfmac
FEAT wifi_ping=ok
FEAT bt=1
FEAT typec_ports=4
FEAT typec_partners=1
FEAT usb_devices_nonroot=0
FEAT tb_domains=3
FEAT gpu_render_driver=aurora,
FEAT vulkan_device=Apple M1 Pro (G13S C0)
FEAT gpu_kernel_errors=0
FEAT ane_accel=accel0,
FEAT ane_kernel_errors=0
FEAT video_nodes=10
FEAT sound_cards=4
FEAT sgv2=speakerguardd-v2-seat.path,speakerguardd-v2.service,
FEAT speakersafetyd=inactive
FEAT hwmon=14
FEAT cpus_online=0-9
FEAT kerr_count=4
FEAT oops=0
FEAT dart_faults=0
GPU-SMOKE PASS gpubench-vk render.light verify rc=0 gpu=Apple M1 Pro (G13S C0)
GPU-SMOKE PASS gpubench-vk render.light verify rc=0 gpu=Apple M1 Pro (G13S C0)
GPU-SMOKE PASS gpubench-vk render.light verify rc=0 gpu=Apple M1 Pro (G13S C0)
COMPUTE-HEAVY PASS 4/4 (3xD4+1xD1) gpu=Apple M1 Pro (G13S C0) boot_id=c6aec32c-bfac-435c-ac30-137cbcc4c620
rtcwake_rc=0 wall=21s success_delta=1 fail_delta=0 last_hw_sleep=
SLEEP PASS
GPU-SMOKE PASS gpubench-vk render.light verify rc=0 gpu=Apple M1 Pro (G13S C0)
```
