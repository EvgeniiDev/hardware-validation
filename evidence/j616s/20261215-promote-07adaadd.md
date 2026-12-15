# J616s Saved-Default Promotion to 07adaadd88ab (7.3.0+ + aura dev-8785b07e4bf4)

- **Date:** 2026-12-15
- **Board:** J616s (M4 Pro MacBook Pro 16 / T6040, Fedora 45 Aurora p6 group `49CCA624`, 27.2; zero touch to Macintosh HD or scratch partitions)
- **Kernel:** `7.3.0+` (`aurora-silicon/linux` `07adaadd88abfb8a267ce1dbe38487df10395319`, `vmlinuz-7.3.0+` SHA-256 `8797f741980601da87e34906928d8f6816f9b9b08d17d0440057944b9ecdfd37`, `aurora.ko` SHA-256 `f91c8d40a39fbdb05dc73c0385e95980f26bc9a245dec2763b167145a5cf521f`)
- **Stage 2:** `dev-8785b07e4bf4` (`aura.bin` `03e90f8dae614df5e1bdb56faaf06d9b73430a538ad9e66201935e20d4b13100`, U-Boot `5c0d5fe1`, DTBs `dtbs-full`)
- **Preflight H7 Guard:** Verified `fedora-45`, `/dev/nvme0n1p6[/root]`, `apfs-preboot-uuid=49CCA624*`, `system:boot-volume=49CCA624`, `system:boot-volume-once=absent`, `asahi,{os,system}-fw-version=27.2` (guard `b037bd22cb9c`, 14/14 + 5/5 negative tests PASS)
- **Boot chain:** `4a444232` (before: `735485e6` / `dev-048369eb64c8`) -> `95d9e7e2` (guarded Stage 2 trial: 2-line spent marker `spent` + `m1n1/edgetry.bin`, glmark2 `23269->23631`, compute.heavy 4/4, s2idle PASS) -> `a76d2fa1` (plain reboot into promoted saved default `7.3.0+`, `boot_success=1`, `Enforcing`, `failed=0`, `trial=none`, `marker=none`)
- **ESP `m1n1/boot-ctxr.bin` SHA-256:** `6549c1222c26d1ca...` -> `a8729cf9c99b82f6...` (rollback backup retained)

## Promoted Saved Boot Readback (`a76d2fa1`)
```text
FEAT boot_id=a76d2fa1-faca-472c-ba04-320488ebbcdc
FEAT aurora,os-fw-version=27.2
FEAT aurora,system-fw-version=27.2
FEAT stage2=dev-8785b07e4bf4
FEAT trial=none
FEAT mesa=26.3.0-45.fc45.aurora
FEAT enforce=Enforcing
FEAT failed_units=[]
FEAT system=running
FEAT aurora_sep=active/success
FEAT conn.eDP-1=connected/enabled/3456x2234
FEAT connectors_connected=1
FEAT drm_drivers=apple-drm,aurora,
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
FEAT typec_ports=4
FEAT typec_partners=3
FEAT usb_devices_nonroot=0
FEAT tb_domains=3
FEAT gpu_render_driver=aurora,
FEAT vulkan_device=Apple M4 Pro (G16S B1)
FEAT gpu_kernel_errors=0
FEAT ane_accel=accel0,
FEAT ane_kernel_errors=0
FEAT video_nodes=11
FEAT sound_cards=5
FEAT sgv2=speakerguardd-v2-seat.path,speakerguardd-v2.service,
FEAT speakersafetyd=inactive
FEAT hwmon=15
FEAT cpus_online=0-13
FEAT kerr_count=1
FEAT oops=0
FEAT dart_faults=0
GPU-SMOKE PASS glmark2=23406 renderer=Apple M4 Pro (G16S B1)
GPU-SMOKE PASS glmark2=23670 renderer=Apple M4 Pro (G16S B1)
GPU-SMOKE PASS glmark2=23615 renderer=Apple M4 Pro (G16S B1)
COMPUTE-HEAVY PASS 4/4 (3xD4+1xD1) gpu=Apple M4 Pro (G16S B1) boot_id=a76d2fa1-faca-472c-ba04-320488ebbcdc
rtcwake_rc=0 wall=21s success_delta=1 fail_delta=0 last_hw_sleep=
SLEEP PASS
GPU-SMOKE PASS glmark2=23675 renderer=Apple M4 Pro (G16S B1)
```
