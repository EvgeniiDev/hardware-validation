# J316s GPU and video encoder trials on firmware 27.2

The M1 Pro ran two separate one-shot boots on 14 December 2026. The saved kernel `8b06c2bae9f9` still has the [GPU and encoder failures](https://github.com/aurora-silicon/linux/issues/6031). These trials do not change its grades.

## GPU

[Linux #6034](https://github.com/aurora-silicon/linux/pull/6034#issuecomment-7673499275) ran at `7a018115ae9344264964d7fbcc2b1d8d0677dc72` with [Aura #831](https://github.com/aurora-silicon/aura/pull/831#issuecomment-7673498979). The Stage 2 binary reported `60f5fa22`. The tester identified `5259b709d20d` as the equivalent revision with added host tests. Neither forward merge (`8d4d2eaa7262`, `4694102ee349`) was in this trial.

The G13S registered all 16 cores. Surfaceless OpenGL reported 4.6. Vulkan passed 8/8 smoke cases and 4/4 simple draw cases. The compute filter selected zero cases. The standalone connector check could not find a suitable connector.

Of 39 gpubench-vk records, 38 reported success and one skipped concurrent compute and rendering. The median wake latency was 568.5 microseconds across 40 samples. No GPU fault was recorded. The kernel reported a taint mask of 4 and two Thunderbolt lane initialization timeouts. SELinux was enforcing and zero units failed.

## Video encoder

[Linux #6035](https://github.com/aurora-silicon/linux/pull/6035#issuecomment-7673887168) reports the tested changes at `141847e9c0c02fc590b9c36494359407f014626f`. The log identifies kernel build 3, `7.3.0-aurora-t6000ave272`. The trial image contains the updated J316s device tree with both dart and dapf resources. The earlier build 2 manifest at `9549db4e07c4` does not describe this trial. The source revision comes from the tester's report.

The encoder registered at /dev/video18. Both H.264 and HEVC encoded and decoded 60/60 frames at 720p30, then 60/60 each at 1080p30 after runtime suspend. The device returned to suspended state after restart. The log shows no encoder or DART fault. SELinux was enforcing and zero units failed.

## Local capture digests

| Log | SHA-256 |
| --- | --- |
| j316s-gpu-extended-272.log | `9a7113e2fe6dc553a28053a03b08dd0a8f5c24f30a9fe9e8035cd50a7d2733fc` |
| j316s-gpu-smoke-272.log | `51fcfeee0bf2f9784d4c16e8d0814eac030dad5d5e865671e7a15b576c606772` |
| j316s-gpubench-vk-272.log | `9204556bdf0cf9b01bb09c111303dd0d80177e48e457683be822d17984145027` |
| j316s-ave-smoke-272.log | `722dde887b7b9829f287225536bdd57f084e008006a41bd0bb42155a3b0f7293` |
