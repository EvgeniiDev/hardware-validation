# J413 M2 Air on firmware 27.2, Aurora control C6R (full workload)

**The GPU firmware crashed 60 seconds into the Vulkan rows.** C6R is the second control for the [linux #6465](https://github.com/aurora-silicon/linux/pull/6465) bisect. It ran the full [B6R](https://github.com/aurora-silicon/hardware-validation/blob/67048d082ab7cdf007e940d3304894ead81d31b0/evidence/j413/20261217-m1m2-ab-armB6Rrtb-r3-aurora-4f978cfe-fail.md) workload. Like the epilogue control [E6R](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j413/20261217-m1m2-ab-armE6Rrtb-aurora-54fb6de3-fail.md), it did not avoid the crash.

- Trial 3e2173da ran [Linux af60859b](https://github.com/aurora-silicon/cloud-build/actions/runs/49877119547), 7.3.0-aurora-g14ac6r. Live kernel 43513fe5 and drm_aurora.ko 1b2fea25 matched the artifact. The driver reported aurora-agx on G14G B0. Borealis reported git-64e8a270a7 from overlay dbe40f33.
- Initrd udevd used 1.746 seconds of CPU. Settle took 0.966 seconds and switch root finished at 2.623 seconds. The saved boot before used 1.754 seconds.
- Four Vulkan submit measurements succeeded. In the compute rows the kernel reported an RTKit crash at 215.548 seconds, then the firmware crash aborted in-flight fences, a compute wait on ASID 3 failed with EIO, and fail-stop came at 215.589 seconds. Every later Vulkan, GL and tiler row reported a lost device. glmark2 never ran.
- The watcher stopped the benchmark. Verified 21 files against remote SHA-256 before removing the run directory.
- Restored 7.3.0+ on dabf8498 with matching saved files and Stage 2, no trial files, boot success set, no next entry, enforcing SELinux and zero failed units. Panel and keyboard dark afterwards. No sound or sleep test.

An earlier C6R trial ran only the cold build:use-vbo=false scene and completed. A single scene does not reproduce the crash, so that trial is not a bisect result.
