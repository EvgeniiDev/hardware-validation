# Fleet Trial: `debian-aurora#97` (`aurora-system-fixes` 1.17 Chromium VA-API & mpv hwdec)

- **Date**: 2026-12-14
- **PR**: `aurora-silicon/debian-aurora#97` at exact head `91b895604c1a61be4ad2c7751cb6618a3f36d615`
- **PR comment**: https://github.com/aurora-silicon/debian-aurora/pull/97#issuecomment-7679166268
- **Trace archive**: `traces/codec/20261214-gx-rows-debian97/`

## Hardware Results (Zero-Reboot Native aarch64)

| Machine | SoC | Kernel | Result | Key Observations |
|---|---|---|---|---|
| `J700` (MacBook Neo) | `T8140` | `7.3.0-735485e60c8c-49092825627.1-aurora-edge` | PASS | `bash -n 90-aurora-vaapi`, `py_compile`, `unittest -v tests/test_media_hw_offload.py` 3/3 OK (0.005s), live V4L2 `video10=avd`, `mpv.conf` `hwdec=auto-safe` |
| `J413` (MacBook Air 13-inch, M2) | `T8112` | `7.3.0-735485e60c8c-49092825627.1-aurora-edge` | PASS | `bash -n 90-aurora-vaapi`, `py_compile`, `unittest -v tests/test_media_hw_offload.py` 3/3 OK (0.003s), live V4L2 `video14=apple-ave`, `mpv.conf` `hwdec=auto-safe` |
