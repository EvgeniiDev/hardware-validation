# J615 Thunderbolt display test preparation

On 17 December at 01:22 AEDT, neither external DisplayPort connector was connected on the default Fedora 45 installation. Only the two Thunderbolt root routers appeared in the authorized router inventory. The current tunnel test stays untested under [issue 79](https://github.com/aurora-silicon/hardware-validation/issues/79).

Saved kernel `07adaadd88ab` (7.3.0+, image SHA-256 prefix `8797f7419806`), Aura `dev-8785b07e4bf4` (`35147ed8e0be`), firmware 27.2. The read-only check followed each DRM card's device and driver links and read its connector status and enabled state.

| DRM card | Platform driver | Connectors |
| --- | --- | --- |
| card0 | aurora-g16 | No display outputs |
| card1 | apple-drm | DP-1 and DP-2 disconnected and disabled. eDP-1 connected and disabled |

The [5 December trial](20261205-pr4319-exact-head-rows.log) showed the same MSI display at both `card1-DP-1` and `card2-DP-4`. Selecting by monitor name or by the last connected DP output can report the wrong device. For the EG02 retest, identify the card by its `apple-drm` driver and record the connected output and active mode there. Verify the tunnel route, audio and removal separately. The earlier 2560×1440 at 280 Hz result belongs to the trial build.

The boot ID, kernel and Aura hashes, saved entry and health checks matched before and after. SELinux remained enforcing with zero failed units. The check made no modeset, sound, suspend or boot change.
