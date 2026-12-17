# J416c manual fan guard

The [Linux #6731 contributor report](https://github.com/aurora-silicon/linux/pull/6731) covers the same combined kernel as the [High Power profile test](20261218-linux-6622-profiles.md). The MacBook Pro ran system firmware 27.2 and OS firmware 13.5. The contributor tested manual fan control with both fans already spinning.

| Observation | Result |
|---|---|
| Configured thresholds | All nine channels reported 100 °C critical and 90 °C release. |
| Idle GPU | All 16 GPU channels returned ENODATA. Both fans held 2,000 RPM across four watch intervals with TCMz active. |
| CPU load with a 66 °C test threshold | Both fans ramped to 5,406 and 5,760 RPM. A manual write returned EAGAIN during the hold. |
| Cooldown | Control returned to the SMC at 51.768 °C, below the 56 °C test release threshold. Manual control worked again and the tester cleared the override. |
| Vulkan load | The eight guarded GPU channels reported 51.1–70.5 °C. |

The reviewed head was `2128e49a0b3fa82d8eab640299e51bfbea173289`, with J416c DTS blob `2238b864aa7b452e57103991b4f1fd6e5ce0a62f`. The contributor reported equivalent guard additions in combined kernel `0733bce4307bbbd1be8ff7756e150820a772362d` with SELinux disabled and adjacent profile changes from #6622.

The exercise did not test a production-temperature trip, a GPU-only trip, automatic fan response from rest, or sleep and resume. Board ratings remain unchanged.
