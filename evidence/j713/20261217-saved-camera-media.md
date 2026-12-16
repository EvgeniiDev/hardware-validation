# J713 camera handoff and media checks on saved EDGE

17 December 2026 AEDT, MacBook Air 13-inch M4, Fedora 45, OS and system firmware 27.2. All checks ran on one saved boot (`e39ae274`) with the [previously promoted kernel and Stage 2](20261215-promote-07adaadd.md). No reboot, boot argument changes or audio playback. The internal panel and keyboard backlight were off before and after each run.

| Component | Revision | SHA-256 |
| --- | --- | --- |
| Linux `7.3.0+` | `07adaadd88ab` | `8797f741980601da87e34906928d8f6816f9b9b08d17d0440057944b9ecdfd37` |
| Aura Stage 2 | `dev-8785b07e4bf4` | `322fcc45b02c8f137a65462e2e390528219a2c5bc5b6776ac78b58ec48ca877f` |

## Main camera to Desk View and back

A V4L2 NV12 format request for 4032×3024 on `apple-isp` returned 3040×2880. Both `apple,center-stage` and `apple,camera-indicator` were present on the live ISP node. The installed framing package was `0.1.0-16.fc45`. Each stream closed before the next one opened. No frame data was retained.

| Order | Node | Negotiated NV12 size | Bytes per line | Frames discarded |
| --- | --- | --- | ---: | ---: |
| 1 | /dev/video0 | 3040×2880 | 3072 | 20/20 |
| 2 | /dev/video1 (Desk View) | 1920×1440 | 1920 | 20/20 |
| 3 | /dev/video0 | 1920×1080 | 1920 | 20/20 |

```sh
v4l2-ctl -d /dev/video0 --try-fmt-video=width=4032,height=3024,pixelformat=NV12
stream() {
    timeout 13 v4l2-ctl -d "/dev/video$1" --set-fmt-video="width=$2,height=$3,pixelformat=NV12" \
        --get-fmt-video --stream-mmap=4 --stream-count=20 --stream-to=/dev/null
}
stream 0 3040 2880
stream 1 1920 1440
stream 0 1920 1080
```

The kernel logged `capture_privacy: mode 1 (strict), style auto, panel off: revoke, camera: auto`. Indicator ownership was `kernel` on eDP and `none` on both video nodes. This run checks policy and capture. The [visual LED result and resume tests](20261215-edge-07adaadd-wowl-privacy-aop.md) are from earlier runs. [Center Stage](https://github.com/aurora-silicon/linux/issues/4398) remains partial pending moving-face tracking with the camera uncovered.

## Codec checks

```sh
set -o pipefail
ffmpeg -v error -f lavfi -i testsrc=duration=0.5:size=640x360:rate=24 \
    -c:v prores_ks -profile:v 3 -pix_fmt yuv422p10le -movflags frag_keyframe+empty_moov -f mov - |
    gst-launch-1.0 -q fdsrc fd=0 ! qtdemux ! v4l2proresdec ! fdsink fd=1 | wc -c
for codec in h264 jpeg; do
    if [ "$codec" = jpeg ]; then format=mjpeg; else format=h264; fi
    gst-launch-1.0 -q videotestsrc num-buffers=15 ! video/x-raw,format=NV12,width=640,height=360,framerate=30/1 ! "v4l2${codec}enc" ! fdsink fd=1 |
        ffprobe -v error -f "$format" -count_frames -show_entries stream=codec_name,width,height,nb_read_frames -i pipe:0
done
```

The V4L2 ProRes decoder emitted 5,529,600 bytes. FFprobe counted 15 H.264 and 15 MJPEG frames, both 640×360. The checks cover decode output and encoded frame counts. They do not compare image quality.

## Performance counters and AES

The system reported CPUs 0–9 online and `apple_t8132_pmu` registered. Running `taskset -c "$cpu" perf stat --no-big-num -x, -e cycles,instructions -- true` for each CPU below returned both events at 100% running time.

| CPU | Cycles | Instructions |
| --- | ---: | ---: |
| 0 | 498,936 | 1,403,294 |
| 9 | 476,818 | 1,376,576 |

In `/proc/crypto`, `ctr-aes-apple-sio`, `cbc-aes-apple-sio` and `ecb-aes-apple-sio` each reported priority 150 and a passed kernel self-test. No throughput claim.

## USB and saved-state checks

The driver symlinks under `/sys/bus/platform/devices/` resolved to `dwc3-apple` for both `402280000.usb` (runtime suspended) and `40a280000.usb` (active). Only eDP was connected. DP-1 through DP-4 were disconnected and no Type-C partner exposed an FF01 SVID. No role swap or replug was attempted. The [USB transfer tests](20261214-edge-735485e6-usb-host-device.md) and [boot keyboard failure](20261216-boot-kbd.md) remain separate.

The running image matched the saved default. The kernel and Stage 2 digests matched before and after each run. No trial marker was present on the final check. Boot success was 1, the next entry was empty, SELinux was enforcing and zero units failed. The kernel journal contained zero errors from 13:14:45 UTC on 16 December through the final check.

### Direct USB2 port wiring

On the same saved boot, a second read-only check followed each controller's
`resets` and `phys` properties under `/proc/device-tree/soc`. Both enabled
controllers had `dr_mode = "otg"`, `usb-role-switch` and
`role-switch-default-mode = "host"`. The first PHY specifier selected USB2
on the same provider as the reset. Neither controller had a fixed hub child
or a corresponding PHY port 1 endpoint.

| Linux controller | Reset and USB2 provider | DWC3 core bytes | USB2 bytes | PIPE handler bytes |
| --- | --- | ---: | ---: | ---: |
| usb@402280000 | phy@402a90000 | 52,480 | 16,384 | 16,384 |
| usb@40a280000 | phy@40aa90000 | 52,480 | 16,384 | 16,384 |

The named ranges come from `reg` indexed by `reg-names`. Both controllers
were bound to `dwc3-apple`. Kernel and Stage 2 hashes matched before and
after. This checks the live Linux device tree only. The
[U-Boot keyboard failure](https://github.com/aurora-silicon/u-boot/issues/126)
still needs a separate boot and keyboard test on both ports.
