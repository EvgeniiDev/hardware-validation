# J715: owner checks on Omarchy edge, linux-aurora 7.3.0.aurora18-2 (I/O, audio, sleep)

MacBook Air 15-inch, M4 (Mac16,13, `J715`, T8132). macOS stub 26.6.2. Same install, kernel
and Aura as [the baseline note](20261218-omarchy-edge-aurora18.md): `linux-aurora`
7.3.0.aurora18-2 (`7.3.0-18-2-ARCH`, omacom/linux-aurora `18caeca80831` = aurora-silicon/linux
main `1ade2939537b` + Omarchy's carries), Aura `1.0.0b21-69-g8785b07e`, the kernel's own
`t8132-j715.dtb`, default Omarchy command line. Also `aurora-audio` 4.1.aurora5-1,
`speakersafetyd` 3.0.0-1, Mesa 27.0.0-devel (git-3373905f2d).

Owner runs on 2026-12-18 (01:58Z, 02:11Z, 02:34Z), on AC, from a terminal in the Hyprland
session. Recordings went to `/dev/shm` and were deleted; only levels are given.

## Working rows

- **Sleep (s2idle) + wake:** one cycle with `rtcwake -d rtc1 -m freeze -s 30` (rtc1 =
  apple-pmu-rtc): `PM: suspend entry (s2idle)`, `PM: suspend exit` 31 s later, woken by the
  RTC. Before and after: Wi-Fi connected, Bluetooth powered, eDP-1 on, the three Apple MTP
  input devices present; the owner confirmed the screen, keyboard and trackpad came back.
  One cycle only.
- **Bluetooth:** hci0 powered; a 10 s scan saw 32 devices. A pair of Bluetooth earbuds
  connected and appeared as a `bluez_output` sink; a 2 s test tone played to it was heard by
  the owner. The earbuds' microphone also appeared as a source.
- **USB-C data:** a USB 3 NVMe enclosure (JMS583, 152d:0583) on a Thunderbolt cable
  enumerated on both ports at 5000 Mbit/s (`new SuperSpeed USB device ... using xhci-hcd`);
  the typec port of the used side switched to data role host with a partner each time.
  No dwc3/xhci/typec errors. Not tested: 10 Gbit/s (the link came up at 5000), USB4 and
  Thunderbolt. (An earlier run with another cable linked at 480 Mbit/s; that cable was the
  limit.)
- **External display:** a USB-C DisplayPort monitor came up as DP-1 at 2560x1600@59 beside
  eDP-1, and the owner saw the desktop on it; after unplugging, eDP-1 only. One monitor,
  one port.
- **Headphone jack:** plugging wired headphones created `platform-sound-jack` Headphones and
  Headset sinks/sources and WirePlumber switched to them. The owner heard music through the
  headphones. The headset mic recorded speech at -27.1 dBFS RMS (peak -6.4).
  High-impedance headphones were not tested.

## Partial rows

- **Microphones:** built-in capture works: the `effect_output.j715-mic` source read
  -66.3 dBFS RMS when quiet and -32.4 dBFS while the owner spoke (peak -11.7). Two sources
  are offered (`effect_output.j715-mic`, "MacBook Microphone (Mono)", and
  `omarchy_asahi_mic`); the HQ-default / LP-hidden arrangement in the row title was not
  checked.
- **GPU** (update of the baseline row): GLES 3.2 now also checked, over surfaceless EGL
  (`Apple M4 (G16G B0)`, Mesa 27.0.0-devel): a clear and a full-target triangle read back
  exactly, and a heavy fragment shader ran for 5.0 s (105 draws, slowest 48 ms, results
  correct, `glGetError` 0). Still not shown: the GPU clock, and desktop GL.
- **Camera:** in Google Meet (browser, through PipeWire's V4L2 source "MacBook Air Camera
  (V4L2)" on `/dev/video0`, `apple-isp`) the owner saw the camera image, and the camera light
  was on while in use. A direct V4L2 client did not work: `ffmpeg -f v4l2` on `/dev/video0`
  timed out (30 s) for NV12 1280x720, YUYV 1280x720 and NV12 1920x1080, even
  `-list_formats` returned nothing in 15 s, the light stayed off, and the kernel logged
  nothing; no other process held the node afterwards. Cause unknown.

## Not recorded

- **Deep sleep:** `/chosen` carries the CTXR exec window, the S2R mailbox and the halted DAPF
  handoff, and `apple-sleep` reports deep sleep as the default; no deep cycle was run.
