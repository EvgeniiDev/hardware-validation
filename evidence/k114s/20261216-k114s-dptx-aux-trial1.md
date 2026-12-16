# K114s (T6050) `apple,dptx-aux` and DPCD MST Probe — Diagnostic Trial #1 (2026-12-16)

## Scope & Build

- **Target:** K114s (MacBook Pro 14-inch, M5 Pro / T6050), Fedora Asahi Remix
- **Saved baseline:** `7.3.0+` (`boot_id=1c67daa8-9a54-4313-8ac8-b1d5ce3edb7d`, Stage 2 `m1n1/boot-ctxr.bin` `sha256 78f374d3eff92c720b9ccf7d2542fda073a5aef62079e3cf45f7708481e31fc6`)
- **Trial kernel kit:** `7.3.0-aurora-dpmstaux` (source commit `fbe48a7328efa` above `aurora/main` `a10276778e8a0`, `vmlinuz` `sha256 b80654f2ebc16972`, `modules` `sha256 55ef8b19ec18`, `5952` modules, opt-in `appledrm.mst_probe=1`, trial-only `ramoops` preload)
- **Matched-DTB one-shot Stage 2 candidate:** `m1n1/msttry.bin` (`sha256 0f9c11291086e43b`, `t6050-k114s.dtb` `sha256 ee29a30683be` enabling `dptx0_aux` and `dptx1_aux`)
- **Attached USB-C fixture:** Satechi 13-in-1 USB-C Slim Hub on Type-C `port1` (`svid=ff01`, `active=yes`, `ATC1`)

## Observed Results (Trial Boot `158b052b-4003-4b00-9b12-ee76142dae78`)

- **Boot health:** `7.3.0-aurora-dpmstaux`, `AURORA_TRIAL=m1n1/msttry.bin`, `PSTORE_BACKEND=ramoops`, `PSTORE_ENTRIES=0`, SELinux `Enforcing`, `FAILED_UNITS=0`, `DCP_CRASH_COUNT=0`, `DCP_WARM_RESTART_FAIL=0`.
- **`apple,dptx-aux` DT & driver binding:**
  - `aux@29c260000` (`apple,t6050-dptx-aux`, `apple,dptx-aux`) bound to `apple-dptx-aux` (`ufp=5 xbar_src=9`, `active_time=592 ms`, runtime-suspended after probe).
  - `aux@29c264000` (`apple,t6050-dptx-aux`, `apple,dptx-aux`) bound to `apple-dptx-aux` (`ufp=6 xbar_src=10`, `active_time=0 ms`, runtime-suspended).
- **AP AUX pre-HPD read (`apple_dptx_aux_probe_atc`):**
  - `apple-dcp 392e00000.dcp: MST probe (ap-aux ATC1 dfp=0): DP_DPCD_REV(0x000) read incomplete/failed: -5`
  - Crossbar route was restored to DCP without disrupting external display bring-up.
  - Exact cause of the `-5` (`-EIO`) failure remains unconfirmed pending a controlled follow-up trial (leading hypothesis: T8142/T6050 crossbar reset/clock/enable path `0x00..0x4c` was not activated during `apple_dpxbar_aux_acquire()`).
- **DCP DPCD read (`dcpdp-device-epic`):**
  - `apple-dcp 392e00000.dcp: MST probe (dcpdp-hdcp ATC1 dfp=0 dp-alt): dpcd_rev=0x12 mstm_cap=0x00 mst_cap=0`
- **Observed DRM outputs:**
  - Single external connector active: `card1-DP-2` (`connected`, `enabled`, `12` modes, `128` EDID bytes, sanitized EDID block 0 `mfg=EGA prod=0x0001 ext=0 csum=0xbc`, DCP `link 8100 Mb/s x 2, mode 1920x1080@60`).
  - `card1-eDP-1` (`connected`, `enabled`, `26` modes); `card1-HDMI-A-1` and `card1-DP-1`, `card1-DP-3..12` `disconnected`.
  - Physical number of active downstream monitors on the hub and cause of `mstm_cap=0x00` are unconfirmed pending physical check.

## Saved Return Verification

- **Return boot:** `boot_id=f0a5d6c7-3cfe-4893-afc4-cbad9668732a`, `uname -r` `7.3.0+`
- **State verified:** `m1n1/boot-ctxr.bin` `78f374d3`, `vmlinuz-7.3.0+` `8797f741`, `initramfs-7.3.0+.img` `559872b5`, `saved_entry=70e36b2ba01b46258c69ca005845f8cf-7.3.0+`, `boot_success=1`, empty `next_entry`, SELinux `Enforcing`, `FAILED=0`, zero trial files or `aura-try` markers remaining.
