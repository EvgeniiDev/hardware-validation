# J413 M2 Air on firmware 27.2, Aurora epilogue control E6R

**The GPU crashed in the first glmark2 scene, as it did on [B6R](https://github.com/aurora-silicon/hardware-validation/blob/67048d082ab7cdf007e940d3304894ead81d31b0/evidence/j413/20261217-m1m2-ab-armB6Rrtb-r3-aurora-4f978cfe-fail.md).** E6R is the epilogue control for the [linux #6465](https://github.com/aurora-silicon/linux/pull/6465) bisect. It ran the full B6R workload and did not avoid the crash.

- Trial f57d8661 ran [Linux 54fb6de3](https://github.com/aurora-silicon/cloud-build/actions/runs/49916924609), 7.3.0-aurora-g14ae6r. Live kernel a3c9ccdc and drm_aurora.ko c5b9a3d2 matched the artifact. The driver reported aurora-agx on G14G B0. Borealis and hardware GL both reported git-64e8a270a7 from overlay dbe40f33.
- Initrd udevd used 1.707 seconds of CPU. Settle took 0.957 seconds and switch root finished at 2.626 seconds. The saved boot before used 1.700 seconds.
- All 132 Vulkan measurements, 42 GL measurements and three tiler runs succeeded. The kernel reported an RTKit crash at 668.210 seconds, then GPU work failed with EIO (one command in flight on event 2, ASID 0) and fail-stop at 668.263 seconds, during glmark2 build:use-vbo=false. No valid mark scores or CTS results.
- The watcher stopped the benchmark. Verified 21 files against remote SHA-256 before removing the run directory.
- Restored 7.3.0+ on 9506750c with matching saved files and Stage 2, no trial files, boot success set, no next entry, enforcing SELinux and zero failed units. Panel and keyboard dark. No sound or sleep test.
