# K114s (Apple M5 Pro, G17S B1) — Mesa PR #2639 flat-shaded / BFC0 UVS layout

- **PR / head:** `aurora-silicon/mesa#2639` (`8590b3b50fa67071f603d64ac59b872628af0197`, Fixes `#2637`)
- **Overlay build:** `aurora-silicon/mesa` `overlay-build.yml` run `49148649840` (`mesa-overlay-8590b3b50fa6-fc44-aarch64.tar.zst`, SHA256 `fc59cf82722f9200756e42aab4c272eca71c4606055635c42353f88cdad87c64`)
- **Loaded driver:** Asahi Gallium (`libgallium-27.0.0-devel.so` SHA256 `0e780b558da268ccdb08ddd759f092a76ad3209d09af369dd3a24479664c7348`, `dri/libdril_dri.so` SHA256 `7afb730c8feb6ac593d553b80a5a992cb690474d660d0ca63a14ae0000988b38`, `GL_RENDERER: Apple M5 Pro (G17S B1)`, `GL_VERSION: 4.6 (Compatibility Profile) Mesa 27.0.0-devel (git-8590b3b50f)`)
- **Host / Kernel:** K114s (`Apple M5 Pro`, `G17S B1`, AGX3C), `7.3.0-735485e60c8c-49092825627.1-aurora-edge`, `SELinux=Enforcing`, `failed_units=0`, `dmesg` GPU fault lines `0 -> 0`
- **Mode:** Saved-only silent headless EGL/OpenGL 3.0 Compatibility Profile FBO readback (`repro_2637`, `MESA_LOADER_DRIVER_OVERRIDE=asahi`, `MESA_SHADER_CACHE_DISABLE=true`, `LIBGL_DRIVERS_PATH` + `LD_LIBRARY_PATH` pinned to staged overlay), zero reboots, zero installs

## Regression Control (`repro_2637`, 8 pixel checks across 5 cases; M5 `g17g_link_uvs = true`)

| Check | Expected RGBA | Stock (`git-e186063e44`) | PR `#2639` (`git-8590b3b50f`) |
|---|---|---|---|
| `case1_smooth_uv_and_colb` (`GL_SMOOTH`, `COL0` + `v_uv`) | `(191,128,105,255)` | `(191,128,105,255)` PASS | `(191,128,105,255)` **PASS** |
| `case2_flat_gl_Color` (`GL_FLAT`, same linked program, `#2637`) | `(255, 64, 58,255)` | `(255, 64, 58,255)` PASS | `(255, 64, 58,255)` **PASS** |
| `case2_flat_v_uv_and_colb` (`GL_FLAT`, same linked program, `#2637`) | `(191,128, 58,255)` | `(191,128, 58,255)` PASS | `(191,128, 58,255)` **PASS** |
| `case3_bfc_unread_smooth_v_uv` (`GL_SMOOTH`, `TWO_SIDE` off, `BFC0` written) | `(191,128,105,255)` | `(191,128,105,255)` PASS | `(191,128,105,255)` **PASS** |
| `case4_twoside_smooth_back_col` (`GL_SMOOTH`, `TWO_SIDE` on, back face) | `( 32,159, 96,255)` | `( 32,159, 96,255)` PASS | `( 32,159, 96,255)` **PASS** |
| `case4_twoside_smooth_v_uv` (`GL_SMOOTH`, `TWO_SIDE` on, back face) | `(223, 32, 96,255)` | `(223, 32, 96,255)` PASS | `(223, 32, 96,255)` **PASS** |
| `case5_twoside_flat_back_col` (`GL_FLAT`, `TWO_SIDE` on, back face) | `( 32,159, 96,255)` | `( 32,159, 96,255)` PASS | `( 32,159, 96,255)` **PASS** |
| `case5_twoside_flat_v_uv` (`GL_FLAT`, `TWO_SIDE` on, back face) | `(223, 32, 96,255)` | `(223, 32, 96,255)` PASS | `(223, 32, 96,255)` **PASS** |
| **Summary** | **8/8** | **8/8 PASS, 0 FAIL** | **8/8 PASS, 0 FAIL** |
