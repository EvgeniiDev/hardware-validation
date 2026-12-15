# J615 Saved-Default Promotion to 07adaadd88ab (7.3.0+ + aura dev-8785b07e4bf4)

- **Date:** 2026-12-15
- **Board:** J615 (M3 MacBook Air / T8122, 27.2)
- **Kernel:** `7.3.0+` (`aurora-silicon/linux` `07adaadd88abfb8a267ce1dbe38487df10395319`, `vmlinuz-7.3.0+` SHA-256 `8797f741980601da87e34906928d8f6816f9b9b08d17d0440057944b9ecdfd37`, `aurora.ko` SHA-256 `f91c8d40a39fbdb05dc73c0385e95980f26bc9a245dec2763b167145a5cf521f`)
- **Stage 2:** `dev-8785b07e4bf4` (`aura.bin` `03e90f8dae614df5e1bdb56faaf06d9b73430a538ad9e66201935e20d4b13100`, U-Boot `5c0d5fe1`, DTBs `dtbs-full`)
- **Boot chain:** `3ca92c2a` (before: `735485e6` / `dev-048369eb64c8`) -> `5185cf33` (guarded Stage 2 trial: 2-line spent marker `spent` + `aura/edgetry.bin`, glmark2 `10763->10766`, compute.heavy 4/4, s2idle PASS) -> `520357e1` (plain reboot into promoted saved default `7.3.0+`, `boot_success=1`, `Enforcing`, `failed=0`, `trial=none`, `marker=none`)
- **ESP `aura/stage2.bin` SHA-256:** `797b80b6250508ea661ee299970491555c75925dbcf3763b084e31c3e366f79c` -> `35147ed8e0be8355...` (rollback backup retained)

## Promoted Saved Boot Readback (`520357e1`)
```text
FEAT boot_id=520357e1-aebd-4978-8b43-a4d76b76ca0f
FEAT aurora,os-fw-version=27.2
FEAT aurora,system-fw-version=27.2
FEAT stage2=dev-8785b07e4bf4
FEAT trial=none
FEAT mesa=26.3.0-46.fc45.aurora
FEAT enforce=Enforcing
FEAT failed_units=[]
FEAT system=running
FEAT aurora_sep=active/success
FEAT conn.eDP-1=connected/enabled/2880x1864
FEAT connectors_connected=1
FEAT drm_drivers=apple-drm,aurora-g16,
FEAT dcp_bound=2/2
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
FEAT typec_partners=3
FEAT usb_devices_nonroot=0
FEAT tb_domains=2
FEAT gpu_render_driver=aurora-g16,
FEAT vulkan_device=Apple M3 (G15G C0)
FEAT gpu_kernel_errors=0
FEAT ane_accel=accel0,
FEAT ane_kernel_errors=0
FEAT video_nodes=11
FEAT sound_cards=3
FEAT sgv2=speakerguardd-v2-seat.path,speakerguardd-v2.service,
FEAT speakersafetyd=inactive
FEAT hwmon=15
FEAT cpus_online=0-7
FEAT kerr_count=1
FEAT oops=0
FEAT dart_faults=0
GPU-SMOKE PASS glmark2=10823 renderer=Apple M3 (G15G C0)
GPU-SMOKE PASS glmark2=10738 renderer=Apple M3 (G15G C0)
GPU-SMOKE PASS glmark2=10799 renderer=Apple M3 (G15G C0)
COMPUTE-HEAVY PASS 4/4 (3xD4+1xD1) gpu=Apple M3 (G15G C0) boot_id=520357e1-aebd-4978-8b43-a4d76b76ca0f
rtcwake_rc=0 wall=21s success_delta=1 fail_delta=0 last_hw_sleep=
SLEEP PASS
GPU-SMOKE PASS glmark2=10842 renderer=Apple M3 (G15G C0)
```
