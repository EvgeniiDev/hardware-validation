# J293 read-only SEP identity inspection

The [Debian #182 contributor](https://github.com/aurora-silicon/debian-aurora/pull/182) ran two functions from [cd87cae2cf427b34fc7079cdb08bec5a676ecc9e](https://github.com/aurora-silicon/debian-aurora/commit/cd87cae2cf427b34fc7079cdb08bec5a676ecc9e) on an M1 MacBook Pro (J293) running Omarchy. The system loaded `apple_sep` through modprobe.

- `source()` returned `chosen`.
- `parameters()` processed the live `modprobe -c` output, including nine options lines, without error. It found no explicit identity parameters.

The contributor did not run `main()` or change the ESP. Debian Aurora, explicit identity parameters and file writes remain untested on this machine.
