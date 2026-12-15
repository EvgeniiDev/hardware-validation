# J700 (Neo) Saved-Default Promotion to 07adaadd88ab (7.3.0+ + aura dev-8785b07e4bf4)

- **Date:** 2026-12-15
- **Board:** J700 (A18 Pro MacBook Neo, 27.2)
- **Kernel:** `7.3.0+` (`aurora-silicon/linux` `07adaadd88abfb8a267ce1dbe38487df10395319`, `vmlinuz-7.3.0+` SHA-256 `8797f741980601da87e34906928d8f6816f9b9b08d17d0440057944b9ecdfd37`, `aurora.ko` SHA-256 `f91c8d40a39fbdb05dc73c0385e95980f26bc9a245dec2763b167145a5cf521f`)
- **Stage 2:** `dev-8785b07e4bf4` (`aura.bin` `03e90f8dae614df5e1bdb56faaf06d9b73430a538ad9e66201935e20d4b13100`, U-Boot `5c0d5fe1`, DTBs `dtbs-full`)
- **Boot chain:** `1dc2ec65` (before: `735485e6` / `dev-048369eb64c8`) -> `e922e994` (guarded Stage 2 trial: 2-line spent marker `spent` + `m1n1/edgetry.bin`, glmark2 `16747->17289`, compute.heavy 4/4, s2idle PASS) -> `3939569b` (plain reboot into promoted saved default `47103b933898412ab1e82c0e42c27a6c-7.3.0+`, `boot_success=1`, `Enforcing`, `failed=0`, `trial=none`, `marker=none`)
- **ESP `m1n1/boot-ctxr.bin` SHA-256:** `278026f95eb8fa98a55c7c3a15917674627cb5325d16feab8d92df46969476f3` -> `b54decfbe057b65d5fb747fcb3c7fe46fefbfa4ace641703abc21ae4698213fa` (rollback backup retained)

## Promoted Saved Boot Readback (`3939569b`)
```text
FEAT boot_id=3939569b-5632-4f27-b69e-f52305393c38
FEAT aurora,os-fw-version=27.2
FEAT aurora,system-fw-version=27.2
FEAT stage2=dev-8785b07e4bf4
FEAT trial=none
FEAT mesa=26.3.0-46.fc45.aurora
FEAT enforce=Enforcing
FEAT failed_units=[]
FEAT system=running
FEAT aurora_sep=active/success
FEAT conn.eDP-1=connected/enabled/2408x1506
FEAT connectors_connected=1
FEAT drm_drivers=apple-drm,aurora,
FEAT dcp_bound=2/2
FEAT backlight=apple-panel-bl,
FEAT simpledrm_active=0
FEAT handoff_errors=0
FEAT gdm=active
FEAT gnome_shell_running=yes
FEAT gnome_shell_cpu=0
FEAT input_keyboard="Apple MTP keyboard";
FEAT input_trackpad="Apple MTP keyboard";"Apple MTP multi-touch";
FEAT libinput_internal=Apple MTP keyboard;Apple MTP multi-touch;Apple SMC power/lid events;
FEAT wifi_state=connected
FEAT wifi_driver=mt7932-fullmac
FEAT wifi_ping=ok
FEAT bt=1
FEAT typec_ports=2
FEAT typec_partners=1
FEAT usb_devices_nonroot=1
FEAT tb_domains=0
FEAT gpu_render_driver=aurora,
FEAT vulkan_device=Apple A18 Pro (G17P B1)
FEAT gpu_kernel_errors=0
FEAT ane_accel=accel0,
FEAT ane_kernel_errors=0
FEAT video_nodes=11
FEAT sound_cards=3
FEAT sgv2=speakerguardd-v2-seat.path,speakerguardd-v2.service,
FEAT speakersafetyd=inactive
FEAT hwmon=7
FEAT cpus_online=0-5
FEAT kerr_count=0
FEAT oops=0
FEAT dart_faults=0
GPU-SMOKE PASS glmark2=17316 renderer=zink Vulkan 1.4(Apple A18 Pro (G17P B1) (AURORA_BOREALIS))
GPU-SMOKE PASS glmark2=17272 renderer=zink Vulkan 1.4(Apple A18 Pro (G17P B1) (AURORA_BOREALIS))
GPU-SMOKE PASS glmark2=17248 renderer=zink Vulkan 1.4(Apple A18 Pro (G17P B1) (AURORA_BOREALIS))
COMPUTE-HEAVY PASS 4/4 (3xD4+1xD1) gpu=Apple A18 Pro (G17P B1) boot_id=3939569b-5632-4f27-b69e-f52305393c38
rtcwake_rc=0 wall=20s success_delta=1 fail_delta=0 last_hw_sleep=
SLEEP PASS
GPU-SMOKE PASS glmark2=17315 renderer=zink Vulkan 1.4(Apple A18 Pro (G17P B1) (AURORA_BOREALIS))
```
