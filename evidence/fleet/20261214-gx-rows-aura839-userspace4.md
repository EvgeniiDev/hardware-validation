# Fleet Trials: `aura#839` Stage 2 + `alarm-aurora#368` + `fedora-aurora#795`

- **Date**: 2026-12-14
- **PRs covered**:
  - `aurora-silicon/aura#839` (`d2e0e75dae4e`; `#issuecomment-7681703251`, `traces/boot/20261214-gx-rows-aura839/`)
  - `aurora-silicon/alarm-aurora#368` (`0aa8331f4323`; `#issuecomment-7681255485`, `traces/gpu/20261214-gx-rows-alarm368/`)
  - `aurora-silicon/fedora-aurora#795` (`e33924439e02`; `#issuecomment-7681589018`, `traces/boot/20261214-gx-rows-fedora795/`)

## Hardware Results

| PR | Machines Tested | Result | Key Observations |
|---|---|---|---|
| `aura#839` (`d2e0e75dae4e`) | `J473` (`T8112`, `3aeb7d11`), `J316s` (`T6000`, `23fce7b1`) | PASS | Guarded Stage 2 `aura-try` (`NOKERN=1 KEEP_UNMATCHED=1`, no Stage 1/LocalPolicy change): `s2=1.0.0b21-gd2e0e75d`, `fail=0`, `oops=0` (`p3=2` on J473, `p3=5` on J316s), byte-identical restore |
| `alarm-aurora#368` (`0aa8331f4323`) | `J616s` (`T6040`), `J473` (`T8112`) | PASS | Zero-reboot native aarch64 check: 12/12 `bash -n`, 6/6 `py_compile`, 45/45 `unittest` OK (`0.620s`/`0.698s`), `validate-tree.py --help`, `0` failed units, `Enforcing` |
| `fedora-aurora#795` (`e33924439e02`) | `J473` (`T8112`), `J316s` (`T6000`) | PASS | Zero-reboot native aarch64 Fedora check: 84/84 `test_specs.py` OK (`4.946s`/`5.774s`), live `rsyslog.service` pre-fix `network-online.target` dependency verified, `0` failed units, `Enforcing` |
