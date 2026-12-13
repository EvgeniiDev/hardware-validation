# Fleet Trial: `fedora-aurora#778` (`aurora-flatpak-gl` Aurora Driver Priority & User Erase Cleanup)

- **Date**: 2026-12-14
- **PR**: `aurora-silicon/fedora-aurora#778` at exact head `a4ba066e7bc238a56c6f943488d4868718f7196c`
- **PR comment**: https://github.com/aurora-silicon/fedora-aurora/pull/778#issuecomment-7679426184
- **Trace archive**: `traces/gpu/20261214-gx-rows-fedora778/`

## Hardware Results (Zero-Reboot Native aarch64)

| Machine | SoC | Kernel | Result | Key Observations |
|---|---|---|---|---|
| `J616s` (MacBook Pro 16-inch, M4 Pro) | `T6040` | `7.3.0-735485e60c8c-49092825627.1-aurora-edge` | PASS | Flatpak 1.18.6, Python 3.15.2, `bash -n`, `py_compile`, 5-suite `unittest` (`test_check_basics`, `test_flatpak_gl*`) 118 OK (4 skipped, 0 fail, 11.142s) |
| `J700` (MacBook Neo) | `T8140` | `7.3.0-735485e60c8c-49092825627.1-aurora-edge` | PASS | Flatpak 1.18.6, Python 3.15.2, `bash -n`, `py_compile`, 5-suite `unittest` 118 OK (4 skipped, 0 fail, 11.929s) |
