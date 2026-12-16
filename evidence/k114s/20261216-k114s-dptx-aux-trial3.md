# K114s DP Alt Mode and the Satechi hub, 16 December 2026

A one-shot kernel read the MST capability bit directly over AUX before display handoff. The later display service read returned zero. Linux exposed one external connector throughout the test whenever the dock was connected.

| Measurement | Direct AUX revision / MST capability | Later service revision / MST capability | External DRM connector |
| --- | --- | --- | --- |
| Boot with hub attached | 0x12 / 0x01 on the second revision attempt | 0x12 / 0x00 | DP-2, 12 modes |
| 3 s software disconnect and reconnect | Revision failed with -EIO | 0x12 / 0x00 | DP-2 returned, 12 modes |
| 10 s software disconnect and reconnect | Revision failed with -EIO | 0x12 / 0x00 | DP-2 returned, 12 modes |

The pre-handoff read returned a valid EDID base block for EGA 0001 with one extension advertised and base checksum byte 0xd2. The DRM copy identified EGA 0001 with zero extensions and checksum byte 0xbc. The paths agree on the display identifier. They differ in timing and in the bytes returned. These measurements cannot determine why.

The test used one USB-C DP Alt Mode connection and the [previously qualified hub](20261216-satechi-mst-dock-qualification.md). No DPCD writes were issued by the probe. No sideband enumeration, ACT acknowledgment or independent scanout was demonstrated. This diagnostic leaves the board status unchanged.

## Reproduction and recovery

- Fedora 44, kernel `7.3.0-aurora-dpmstaux`, local test commit `eaecc1d824819d9709bc7c6d5d7b6d49d789d6bb` on `a10276778e8a`, `appledrm.mst_probe=1`. The direct probe now requests one revision byte at a time and allows the sink to become ready.
- SHA-256 prefixes for the kernel, modules archive and board DTB were `b80654f2ebc16972`, `41bf6dcb7c59358e` and `ee29a30683be21cb`. Both installed and initramfs copies matched the AUX module `bef33cbd5b40a087` and crossbar module `025ff826995d6fdc`.
- The saved boot was `97f125b9`. The trial used Aura `dev-8785b07e4bf4`. The trial boot was `e4d52bec` with matched board DTB, recovery guard and ramoops. The kernel journal recorded zero display coprocessor crashes or failed warm restarts. Each software reconnect used the active DP partner on the same controller.
- The saved return was `8a7d9984`, kernel `7.3.0+`, boot success set, next entry empty, SELinux enforcing and zero failed units. The saved boot image, kernel and initramfs matched their preflight hashes. Trial files and guards were removed.
