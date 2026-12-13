# Fleet · Fedora Aurora #793 two-family native aarch64 verification

Two-family zero-reboot native aarch64 verification of [fedora-aurora#793](https://github.com/aurora-silicon/fedora-aurora/pull/793#issuecomment-7678522140) (`c59006dc4984d1cd2afb8f45686f439cb6aa39b9`, `aurora-gnome-topbar: sync user monitors.xml to GDM login screen (44-72)`, source tarball SHA-256 `29721160d373f9358fd3b7bb9682595db0db5610c43ff6bb9f935eb3b3fed2b2`). Installed-system grades remain unchanged.

| Board | SoC | Kernel | Runtime | Checks | Result |
| --- | --- | --- | --- | --- | --- |
| J700 | T8140 | `7.3.0-735485e60c8c-49092825627.1-aurora-edge` | GNOME Shell 51.1 / Python 3.15.2 | `py_compile`, `unittest -v tests/test_gdm_monitors_sync.py` (3/3 OK, 0.013s), `aurora-gdm-monitors-sync --help` | PASS |
| J473 | T8112 | `7.3.0-735485e60c8c-49092825627.1-aurora-edge` | GNOME Shell 51.1 / Python 3.15.2 | `py_compile`, `unittest -v tests/test_gdm_monitors_sync.py` (3/3 OK, 0.017s), `aurora-gdm-monitors-sync --help` | PASS |

No live `/var/lib/gdm` files or boot state were modified; temporary test directories were removed on both machines.
