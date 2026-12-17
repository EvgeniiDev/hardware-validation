# K114s Live DP 1.4 MST Sideband Topology Enumeration via `apple,dptx-aux`, 17 December 2026

On K114s (MacBook Pro M5 Pro, T6050) with the Satechi 13-in-1 MST hub attached on USB-C (ATC1), the AP-side `apple,dptx-aux` controller (`29c260000.aux`, `ufp=5`, `xbar_src=9`) executed full DP 1.4 MST sideband topology discovery (`DP_MSTM_CTRL`, `LINK_ADDRESS`, `ENUM_PATH_RESOURCES`, and `REMOTE_I2C_READ`) before DCP took link ownership, enumerating both connected downstream sinks cleanly before restoring `DP_MSTM_CTRL` and handing off to DCP.

## Measurements

- **Branch DPCD:** `dpcd_rev=0x12`, `mstm_cap=0x01`, `branch_oui=00:e0:4c`, `id='Dp1.4'`.
- **`LINK_ADDRESS` (`0x01`):** 80-byte multi-chunk ACK (header CRC4 and data CRC8 verified), `nports=4`:
  - `port=0`: upstream input (`input=1 pdt=1 mcs=1 ddps=1`)
  - `port=1`: unconnected output (`input=0 pdt=0 ddps=0`)
  - `port=2`: DP-to-HDMI legacy converter output (`input=0 pdt=4 mcs=0 ddps=1 ldps=1 dpcd=0x14`)
    - `ENUM_PATH_RESOURCES`: `full_pbn=2198`, `avail_pbn=2198`, `fec=1`
    - `REMOTE_I2C_READ` (EDID block 0, serials omitted): valid 128-byte EDID `mfg=EGA prod=0x0001 pref=1920x1080 pclk=148500kHz ext=1 csum=0xd2` (Elgato HD60 S)
  - `port=3`: DisplayPort sink output (`input=0 pdt=2 mcs=1 ddps=1 ldps=0 dpcd=0x14`)
    - `ENUM_PATH_RESOURCES`: `full_pbn=3840`, `avail_pbn=3840`, `fec=1`
    - `REMOTE_I2C_READ` (EDID block 0, serials omitted): valid 128-byte EDID `mfg=MSI prod=0x9dc1 pref=2560x1440 pclk=241690kHz ext=2 csum=0x9c` (MSI MPG 325CQRXF)
- **Runtime PM & DCP handoff:** `29c260000.aux` recorded `active_ms=988` during the pre-handoff diagnostic and returned to `power/runtime_status=suspended`. After writing back the pre-read `orig_ctrl` value to `DP_MSTM_CTRL` and releasing the crossbar, DCP brought up `card1-DP-2` (`1920x1080@60`, `14e1:0001`, 12 modes) with zero DCP crashes and zero failed systemd units. Note: `orig_ctrl` was not printed in the diagnostic log, so verifying `DP_MSTM_CTRL == 0x00` directly remains unconfirmed and should be logged explicitly in any follow-up run.
- **Hardware transmitter boundary:** Although the AP-side `apple,dptx-aux` controller can enumerate both downstream MST sinks over the Satechi hub's AUX channel, T6050's external display engine (`dispext`) provides one video scanout stream per engine and each `atcN-dpxbar` DP PHY output selects one upstream engine at a time; driving two independent displays simultaneously over one USB-C DP-alt MST hub requires multi-stream transmitter hardware, whereas two independent displays over one USB-C cable on Apple Silicon use Thunderbolt/USB4 DP-IN tunneling (`DPIN0` + `DPIN1`).

## Reproduction and recovery

- Diagnostic one-shot kernel `7.3.0-aurora-dpmstaux` at local WIP commit `dac34163e890a159d423aea48efc2d6b922f7608` atop `aurora-silicon/linux#6708` (`3a088bf25131`), matched Stage 2 trial candidate (`fa8142e33c8c3d95`), `appledrm.mst_sideband_diag=1`.
- SHA-256 prefixes: kernel `5037193d364b3409`, modules archive `1ba79e9f5a8a94d0`, DTB `5c1a653f4dbca8ae`.
- Lifecycle: saved `b991a140-b527-42b7-838f-773a78ce0eac` -> trial `2ac4d466-3d92-403f-8bca-c9855e211ed3` -> saved return `407fcf7d-1b6d-44f1-bcc3-9e1c1262ee54` (`7.3.0+`, `boot-ctxr.bin 78f374d3` unchanged, `saved_entry=70e36b2ba01b46258c69ca005845f8cf-7.3.0+`, `boot_success=1`, empty `next_entry`, SELinux Enforcing, 0 failed units, all trial files removed).
