# J615 6 GHz Wi-Fi join row on promoted EDGE `07adaadd88ab` (2026-12-16)

- **Board:** `j615` (MacBook Air 15" M3, `T8122`, BCM4388)
- **Kernel:** `7.3.0+` (promoted EDGE `07adaadd88ab`, `boot_id=d26f43eb-26b8-4360-a3b0-a225272e49e2`)
- **Aura Stage 2:** `dev-8785b07e4bf4` (fw `27.2`)
- **Method:** Zero-reboot detached `wifi6g-row.sh` against local 6 GHz fixture AP (`Aurora6G-Test`, `mt7925u` hostapd, op_class 131, ch 5 = `5975 MHz`, HE20, WPA3-SAE H2E, PMF required, country AU, `192.168.66.1/24`), with automatic temporary profile cleanup and LAN restore.
- **Health:** `Enforcing`, `failed=0`, `saved_entry=69a6cf506c21409daae09715a0f96ba4-7.3.0+`, `boot_success=1`, zero reboot.

## Result

- **Association:** Connected to `Aurora6G-Test` on `5975 MHz` (WPA3-SAE, country `AU`, 1 transient `ASSOC-REJECT status_code=16` followed by clean connect 3 s later).
- **Link:** `signal -58 dBm` (`avg -57 dBm`), `tx bitrate 65.0 MBit/s HE-MCS 3 HE-NSS 2 HE-GI 1 HE-DCM 0`, `rx bitrate 172.0 MBit/s`.
- **DHCP:** `DHCPACK 192.168.66.72` from fixture `dnsmasq`.
- **Data path (`ping -I wld0 -c 20 -i 0.3 -W 2 192.168.66.1`):** `20 packets transmitted, 20 received, 0% packet loss, time 5718ms`, `rtt min/avg/max/mdev = 5.740/22.277/228.499/47.398 ms`.
- **Restore:** Temporary `fnh-6g` profile deleted, original 5 GHz lab Wi-Fi restored (`5785.0 MHz`), `boot_id` unchanged.
