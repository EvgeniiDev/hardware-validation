# J413 (MacBook Air 13" M2) — GDM Login Greeter 2x Scale & Split Notch Topbar Check

- **Date**: 2026-12-14
- **Board**: `j413` (`T8112`, MacBook Air 13" notch `2560x1664`)
- **Kernel**: `7.3.0-735485e60c8c-49092825627.1-aurora-edge` (`735485e60c8c`)
- **Aura**: `dev-048369eb64c8`
- **Desktop**: Fedora 45, `gnome-shell-51.1-1.fc45.aurora13`, `aurora-gnome-topbar-44-72` (`rpm -V aurora-gnome-topbar`: clean, 0 diffs)
- **Boot ID**: `ed13d803-e28b-4da9-bbde-ff78a148f381` (`SELinux Enforcing`, `0` failed units, `next_entry` empty)

## Result

- **Physical photo check (Ryan, 2026-12-14 14:13 AEDT)**: **PASS** — GDM login greeter confirmed at **2.0x scale** with `'Dec 14 [notch] 2:12 PM'` split cleanly around the notch and status icons on the right.
- **Live session & DRM readback (pre- and post-photo verified at 12:57–14:13 AEDT)**:
  - Active `seat0` Wayland `gdm-greeter` session (`PowerSaveMode=0`, eDP-1 connected and enabled).
  - Mutter `DisplayConfig.GetCurrentState`: `logical=[(2.0, True, ['eDP-1'])]` (`/var/lib/gdm/seat0/config/monitors.xml` synced).
  - `/sys/class/drm/card1-eDP-1/cutout_geometry`: `2560 1664 1125 0 310 58 0 20 64`.
  - `aurora-topbar@aurorasilicon.org`: `state=1.0`, `error=''`, loaded from `/usr/share/gnome-shell/extensions/aurora-topbar@aurorasilicon.org`.
