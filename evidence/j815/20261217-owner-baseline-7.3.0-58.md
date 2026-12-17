# J815 — owner baseline on Aurora 45 / kernel 7.3.0-58

MacBook Air 15-inch, M5 (Mac17,4, `J815`, T8142, G17G). macOS 27.2.1 (26B131) kept alongside.

Software under test: Aurora Fedora Remix 45, `kernel-aurora-core` 7.3.0-58.fc45.aurora
(linux pin `5c54ae5ad223`, #: 7.3.0-58 in the Fedora Aurora spec), `aura-1.0.0~b20-2.fc45`
(Aura 1.0.0b20), `uboot-aurora-2026.07-19.fc45`, `aurora-wifi-firmware`
0.3-6.20261205git28e555818bb2; desktop **niri 26.04** (Wayland), power profile `power-saver`.

This receipt covers what was exercised on 2026-12-17 and the awake-idle power baseline of the
same day. It is not a full checklist pass: 69-row board stays mostly untested.

## Working rows

- **Boot to desktop**: cold boot from macOS 27.2.1 (stub 27.2) into niri Wayland desktop;
  `systemctl --failed` empty for both system and user manager. Two user sessions
  (greeter + graphical desktop) came up normally.
- **Internal display + brightness**: eDP-1 `2880x1864@60` (Apple Panel, 326x211 mm);
  `brightnessctl` 55/250/500 of 500 (11 / 50 / 100 %) set and read back through the
  DCP backlight; `niri msg action power-off-monitors` / `power-on-monitors` (DPMS off/on)
  worked repeatedly. SMC Total System Power follows brightness: 0.676 W screen off,
  2.65 W at 55/500, 5.63 W at 250/500, 9.63 W at 500/500 (screen on, black wallpaper,
  all apps closed; see power section).
- **Power profiles**: `powerprofilesctl list` shows `performance` / `balanced` /
  `power-saver` driven by `platform_profile`; all three were switched and read back
  (`powerprofilesctl set ... && get`). Screen-off idle is the same within noise in all
  three: 0.642 W (power-saver, 2 windows), 0.654–0.667 W (balanced, 2),
  0.648–0.654 W (performance, 2).
- **CPU frequency scaling**: `apple-cpufreq`, governor `schedutil`; two policies,
  policy0 max 4464 MHz, policy1 max 2964 MHz; current frequency scaled with load and
  profile (e.g. 1608 / 972 MHz idle; policy0 2508 MHz after `performance`).
- **CPU idle states**: `apple_idle` driver; cpu0 exposes state0 and state1, both `WFI`,
  latency 1 us each (no deeper state exposed); usage/time counters advance
  (e.g. state1 usage 402992, time 4748385480 us at readout).
- **Wi-Fi (N1, centauri)**: `wlp1s0f0` associated to the 5 GHz AP 5 GHz channel 36
  (5180 MHz, 160 MHz), rx 936 Mb/s; power save on; whole session ran over this link
  (SSH). With a detached script `nmcli radio wifi off` → Wi-Fi dropped → after 360 s
  `nmcli radio wifi on` → the saved connection re-associated automatically and SSH
  returned. Wi-Fi contributes below the measurement resolution to screen-off idle:
  0.639 W with radio off vs 0.642 W with it on.
- **Input**: `/proc/bus/input/devices` lists `Apple MTP keyboard`, `Apple MTP multi-touch
  Force Click`, `Apple MTP multi-touch`; internal keyboard and trackpad were used for
  login and the whole desktop session.
- **Deep sleep**: `/sys/power/mem_sleep` is `s2idle [deep]` (deep is the default).
  `systemctl suspend` entered deep sleep (`PM: suspend entry (deep)` in the journal):
  a 20-minute sleep resumed by a key press, and a short sleep in the calibrated run
  resumed as well; Wi-Fi re-associated after resume; `systemctl --failed` still empty.
  Screen-off idle after one wake: 0.700 W vs 0.650 W before that sleep (+0.05 W).

## Awake-idle power baseline (owner, 2026-12-17)

Method: on battery (no charger, no USB-C device attached), lid open, Wi-Fi associated,
all GUI applications closed, black wallpaper (2880x1864 PNG, `swaybg -i`; `swaybg-wallpaper`
stopped), `aurora-display-light` (ambient brightness daemon) stopped and brightness fixed
with readback (500 / 250 / 55 of 500), profile `power-saver`, 10 s settle, two windows
of 120 s (off: 180 s); median shown. Meters: `macsmc_hwmon/power1_input`
(SMC Total System Power, PSTR) and `macsmc_battery` current_now x voltage_now; the two
agree within 1-2 % except at the lowest reading (0.676 vs 0.664 W).

| State | Total System Power | Battery I x V |
|---|---:|---:|
| Screen off (DPMS off) | 0.676 W (0.664-0.724) | 0.664 W |
| Screen on, brightness 55/500 (11 %) | 2.650 / 2.639 W | 2.638 W |
| Screen on, 250/500 (50 %) | 5.632 / 5.629 W | 5.620 W |
| Screen on, 500/500 (100 %) | 9.639 / 9.627 W | 9.625 W |

Same machine, macOS 27.2.1 (26B131), same conditions (black wallpaper, auto-brightness
off, all apps closed, battery, black background; `InstantAmperage x Voltage`, 2x90 s after
90 s settle): screen off 0.194 W; 100 % 9.511 / 9.476 W; DisplayServices 0.5 ->
3.434 / 3.424 W; 0.11 -> 1.293 W. At true maximum brightness the two systems are within
~1.5 % (9.63 vs 9.48-9.51 W); the **screen-off idle gap is 0.676 W vs 0.194 W (~3.5x)**.
Intermediate OS brightness scales are not comparable in nits (macOS 0.5 is not Linux
250/500), so only "off" and "maximum" are apples-to-apples. Note: with macOS
auto-brightness left on, the same "1.0" readback gave 6.5 W instead of 9.5 W (it dims
effective light), which had initially looked like a much larger macOS advantage.

## Notes / reproducibility caveats

- `aurora-display-light` follows the ambient light sensor and changed brightness by itself
  (55/500 at 19.7 lux before; 65/500 at 69.7 lux after a later boot). It was stopped for
  the power runs and restored afterwards.
- On this install `swayosd-server` was started twice: by niri `spawn-at-startup` and by a
  user systemd unit in `~/.config/systemd/user/`; the unit failed with "An instance of
  SwayOSD is already running!" and restarted every ~2.5 s (351 restarts in 45 min),
  costing ~0.05-0.10 W idle. The niri-spawned server also did not own the
  `org.erikreider.swayosd-server` D-Bus name, so `swayosd-client` (brightness/volume OSD)
  could not reach it. Fix: keep the systemd unit (it owns both names), comment out
  `spawn-at-startup "swayosd-server"` in niri config (backup kept). With the loop gone,
  screen-off idle is 0.676 W (was 0.768-0.774 W while the unit was restarting).
- Kernel log shows the usual RTKit/DCP syslog chatter on brightness changes; no crash
  or failed unit was seen in the session.
