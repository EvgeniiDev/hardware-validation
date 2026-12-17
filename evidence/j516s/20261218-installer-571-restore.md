# J516s restore media check stopped before confirmation

The [installer #571 report](https://github.com/aurora-silicon/aurora-installer/pull/571#issuecomment-7788380269) covers installer `51839814ca6e743054babb5ebbe5026374259ba9` with [APFS #156](https://github.com/aurora-silicon/apfs/pull/156) helper `dc7a542d5dc50a5475f080594bbf2d8aa0f78daa`. The 16-inch M3 Pro MacBook Pro ran Linux `7.3.0-m9305301a4961` and already had 27.2 firmware.

The tester called `Upgrade.check_media()` directly against the booted stub. The helper matched the published 27.2 (26B123) image to J516s, then refused it because its kernel compatibility check excluded 27.2 for chip 0x6030. That same check stopped the 26B999 expectation before build comparison. A malformed archive and a missing file also stopped the installer before confirmation.

The tester reported 109 passing upgrade tests and no changes to the helper state, installer state or ESP manifest. The read-only refusal path passed. Successful 27.2 acceptance and rejection specifically for a build mismatch remain unverified on this machine. The interactive upgrade exited earlier because the installed firmware was already current.
