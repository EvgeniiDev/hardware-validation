# J413 M2 Air on 27.2, Aurora repeat 2

**Failed during glmark2.** On 17 December 2026 the [same Aurora kernel](https://github.com/aurora-silicon/hardware-validation/blob/358be8a1a50f516b1cebdae8d9b2e9776222ee71/evidence/j413/20261217-m1m2-ab-armB6Rrtb-aurora-4f978cfe-fail.md) completed all 132 Vulkan measurements this time. The failure moved to hardware GL. The [Asahi control](https://github.com/aurora-silicon/hardware-validation/blob/33fceb85f6da3b98175ee5e74dfbe291fba4200b/evidence/j413/20261217-m1m2-ab-armA6Rrtb-asahi-f8f4db5e.md) finished three runs using the same RTB-1 Mesa build.

- Trial 49c1162e, [Linux 4f978cfe](https://github.com/aurora-silicon/cloud-build/actions/runs/49809576021) with kernel 9d1ce3a9 and drm_aurora.ko 420cc849 verified live. Tier 3 firmware 27.2, G14G, DRM aurora-agx. Borealis and GL reported git-64e8a270a7 from overlay dbe40f33. The panel and keyboard stayed dark. No sleep or audio test.
- Initrd udevd used 1.742 seconds of CPU, with 0.934 seconds to settle and 2.636 seconds to switch root. The saved boots on either side used 1.705 and 1.779 seconds of udevd CPU.
- Three tiler runs and 42 GL measurements passed. The first glmark2 scene, build with use-vbo=false, reported EIO. The kernel logged an RTKit crash at 632.915 seconds and fail-stop at 632.970 seconds. One command was in flight on event 2, ASID 0. Discard all mark scores. No CTS results.
- Stopped the benchmark. The wrapper log ended at abort after the unit disappeared. Verified quiescence separately, pulled and checked all 21 output files against remote SHA-256 before cleanup.
- Restored 7.3.0+ on 133b421c with saved files and Stage 2 matching, no trial files, boot success set, next entry empty, enforcing SELinux and zero failed units.

This was a diagnostic one-shot for [linux #6465](https://github.com/aurora-silicon/linux/pull/6465). The GPU cutover remains blocked.
