# J413 M2 Air on firmware 27.2, Aurora Vulkan device loss

**Failed during the first gpubench-vk repetition.** On 17 December 2026 the same J413 that finished the [Asahi control](https://github.com/aurora-silicon/hardware-validation/blob/33fceb85f6da3b98175ee5e74dfbe291fba4200b/evidence/j413/20261217-m1m2-ab-armA6Rrtb-asahi-f8f4db5e.md) lost the GPU on [linux #6465](https://github.com/aurora-silicon/linux/pull/6465) with the same Mesa build and test inputs. This diagnostic one-shot has no release credit.

- [Kernel 4f978cfe](https://github.com/aurora-silicon/cloud-build/actions/runs/49809576021), 7.3.0-aurora-g14ab6r. Image 9d1ce3a9 and drm_aurora.ko 420cc849 verified live. Tier 3 firmware 27.2, aurora-agx 3.3.0. Borealis reported Apple M2 G14G B0 and git-64e8a270a7 from the same Mesa overlay dbe40f33.
- Boot e1040cda used 1.643 s initrd udevd CPU, 0.912 s to settle and 2.603 s to switch root. The surrounding saved boots used 1.594 and 1.705 s udevd CPU.
- At 196.562 seconds the Linux driver reported an RTKit coprocessor crash. At 196.591 seconds it reported EIO, ASID 0 and three commands in flight on event 2, then fail-stop. No final stamp values were logged.
- The first 22 Vulkan results were successful, through render.heavy geometry at 1080p depth 16. The first reported failure was render.pass_chain at depth 1. The output does not isolate the triggering command. No full repetition completed. GL, vkmark and CTS were never reached.
- Stopped the benchmark service, verified it had exited and its cgroup was gone. The automated pull was skipped because the unit was already gone. All eight output files were recovered on that boot, checked against remote SHA-256, and the test directory removed.

Restored the saved 7.3.0+ boot 83db788b, with no next entry, enforcing SELinux and zero failed units. Stage 2 dev-8785b07e4bf4 and the four saved files matched. The trial files were removed. The standard GRUB service marked the boot successful after 130 seconds.
