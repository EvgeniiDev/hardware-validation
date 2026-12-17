# J616C render pool trial before rebase

The [Linux #6781 contributor report](https://github.com/aurora-silicon/linux/pull/6781) covers a 32-core M4 Max on firmware 26B123. The tested kernel used main `2d2a5b8` with #6717, #6718, #6712, #6569, #6754 and #6761, plus the render pool change. The author reported a compile check only for rebased head `eeb8f61c6e17bc0b005364deb97f64a55f7d091c`.

| On the earlier stack | Reported result |
| --- | --- |
| Logged-in Hyprland with the Vulkan Android Roblox client and special workspace toggles | No recurrence of the [#6766 restart](https://github.com/aurora-silicon/linux/issues/6766) |
| Five parallel gpubench-vk cases alongside a GL client for 90 and 30 seconds | Valid CRCs, zero GPU kernel messages and zero bad pixels |
| Two deep sleep cycles | GPU resumed and rendered after each wake |

These runs do not demonstrate recovery from an actual firmware restart. They do not validate the rebased head or another GPU family.
