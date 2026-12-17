# J516s on 27.2, saved-system baseline, 17 December 2026

Apple M3 Pro (T6030, G15S B1) on Arch Linux ARM, kernel
`7.3.0-m9305301a4961`. Both OS and system firmware reported 27.2.
The saved boot used Aura Stage 1 `1.0.0b17-gf52d8324`, Stage 2
`1.0.0b20-g10f2289c` and U-Boot `2026.07-g91409c2870a5`.
All three sinks stayed at zero and muted. The tests used synthetic
video and offscreen rendering. No camera, microphone or desktop capture.

## AVE and MCTF

FFmpeg 2:9.0.2-3 encoded one second of `testsrc2` at 1920×1080,
30 fps, NV12, 8 Mbit/s target, without audio. Both `h264_v4l2m2m`
and `hevc_v4l2m2m` selected the Apple AVE multi-planar encoder on
`/dev/video16`. Software decode and frame counting gave these results.

| Codec | Encoded | Decoded | Bytes | Average PSNR |
| --- | ---: | ---: | ---: | ---: |
| H.264 | 30 | 30 | 1,031,551 | 45.35 dB |
| HEVC | 30 | 30 | 1,028,143 | 46.31 dB |

The H.264 comparison used the source filter directly. For HEVC the live
filter comparison initially gave 23.75 dB. Encoding from an explicit
NV12 reference produced the identical HEVC stream (SHA-256
`71ce9d4f7096ce7f87fcf1a6f52fb6d6422bf98c69754456581e3e1186d11dce`).
Decoding with `-fps_mode passthrough` and comparing the two 93,312,000-byte
NV12 files at 30 fps gave 30 matched frames at 44.27–50.41 dB.
The table uses this frame-by-frame result.

Apple AVE MCTF on `/dev/video17` and the Apple scaler on `/dev/video19`
processed 30 synthetic 1080p frames at the default MCTF level of −1.
All timestamps carried through, with zero blank outputs. From frame 6
onward the static-region standard deviation of frame-to-frame luma
differences fell from 11.31 to 5.22 (ratio 0.46). Median latency was
25.24 ms. No new AVE, scaler or DART errors were observed.

Repeat AVE on the final kernel pin. These measurements cover the saved kernel.

## Graphics

The packaged Mesa and Vulkan drivers were
`1:27.0.0_devel.202612130948.53d0ae50e04-1`. The test processes used
the system libraries and the packaged Asahi ICD to avoid a local Mesa
override. GLX reported direct accelerated OpenGL 4.6. The GLES 3.2
scissor test matched 4,096 of 4,096 pixels. Borealis reported Vulkan
1.4.370 on G15S B1. The three-second headless vkmark Phong run completed
with no new GPU faults. The sampled GPU clocks were 618 and 1,380 MHz.
The latter matched the maximum in the live GPU device tree OPP table.
The [candidate graphics result](20261217-beta-74.md#display-and-graphics)
remains separate.

## Device security

The saved KDE system lacked fwupdmgr and GNOME Settings. After checking
the package digests and detached signatures, I ran `fwupdtool security --json`
from ALARM fwupd 2.1.10-2.4 with Arch Linux ARM passim 0.1.13-1.
The unprivileged sandbox had a read-only host view, no system bus or
network, and no access to read the root block device. No daemon was
installed and no policy was changed.

There were 16 distinct security attribute IDs. The six Apple checks
reported SEP and Stage 1 manifest found, Stage 2 signature not found,
and boot chain, full security and CTRR policy not enabled.
IOMMU returned unknown with missing data. The host had 28 DMA groups
and one identity group. The tool also warned about the SMBIOS UEFI
capability flag despite the presence of EFI sysfs.

This is partial reporting evidence. The installed daemon and GNOME
Settings still need comparison on the target distribution. These
observations establish neither verified boot nor attestation.
