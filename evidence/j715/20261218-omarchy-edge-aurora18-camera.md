# J715: camera on Omarchy edge, linux-aurora 7.3.0.aurora18-2 (follow-up)

MacBook Air 15-inch, M4 (Mac16,13, `J715`, T8132). macOS stub 26.6.2. Same install, kernel
and Aura as [the I/O note](20261218-omarchy-edge-aurora18-io.md): `linux-aurora`
7.3.0.aurora18-2 (`7.3.0-18-2-ARCH`, omacom/linux-aurora `18caeca80831` = aurora-silicon/linux
main `1ade2939537b` + Omarchy's carries), Aura `1.0.0b21-69-g8785b07e`, the kernel's own
`t8132-j715.dtb`, default Omarchy command line. Owner runs on 2026-12-18 from a terminal in
the Hyprland session. No frame was kept; only a mean level is given.

## Sensor tuning is missing on the default install

- The front camera is an IMX958. At stream start `apple-isp` logs
  `ch 0: sensor 0x958, 13 configs, platform 0x18, setfile apple/isp_2224_01XX.dat`, then
  `setfile 'apple/isp_2224_01XX.dat' missing, streaming without sensor tuning`.
- The install has six ISP setfiles (`1820_01`, `1822_02`, `1921_01`, `1922_02`, `8720_01`,
  `8723_01`) and not this one. The firmware archive on the ESP holds only `appleh13camerad`,
  and `aurora-fwextract` 0.9.2-3 reports `Found 6/8 calibration files`. This is an installer
  gap, tracked in omacom/omarchy-mac-installer#321, not a kernel one.
- With that file added by hand (03:47Z, in `/lib/firmware/updates/apple/`, outside the
  default install), the driver loads it: the `missing` line is gone, followed by
  `ch 0: per-module LSC 19x17 (8-bit)` and `factory distortion data cached`, with no ISP
  error. In Google Meet the owner saw a clearly less noisy picture than before.
- `no apple/ispane-j715.afpp (-2): no ANE endpoint, no MLVNR` is logged in both cases; the
  archive has no `.afpp` either.

## Direct V4L2 works

The I/O note recorded `ffmpeg -f v4l2` timing out, even for `-list_formats`. That did not
come back. Two runs, at 03:57Z and at 04:01Z (the second right after a reboot, the first
camera use of that boot):

- `open`, `VIDIOC_QUERYCAP` (`apple-isp`, "MacBook Air Camera", single-planar capture) and
  `VIDIOC_ENUM_FMT` (NV12 only): 0.3 s in all.
- `ffmpeg -list_formats all`: 0.3 s, NV12 at 1920x1080, 640x480, 1280x720, 1760x1328,
  1328x1760, 1552x1552, 1080x1920, 1280x960, 960x1280, 3040x2880 and 2880x2880.
- One ffmpeg NV12 1280x720 frame: 0.8 s and 1.0 s, 921,600 bytes of luma; the camera light
  was on.
- No hung-task or `blocked for` lines; no process held the node afterwards.

Both earlier timeouts (01:58Z and 02:34Z) happened in one boot. The three boots since then
(Meet, and these two runs) all worked. These runs had the setfile above installed. The
driver loads it only at stream start, after the point where ffmpeg had blocked, so it is an
unlikely cause, but these runs don't rule it out. The cause of the earlier timeouts is
unknown and was not reproduced.

## Row

`camera` stays partial. The camera works with a browser and with direct V4L2. The gap is
that the default install streams without sensor tuning (omacom/omarchy-mac-installer#321).
