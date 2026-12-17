# J516c Vulkan device loss with vertex clustering enabled

The [hardware report on Linux #6730](https://github.com/aurora-silicon/linux/pull/6730#issuecomment-7813160222) records a **failed** headless vertex run on the M3 Max MacBook Pro (J516c, T6031, G15C B2) with a macOS 27.2 stub (`26B123`). The report was posted on 18 December 2026 AEDT.

| Trial field | Reported value |
| --- | --- |
| Linux commit | [30b8cab5acb17e07565abeb4cdebeb29488ca2bb](https://github.com/aurora-silicon/linux/commit/30b8cab5acb17e07565abeb4cdebeb29488ca2bb) |
| Kernel release | `7.3.0-lab30b8cab5-fa46` |
| Build and job | `b1218-023353-243e` and `j1218-023635-1ca4` |
| Vertex clustering | `g16_vertex_clustering=1` |
| Aura version | Unreported |

`vkmark --winsys headless --size 1920x1080 -b vertex:duration=5.0` aborted after 2,918 ms with exit status 134 and `ErrorDeviceLost`. The kernel reported a client I/O error at `g16/recovery.rs:491` with four flights in progress. The Omarchy Vulkan benchmark encountered the same fault with three flights on the same boot.

The [later stamp-wrap change](https://github.com/aurora-silicon/linux/commit/3d0857fbf65459b73aeaaee9ce3dda7534e472c3) needs its own trial. This receipt covers only the earlier experimental build. The default-install GPU and Geekbench ratings remain unchanged.
