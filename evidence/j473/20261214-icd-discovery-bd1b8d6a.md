# J473 GLVND and Borealis discovery on Fedora 45

The M2 mini ran two hosted AArch64 builds of [Mesa 1927](https://github.com/aurora-silicon/mesa/pull/1927) on one saved EDGE 735485e60c8c boot with Aura dev-048369eb64c8 and OS firmware 27.2 on 14 December 2026. See also [ALARM package results](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j473/20261214-alarm-700-6e2ec3f5.md) and the [624 paired short CTS outcomes](20261214-mesa-1927-bd1b8d6a.md) from the earlier native builds.

An unprivileged process saw one release at a time in a private mount namespace, including the unmodified ICD, EGL vendor manifest and DRI aliases under /usr. No driver, vendor, ICD or library path overrides were set. Both APIs used the same Apple M2 render node on DRM aurora 1.0.0. Each process mapped the expected archive libraries by SHA256 and reported the correct revision.

| Build | GL pixels | Vulkan bytes | Gallium SHA256 | Vulkan SHA256 |
|---|---:|---:|---|---|
| [f2329bb3afb57476d43feb86a82d4748458b561f](https://github.com/aurora-silicon/cloud-build/actions/runs/49251070346) | 4096/4096 | 65536/65536 | 59e7d55acdfd11bb935789627545bbe88005552e299851c1f3de25c53d8d88a8 | 95a13236df315189c4d1ba1139e6d17569da233e2980725dca62ba65c706d81c |
| [bd1b8d6a2297ee3ec2fdab31d6a1682d41474528](https://github.com/aurora-silicon/cloud-build/actions/runs/49251032960) | 4096/4096 | 65536/65536 | b9180efb80dbc046ca6249b6734db3314a32d06cde8cf6c4191e83a0aa0b314d | 916dd9ecfea401a9a1e2a1adb36ecadb64b727c456c2b51454df422c00359397 |

No kernel entries or new SELinux denials appeared. The saved default stayed unchanged and no units failed. These checks model a clean replacement. An upgrade of the signed distro packages and qualification of DRM 3.3 are separate steps.
