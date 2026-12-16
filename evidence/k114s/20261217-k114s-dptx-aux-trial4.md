# K114s DP Alt Mode with the Satechi hub, 17 December 2026

Both direct AUX samples advertised MST. The later display service sample reported it clear. Linux enumerated one external connector, DP-2, with 12 modes and a 128-byte EDID. This repeats the [trial 3](20261216-k114s-dptx-aux-trial3.md) boot observation and adds a second direct read after EDID.

## Measurements

The hub stayed attached to the same USB-C port. The diagnostic read one byte at DPCD 0x000 and, for DP 1.2 or newer, one byte at 0x021. It sent no MST configuration or sideband requests. There was no software reconnect.

| Event | Seconds since boot, kernel log | Revision | MST capability |
|---|---:|---|---|
| First direct revision attempt | 6.122323 | I/O error | Skipped |
| Second direct revision attempt | 6.228583 | 0x12 | Pending |
| Before EDID | 6.229013 | 0x12 | 0x01 |
| Valid base EDID, EGA 0001 | 6.237466 | | |
| After EDID | 6.238237 | 0x12 | 0x01 |
| Display service | 6.419951 | 0x12 | 0x00 |

The probe measured 9.226 ms between the direct capability samples. The service message followed the second sample by 181.714 ms in the kernel log. The direct EDID base block advertised one extension. The two samples show the same capability on either side of the base-block read. The later sample used a different transport, so these data cannot distinguish a change in the hub from a difference between the read paths. Sink count and independent streams remain unverified.

## Reproduction and recovery

- One-shot kernel `7.3.0-aurora-dpmstaux` at local test commit `23beb88527700c41eb36cb5b90e85a28d0be5c23` on `a10276778e8a`, Aura `dev-8785b07e4bf4`, matched board DTB, `appledrm.mst_probe=1` confirmed enabled.
- SHA-256 prefixes were `b80654f2ebc16972` for the kernel, `ab7eebab8196b931` for the modules archive and `ee29a30683be21cb` for the DTB. The installed and initramfs copies of the AUX module both matched `e90ff98e6acc2c30`.
- Saved boot `c19fe9c1`, trial `6d09ca54`, saved return `7be86b8e`. The trial recorded zero display crashes, failed warm restarts or pstore entries. The saved kernel, initramfs and boot image hashes matched on return. Trial files were removed. The saved default boot succeeded with an empty next entry, SELinux enforcing and zero failed units.
