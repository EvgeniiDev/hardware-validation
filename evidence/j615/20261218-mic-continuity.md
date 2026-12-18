# J615 microphone continuity on 18 December 2026

The saved Fedora 45 installation ran 7.3.0+ (07adaadd88ab), Aura dev-8785b07e4bf4, firmware 27.2 and SGV2 0.82. The processed microphone remains partial.

## Default configuration

A 48 kHz in-memory counter received 893,440 frames. During two muted, zero-input speaker cycles, the kernel granted and withdrew protection twice. Excluding startup, the counter detected the following runs of zero samples lasting at least 480 frames.

| Start frame | Zero frames | Duration (ms) |
| ---: | ---: | ---: |
| 19,456 | 2,700 | 56.25 |
| 359,424 | 2,680 | 55.83 |
| 463,872 | 2,686 | 55.96 |
| 800,768 | 2,655 | 55.31 |

All four gaps aligned with changes from 1024 to 512 frames after accounting for the cumulative frame difference. See [issue 431 and the frame accounting](https://github.com/aurora-silicon/speakerguardd/issues/431#issuecomment-7824354951). The cleanup check exited 1 on a pre-existing pw-dump process. An independent check found the services healthy and no test recorder left running.

## Attempts to verify the proposed fix

Neither initial attempt measured [PR 432](https://github.com/aurora-silicon/speakerguardd/pull/432) at 92b74006. The first used an incorrect session service name after restarting PipeWire. The original configuration hash matched after recovery. The initial mute check covered the protection hold node only. The next preflight found the default output at 0.50 unmuted and refused to proceed before changing the graph. The exact time the volume changed is unknown.

We restored the default output sgv2.voicing.j615 to its original zero volume and muted state. Two readbacks one second apart verified the same default node, zero volume and mute. Neither attempt reached the test audio streams. These checks provide no acoustic result.

## Temporary graph on the same boot

The [92b74006 test](https://github.com/aurora-silicon/speakerguardd/pull/432#issuecomment-7825700226) set the hold node as a driver in a separate group. Both muted streams produced a protection grant and withdrawal. The temporary graph ran with the speaker thread at RR priority 20. Its removal left the original installation in place.

| Measurement | Saved graph | Temporary graph |
| --- | ---: | ---: |
| Frames counted at 48 kHz | 893,440 | 912,384 |
| Raw microphone period sizes in frames | 1024 and 512 | 1024 only |
| Zero runs of at least 10 ms after startup | 4 | 0 |
| Total time in those runs | 223.354 ms | 0 ms |

The processed stream lasted 19.008 s. Its only long zero run was the initial 3,204 frames. The raw microphone profiler covered cycles 1 through 891 consecutively, matching the captured frame total exactly at 1,024 frames per cycle. The hold driver covered cycles 99 through 134. Recorded follower xrun counters were zero. The speaker driver reported one xrun throughout. Its 1,313 records included cycle 1 twice and omitted cycle 656, so speaker coverage was incomplete. No acoustic assessment was made.

The verifier exited 1 on restoration. The original configuration hash matched, the default output was muted at zero and no test recorder remained. An independent follow-up confirmed the speaker thread still used SCHED_OTHER at priority 0. The general data loops were RR/20. The improved microphone timing applies only to the temporary graph.

## Recovery after the measurement

One staggered restart of the user audio services restored real-time scheduling. The recovery script exited 1 because I required all seven units to stay active. The graph generator runs once and exits successfully. An independent read-only check confirmed that it completed successfully, the other six units were active and there were no failed system or user units. The named speaker thread and all five data loops were RR/20. The default output changed numeric ID and was verified by name at zero volume and muted. No second restart or audio test was needed. The microphone remains partial pending a packaged default retest.

The independent check completed at 11:32:43 AEDT on 18 December. Both reservations were released at 11:32:59 AEDT.
