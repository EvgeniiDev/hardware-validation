# J413 M2 Air on firmware 27.2, Asahi control for hardware GL

On 17 December 2026 the [Asahi control](https://github.com/aurora-silicon/cloud-build/actions/runs/49825629839) completed three off-screen glmark2 runs on the Apple M2 G14G B0 without a GPU fault or crash. This was a diagnostic one-shot for [linux #6465](https://github.com/aurora-silicon/linux/pull/6465), with no release credit.

- Linux f8f4db5e2bb4ffeff28de34e0153f06d4f5f1a1f, 7.3.0-asahi-g14ab6r. The archive digest began 23d791f2. The staged and live kernel and drm/asahi module matched 49e01c39 and c6ebb94f. DRM name aurora, firmware 27.2.
- [Mesa 64e8a270a705](https://github.com/aurora-silicon/mesa/commit/64e8a270a70550f285b059c0f15790ddab4cf34b), F45 overlay dbe40f33. Borealis and hardware GL 4.6 both reported git-64e8a270a7. The same display-off suite ran with timestamps enabled and the panel and keyboard dark.
- Trial dc27dc8d used 1.773 s of initrd udevd CPU, 1.005 s to settle and 2.587 s to switch root. The surrounding saved boots used 1.661 and 1.594 s of udevd CPU.
- gpubench-vk returned 114 successful samples and 18 skips on a single queue. All 42 GL samples and three render.tiler runs passed. At 1920 by 1080 glmark2 finished all 33 scenes three times with scores 1924, 1935, 1867. vkmark scored 1999, 2034, 1809.
- All 624 pinned cases accounted for. Vulkan returned 458 passes and 38 unsupported. The original GLES loader could not find libEGL.so. The separate run on the same boot added the glcts library directory and used the same 128 cases and overlay. It returned 127 passes and one compatibility warning on multisample wide lines. The extra 8 timestamp tests passed. Auxiliary EGL X11 checks had no display and received no credit.
- The broad health filter counted 13 unrelated boot lines matching default or RAID recovery. The two AVCs were hostnamed and power-profiles. The GPU fault check was clean.

After the test, the saved 7.3.0+ boot fda7f828 had boot success set, no next entry, enforcing SELinux and zero failed units. Stage 2 dev-8785b07e4bf4 and the saved kernel, initramfs, GPU module and boot entry matched the baseline. The trial files were removed.
