# J316s (MacBook Pro 16" M1 Pro) — `linux#6332` A/B Deep-Sleep EDAC Verification

- **Date:** 2026-12-16 (05:42–05:48 AEDT)
- **Machine:** J316s (MacBook Pro 16" M1 Pro, `apple,t6000`, G13S C0, headless, system firmware `27.2`, Stage 1 `b8c198bd`)
- **PR under test:** [`aurora-silicon/linux#6332`](https://github.com/aurora-silicon/linux/pull/6332) at exact head `cb8d39c7543e28ba301197b4b99d01cf9a694711`
- **Verdict:** **PASS** (`ROW_VERDICT_RC=0`, `verdict.json`: `"verdict": "PASS"`, `edac_src19_count: 0`, `errors: []`)
- **Scope note:** Isolated PR A/B verification (not a stable candidate promotion row).

## Controlled A/B Design

Both arms ran the exact same hosted kernel (`7.3.0-d90cb8683a3f-49550706188.1-aurora-edge`, source `d90cb8683a3fb216630a31a94592c3fbc6892f85`, `kernel-release` run `49550706188`, `vmlinuz` sha256 `42999e9c25c61aa8cf9894c31d12d097d795caf5b660f06146950047c7c653d1`), on the same machine under dark/silent night rules, differing **only** in the two `#6332` DeviceTree properties on `/soc/event-log@28e080000` (`apple,wake-latched-sources = <0x13>;` and `apple,event-logs = <...>;`, 97 cells):

| Arm | Boot ID | Stage 2 sha256 | `t6000-j316s.dtb` sha256 | Deep cycles (`rtc1`) | EDAC source 19 lines (UE/IRQ pairs per cycle) | Cycle 3 BT off->on | Post-wake GPU | Verdict |
|---|---|---|---|---|---|---|---|---|
| **Baseline (R2 comparator)** | `c6aeaee4-0261-4563-a6e9-d9e4297f4c81` | `4baa5dd35003...` | `7a74343aec2a...` | 3/3 (`0->1->2->3`, fail 0) | **14** (7 pairs: `5 / 1 / 1`) | Unverified (runner SIGPIPE bug, fixed before A/B) | 6/6 PASS | [R2 baseline receipt](20261216-d90cb868-272-deep-sleep.md) |
| **Candidate (`#6332` `cb8d39c7543e`)** | `b089d5c9-8c7d-4853-8057-bac3b78d4712` | `bf6a5f00a00b...` | `c844bb5e6033...` | **3/3** (`0->1->2->3`, fail 0) | **0** (0 pairs: **`0 / 0 / 0`**) | **Verified (`no` -> deep -> `yes`)** | **6/6 PASS** | **PASS (`ROW_VERDICT_RC=0`)** |

## Trial Details (`b089d5c9-8c7d-4853-8057-bac3b78d4712`)

- **Runner & verifier:** `run-j316s-deep.sh` (`sha256=e2bc27e58e03...`) with `--expect-zero-edac` and `verify-j316s-deep.py` (`sha256=d0abaa0cb87e...`).
- **Pre-arm SELinux & GRUB verification:** `restorecon -RF` applied to `/usr/lib/modules/7.3.0-d90cb8683a3f-49550706188.1-aurora-edge`; 0 `restorecon -rn -v` drift; all 7 depmod indexes `modules_dep_t`; 5,947 module files `modules_object_t`; `vmlinuz`/`initramfs` `boot_t`; `grub2-script-check` PASS.
- **Live DeviceTree & EDAC registration:**
  - `/proc/device-tree/soc/event-log@28e080000/apple,wake-latched-sources` (`0x13`) and `apple,event-logs` (97 cells) verified live on boot `b089d5c9`.
  - `apple_soc_edac 28e080000.event-log: monitoring 28 error sources`
  - `apple_soc_edac 395440000.error-handler: monitoring 46 error sources`
- **Deep sleep cycles (`mem_sleep=s2idle [deep]`, `rtc1`):**
  - Cycle 1 (05:43:32 AEDT): `rtcwake -d rtc1 -m mem -s 10`, `rc=0`, `suspend_success=1`, `suspend_fail=0`, `boot object resumes 0->1`, 0 EDAC source 19 lines.
  - Cycle 2 (05:44:01 AEDT): `rtcwake -d rtc1 -m mem -s 10`, `rc=0`, `suspend_success=2`, `suspend_fail=0`, `boot object resumes 1->2`, 0 EDAC source 19 lines.
  - Cycle 3 (05:44:19 AEDT): Bluetooth powered off (`BT_OFF_CMD_RC=0`, `BT_POWERED_BEFORE_C3=no`), `rtcwake -d rtc1 -m mem -s 10`, `rc=0`, `suspend_success=3`, `suspend_fail=0`, `boot object resumes 2->3`, 0 EDAC source 19 lines, Bluetooth restored (`BT_ON_CMD_RC=0`, `BT_POWERED_AFTER_C3=yes`).
- **Post-wake GPU (6/6 PASS, 3 runs each, 0 faults):**
  - Vulkan (Borealis) `render.light` D4: `status=ok`, `403.88 us/submit`, `gpu_us=82.75 us`
  - Vulkan (Borealis) `compute.heavy` D1: `status=ok`, `1005.02 GFLOP/s`
  - Vulkan (Borealis) `compute.heavy` D4: `status=ok`, `824.63 GFLOP/s`
  - OpenGL `render.light` D4: `status=ok`, `618.81 us/submit`, `gpu_us=316.79 us`
  - OpenGL `compute.heavy` D1: `status=ok`, `1005.02 GFLOP/s`
  - OpenGL `compute.heavy` D4: `status=ok`, `858.99 GFLOP/s`
- **Post-wake system health:**
  - Wi-Fi `wld0`: `connected`, bound ping `rc=0`.
  - Bluetooth `hci0`: `Powered: yes`.
  - `SELinux=Enforcing`, `speakerguardd` (`SGV2`) `active`, `0` failed systemd units, `0` SELinux AVCs, `0` DCP errors, `0` GPU errors, `0` hung tasks, `0` kernel oops/bugs.
- **Clean saved return:**
  - Disarmed one-shot Stage 2 (`aura-try` removed) and rebooted cleanly back to saved `7.3.0+` (`boot_id=efdb94bc-ac85-4fa6-a85a-4ac0c924322c`, online `05:47:45 AEDT`, `SELinux=Enforcing`, `0` failed units, `/boot/efi/m1n1/boot.bin` `0096324e...`, `/boot/vmlinuz-7.3.0+` `8797f741...`, `custom.cfg` `fb8d8d78...`, zero residual trial files).
- **Local trace archive:** `/Volumes/AuroraS500/traces/boot/20261216-j316s-pr6332-edac/` (independently witnessed pre-stage, pre-arm, spent/live-DT, and post-restore).
