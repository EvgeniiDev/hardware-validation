# j616s sweep on saved default 07adaadd (BOARD-SYNC)

- Date: 2026-12-15 20:12-20:16 AEDT, lane BOARD-SYNC, zero-reboot silent sweep (lock held for the run, released after).
- Default install: aurora-silicon/linux 07adaadd88ab (7.3.0+, saved default), aura Stage 2 dev-8785b07e4bf4, Stage 1 1.0.0b20-179-gb8c198bd, OS/system fw 27.2.
- Kit: hvsweep-extra.sh + hvsweep.sh (gdm/root) + hvsweep2.sh (user session) + pprow.sh + lidrow-mic.py (emulated uinput SW_LID).
- Post-check: SELinux Enforcing, 0 failed units, next_entry empty, 0 oops. Serials/ECID omitted, MAC/BT addresses and SSID masked, hostnames redacted.
- Known kit faults in this run (not hardware results): PART 2 av1 + crypto-aes AF_ALG helper paths missing (PART 3 dm-crypt row is the AES result); device-security fwupdmgr option mismatch.

```text
===== PART 1: hvsweep-extra =====
### identity-and-packages
model=Apple MacBook Pro (16-inch, M4 Pro) compat=apple,j616s,apple,t6040,apple,arm-platform,
kernel=7.3.0+ uname_v=#1 SMP PREEMPT_DYNAMIC Tue, 15 Dec 2026 10:03:53 +1100
os-fw=27.2 sys-fw=27.2
stage1=1.0.0b20-179-gb8c198bd stage2=dev-8785b07e4bf4
boot_id=87e64ab5-415f-439d-a827-02c0353c624e selinux=Enforcing failed=0
saved_entry=saved_entry=d00050d0adac442e80636d5a96d20cd4-7.3.0+ next_entry=
oops_count=0
/dev/nvme0n1p6  120G   96G   22G  82% /
/dev/nvme0n1p5  2.4G  700M  1.6G  31% /boot
/dev/nvme0n1p4  509M  343M  167M  68% /boot/efi
pkg: package kernel-aurora is not installed
pkg: mesa-aurora-vulkan-drivers-26.3.0-45.fc45.aurora.aarch64
pkg: mesa-aurora-dri-drivers-26.3.0-45.fc45.aurora.aarch64
pkg: mesa-aurora-libOpenCL-26.3.0-45.fc45.aurora.aarch64
pkg: speakerguardd-v2-1.0.0~alpha.2-0.75.20261211gitb9a33b4ca07f.fc45.aarch64
pkg: aurora-power-budget-0.1.13-12.fc45.noarch
pkg: package aurora-platform is not installed
pkg: aurora-audio-4.1-26.fc45.noarch
pkg: alsa-ucm-conf-aurora-10-12.fc45.noarch
pkg: fwupd-2.1.10-1.fc45.aarch64
pkg: gnome-control-center-51.1-1.fc45.aurora4.aarch64
pkg: aurora-camera-denoise-0.1.0-16.fc45.aarch64
pkg: aurora-camera-denoise-framing-0.1.0-16.fc45.aarch64
pkg: package uboot-aurora is not installed
pkg: package update-aura is not installed
pkg: mutter-51.1-31.fc45.aurora.aarch64
pkg: gnome-shell-51.1-1.fc45.aurora13.aarch64
### secure-boot
lockdown=[none] integrity confidentiality
SecureBoot disabled
Platform is in Setup Mode
efivar SecureBoot=0
### device-security
Failed to parse arguments: Unknown option --no-auto-refresh
### hdcp
[    2.360923] apple-dcp 3a2e00000.dcp: HDCP: transmitter on SEP channel 7
[    2.361750] apple-dcp 602e00000.dcp: HDCP: transmitter on SEP channel 9
[    2.394207] apple-dcp 602e00000.dcp: HDCP: started the DP device endpoint 0x29
[    2.394438] apple-dcp 3a2e00000.dcp: HDCP: started the DP device endpoint 0x29
[    2.395587] apple-dcp 602e00000.dcp: HDCP: started the HDCP interface endpoint 0x2d
[    2.395711] apple-dcp 3a2e00000.dcp: HDCP: started the HDCP interface endpoint 0x2d
[    6.428123] apple_sep 406600000.sep: attach: 7 endpoints advertised in 18 messages
[    8.720176] apple_sep 406600000.sep: ready in 3119 ms: 12 endpoints (cntl sbio scrd sse hdcp xars sks xarm hibe pnon skdl stac), key store open
conn card2-DP-1: status=disconnected enabled=disabled
conn card2-DP-2: status=disconnected enabled=disabled
conn card2-DP-3: status=disconnected enabled=disabled
conn card2-HDMI-A-1: status=disconnected enabled=disabled
drm_info parse err: 'list' object has no attribute 'items'
### capture-privacy-and-cam-led
/sys/class/video4linux/video0/capture_privacy_indicator=none
### center-stage
        42. aurora-camera-denoise               [1.6.11, user@mbp, pid:3224]
 │      81. DisplayPort                         [alsa]
Video
 │      91. Apple AVE video encoder             [v4l2]
 │      97. MacBook Pro Camera                  [v4l2]
 │  *  224. MacBook Pro Camera                 
        "camera.framing.supported": true,
              "camera.framing",
### nfc
[    3.857143] apple-stockholm 7-09: NCI 1.0 controller, manufacturer 0x04, firmware 41010160, 0 RF interfaces; parked off
/sys/bus/spmi/drivers/apple-stockholm:
total 0
drwxr-xr-x. 2 root root     0 Dec 15 19:52 .
drwxr-xr-x. 6 root root     0 Dec 15 19:52 ..
lrwxrwxrwx. 1 root root     0 Dec 15 20:11 7-09 -> ../../../../devices/platform/510914000.spmi/spmi-7/7-09
--w-------. 1 root root 16384 Dec 15 20:11 bind
lrwxrwxrwx. 1 root root     0 Dec 15 19:52 module -> ../../../../module/apple_stockholm
--w-------. 1 root root 16384 Dec 15 20:11 uevent
--w-------. 1 root root 16384 Dec 15 20:11 unbind
### nvram-roundtrip
nvram_tool=aurora-nvram vars=47
readback=system:aurora-hv-test=bsync20261215
after_del=VariableNotFound
### tb-p2p-and-usb4
thunderbolt0     UP             XX:XX:XX:XX:XX:XX <BROADCAST,MULTICAST,UP,LOWER_UP> 
tb 0-0: name=Apple Inc. iOS gen=4 rx=x tx=x auth=1
tb 0-1: name=Linux m2-mm gen= rx=20.0 Gb/sx2 tx=20.0 Gb/sx2 auth=
tb 0-1.0: name=  gen= rx=x tx=x auth=
tb 1-0: name=Apple Inc. iOS gen=4 rx=x tx=x auth=1
tb 2-0: name=Apple Inc. iOS gen=4 rx=x tx=x auth=1
tb domain0: name=  gen= rx=x tx=x auth=
tb domain1: name=  gen= rx=x tx=x auth=
tb domain2: name=  gen= rx=x tx=x auth=
### speakers-silent-check
active
57	sgv2.voicing.j616	PipeWire	float32le 12ch 48000Hz	SUSPENDED
### vrr
       ├──4608x2980@120.000
       ├──4608x2980@120.000+vrr
       ├──4608x2980@60.000
       ├──4608x2980@60.000+vrr
       ├──4608x2980@50.000+vrr
       ├──4608x2980@48.000+vrr
       ├──3976x2572@120.000
       ├──3976x2572@120.000+vrr
       ├──3976x2572@60.000
       ├──3976x2572@60.000+vrr
       ├──3976x2572@50.000+vrr
       ├──3976x2572@48.000+vrr
       ├──3456x2234@120.000
       ├──3456x2234@120.000+vrr
       ├──3456x2234@60.000
       ├──3456x2234@60.000+vrr
       ├──3456x2234@59.940+vrr
       ├──3456x2234@50.000+vrr
       ├──3456x2234@48.000+vrr
       ├──3456x2234@47.952+vrr
[    2.468048] apple-dcp 402e00000.dcp: set_digital_out_mode() color mode depth:8 format:0 colorimetry:16 eotf:0 range:0 vrr:0
### ane-check
total 0
drwxr-xr-x.  2 root root      60 Dec 15 19:52 .
drwxr-xr-x. 21 root root    5240 Dec 15 20:06 ..
crw-rw----+  1 root accel 261, 0 Dec 15 19:52 accel0
### s2idle-and-deep-this-boot
mem_sleep=s2idle [deep]
success=0
fail=0
spin-table CPUs can park: the boot object brings them back
apple-sleep 502888000.sleep-controller: deep sleep is the default: boot object resumes 0
EXTRA_DONE
===== PART 2: hvsweep =====
HOST Apple MacBook Pro (16-inch, M4 Pro) kernel=7.3.0+ stage2=dev-8785b07e4bf4 osfw=27.2 boot=87e64ab5-415f-439d-a827-02c0353c624e date=2026-12-15T09:11:57Z user=user
CMDLINE BOOT_IMAGE=(hd0,gpt5)/vmlinuz-7.3.0+ root=UUID=... ro rootflags=... rhgb quiet loglevel=3 rd.udev.log_level=3 systemd.show_status=auto panic=10 systemd.watchdog_sec=60
### boot
system=running failed_units=0 session=1 type=wayland state=active default_kernel=/boot/vmlinuz-7.3.0+ next_entry=empty selinux=Enforcing
RESULT boot working default kernel 7.3.0+ booted to a wayland active desktop session (0 failed units)
### stub-272
os-fw-version=27.2 stage2=dev-8785b07e4bf4
### display
card2-DP-1 status=disconnected enabled=disabled modes=
card2-DP-2 status=disconnected enabled=disabled modes=
card2-DP-3 status=disconnected enabled=disabled modes=
card2-eDP-1 status=connected enabled=enabled modes=3456x2234 4608x2980 4608x2980 
card2-HDMI-A-1 status=disconnected enabled=disabled modes=
apple-panel-bl max=600 was=357 set=300 actual=300 restored=357
RESULT display working card2-eDP-1 connected 3456x2234, backlight write taken and restored (see lines)
### notch
chosen show-notch=present
[    2.341038] apple-dcp 402e00000.dcp: Detected display with notch of 74 pixel (shown)
card2-eDP-1 modes: 2764x1788 3456x2234 3976x2572 4608x2980 
└──Monitor eDP-1 (Built-in display)
   ├──Current mode
Logical monitors:
└──Logical monitor #1
   ├──Scale: 2.0
       └──eDP-1 (Built-in display)
### refresh
       ├──4608x2980@120.000
       ├──4608x2980@120.000+vrr
       ├──4608x2980@60.000
       ├──4608x2980@60.000+vrr
       ├──4608x2980@50.000
       ├──4608x2980@50.000+vrr
       ├──4608x2980@48.000
       ├──4608x2980@48.000+vrr
       ├──3976x2572@120.000
       ├──3976x2572@120.000+vrr
       ├──3976x2572@60.000
       ├──3976x2572@60.000+vrr
       ├──3976x2572@50.000
       ├──3976x2572@50.000+vrr
       ├──3976x2572@48.000
       ├──3976x2572@48.000+vrr
       ├──3456x2234@120.000
       ├──3456x2234@120.000+vrr
       ├──3456x2234@60.000
       ├──3456x2234@60.000+vrr
       ├──3456x2234@59.940
       ├──3456x2234@59.940+vrr
       ├──3456x2234@50.000
       ├──3456x2234@50.000+vrr
### ext-display
card2-DP-1 status=disconnected enabled=disabled monitor= '' mode=[]
card2-DP-2 status=disconnected enabled=disabled monitor= '' mode=[]
card2-DP-3 status=disconnected enabled=disabled monitor= '' mode=[]
card2-HDMI-A-1 status=disconnected enabled=disabled monitor= '' mode=[]
### display-audio
 0 [AppleJ616Mic   ]: aop_audio - MacBook Pro Microphones
                      MacBook Pro Microphones
 1 [AppleJ616      ]: macaudio - MacBook Pro J616
                      MacBook Pro J616
 2 [AppleJack      ]: macaudio - MacBook Pro J616 Jack
                      MacBook Pro J616 Jack
 8 [HDMI           ]: apple_dcp - Apple HDMI
                      Apple HDMI audio
 9 [USBC           ]: apple_dcp - Apple USB-C DisplayPort
                      Apple USB-C DisplayPort audio
57	sgv2.voicing.j616	PipeWire	float32le 12ch 48000Hz	SUSPENDED
### gpu
	apiVersion         = 1.4.363
	deviceName         = Apple M4 Pro (G16S B1)
	driverName         = Borealis
	driverInfo         = Mesa 26.3.0-devel (git-07d1abe6e6), Borealis, derived from Honeykrisp
	conformanceVersion = 0.0.0.0
	apiVersion         = 1.4.363
{"schema":"gpubench-result/1","lane":"suite","test":"render.light","params":{},"mode":"queue","depth":1,"warmup_ms":100,"runs":2,"run_ms":200,"metrics":{"us_per_submit":{"unit":"us","better":"lower","median":109.5317,"p5":109.0458,"p95":110.0176,"n":2,"samples":[108.9918,110.0715]},"latency_us":{"unit":"us","better":"lower","median":103.719,"p5":98.6256,"p95":114.3614,"n":3652},"submit_cpu_us":{"unit":"us","better":"lower","median":25.935,"p5":22.5307,"p95":32.601,"n":3652},"record_cpu_us":{"unit":"us","better":"lower","median":3.875,"p5":3.725,"p95":5.125,"n":3652},"gpu_us":{"unit":"us","better":"lower","median":9.458,"p5":8.916,"p95":10.208,"n":5420},"gpu_gap_us":{"unit":"us","better":"lower","median":99.209,"p5":94.542,"p95":115.0893,"n":5420},"us_per_submit_timed":{"unit":"us","better":"lower","median":110.742,"p5":110.0841,"p95":111.2969,"n":3,"samples":[111.3586,110.011,110.742]}},"counts":{"submits":3652},"status":"ok","primary":"us_per_submit"}
{"schema":"gpubench-result/1","lane":"suite","test":"render.light","params":{},"mode":"queue","depth":1,"executor":{"api":"gl","renderer":"Apple M4 Pro (G16S B1)","vendor":"Mesa","version":"4.6 (Core Profile) Mesa 26.3.0-devel (git-07d1abe6e6)","suite_sha":"ae90a40","loader_driver_override":"","compute":true,"timer_queries":true,"fma":true,"timer_bits":64},"warmup_ms":300,"runs":1,"run_ms":300,"metrics":{"us_per_submit":{"unit":"us","better":"lower","median":111.3586,"p5":111.3586,"p95":111.3586,"n":1,"samples":[111.3586]},"latency_us":{"unit":"us","better":"lower","median":109.153,"p5":105.294,"p95":118.2784,"n":2694},"submit_cpu_us":{"unit":"us","better":"lower","median":36.309,"p5":29.059,"p95":38.226,"n":2694},"record_cpu_us":{"unit":"us","better":"lower","median":0.417,"p5":0.375,"p95":0.5,"n":2694},"gpu_us":{"unit":"us","better":"lower","median":67.578,"p5":62.9229,"p95":77.4113,"n":7719},"gpu_gap_us":{"unit":"us","better":"lower","median":46.217,"p5":43.177,"p95":57.4599,"n":7719},"us_per_submit_timed":{"unit":"us","better":"lower","median":116.5501,"p5":116.3062,"p95":116.9182,"n":3,"samples":[116.9591,116.5501,116.2791]}},"counts":{"submits":2694},"status":"ok","primary":"us_per_submit"}
gpubench vk rc=0 gl rc=0
### gpu-rt-mesh
ext: VK_EXT_mesh_shader VK_KHR_acceleration_structure VK_KHR_ray_query VK_KHR_ray_tracing_pipeline 
	meshShaderQueries                      = true
	meshShader                             = true
	rayQuery = true
	rayTracingPipeline                                    = true
	taskShader                             = true
device: Apple M4 Pro (G16S B1) (Mesa 26.3.0-devel (git-07d1abe6e6), Borealis, derived from Honeykrisp)
{"schema":"gpubench-result/1","lane":"rt","test":"rt.rays","params":{"kind":"coherent","rays":262144,"preset":"medium","mesh-tris":20000,"meshes":10,"instances":256,"water-tris":32768,"seed":1234,"tmax":400,"alpha":true},"mode":"queue","depth":1,"status":"ok","warmup_ms":200,"runs":3,"run_ms":250,"primary":"mrays_s","metrics":{"us_per_submit":{"unit":"us","better":"lower","median":223.9,"p5":223.2,"p95":224.2,"n":3,"samples":[223.1,223.9,224.2]},"mrays_s":{"unit":"Mray/s","better":"higher","median":1170.87,"p5":1169.19,"p95":1174.38,"n":3,"samples":[1174.76,1170.87,1169.00]},"latency_us":{"unit":"us","better":"lower","median":220.9,"p5":210.7,"p95":234.6,"n":3353},"record_cpu_us":{"unit":"us","better":"lower","median":1.916,"p5":1.333,"p95":2.833,"n":3353},"submit_cpu_us":{"unit":"us","better":"lower","median":16.21,"p5":7.792,"p95":21.97,"n":3353},"gpu_us":{"unit":"us","better":"lower","median":127.3,"p5":122.6,"p95":130.7,"n":3319},"gpu_gap_us":{"unit":"us","better":"lower","median":97.46,"p5":84.02,"p95":108.9,"n":3318},"us_per_submit_timed":{"unit":"us","better":"lower","median":226.1,"p5":226,"p95":226.2,"n":3,"samples":[226.1,226,226.2]},"mrays_s_gpu":{"unit":"Mray/s","better":"higher","median":2059.39,"p5":2005.55,"p95":2138.50,"n":3319}},"counts":{"submits":3353,"submits_timed":3319},"info":{"api":"vulkan","device":"Apple M4 Pro (G16S B1)","driver":"Mesa 26.3.0-devel (git-07d1abe6e6), Borealis, derived from Honeykrisp","scene_unique_tris":231820,"scene_instanced_tris":5128474,"scene_instances":272,"scene_build_gpu_ms":2.057},"elapsed_s":2.015}
gpubench rt.rays rc=0
new gpu fault lines: 0
### gpu-neural
VK_KHR_cooperative_matrix
VK_NV_cooperative_matrix2
### speakers
  speakerguardd-v2-seat.path loaded active waiting Follow seat0's user for speaker protection (speakerguardd v2)
  speakerguardd-v2.service   loaded active running Speaker protection supervisor (in-graph, macOS-parity)
sgv2.voicing.j616
### headphones
	Name: sgv2.voicing.j616
numid=1,iface=CARD,name='Headphone Jack'   : values=off numid=34,iface=MIXER,name='Headphone Switch'   : values=off numid=44,iface=MIXER,name='Headphone Playback Mux' numid=1,iface=CARD,name='Headphone Jack'   : values=off numid=12,iface=MIXER,name='Headphone Switch'   : values=off numid=15,iface=MIXER,name='Headphone Playback Mux' numid=8,iface=MIXER,name='Jack ADC HPF Switch'   : values=on numid=5,iface=MIXER,name='Jack ADC PGA Capture Volume'   : values=24 numid=4,iface=MIXER,name='Jack ADC Preamp Capture Volume'   : values=1 numid=6,iface=MIXER,name='Jack ADC WNF Switch'   : values=on numid=3,iface=MIXER,name='Jack DAC Playback Volume'   : values=256,256 numid=16,iface=MIXER,name='Jack DACA Select' numid=17,iface=MIXER,name='Jack DACB Select' numid=9,iface=MIXER,name='Jack HPF Corner Frequency'   : values=1 numid=10,iface=MIXER,name='Jack Impedance'   : values=0 numid=18,iface=MIXER,name='Jack SDOUT1 Select' numid=7,iface=MIXER,name='Jack WNF Corner Frequency'   : values=1 
### mics
default source=sgv2.mic.j616
mic rms -48.9 dBFS over 151552 samples (room ambience)
### camera
node=/dev/video0
led=
	[0]: 'NV12' (Y/UV 4:2:0)
	[1]: 'P010' (10-bit Y/UV 4:2:0)
		Size: Discrete 1080x1920
		Size: Discrete 1280x720
		Size: Discrete 1280x960
		Size: Discrete 1328x1760
		Size: Discrete 1552x1552
		Size: Discrete 1760x1328
		Size: Discrete 1920x1080
		Size: Discrete 2880x2880
		Size: Discrete 3040x2880
		Size: Discrete 640x480
capture rc=0 bytes=93312000 uniq_bytes_sample=23 led_during= led_after=
### wifi
iface=wld0
Connected to XX:XX:XX:XX:XX:XX (on wld0)
	SSID: [masked]
	freq: 5785.0
	signal: -55 dBm
	rx bitrate: 6.0 MBit/s
	tx bitrate: 400.0 MBit/s VHT-MCS 9 40MHz short GI VHT-NSS 2
	channel 157 (5785 MHz), width: 40 MHz, center1: 5795 MHz
	txpower 31.00 dBm
3 packets transmitted, 3 received, 0% packet loss, time 2003ms
rtt min/avg/max/mdev = 10.219/11.318/11.940/0.779 ms
### wifi-6ghz
6GHz channels enabled: 32 disabled: 27
country AU: DFS-ETSI
country 99: DFS-UNSET
associated freq=5785
scan-dump BSS on 6 GHz: 0
### wifi7
EHT lines: 0
### thread
no ieee802154 class device
### bluetooth
	Name: mbp
	Powered: yes
	Discovering: no
devices seen in 8 s scan: 41
### input
Device:                  3a2e00000.dcp	Capabilities:            keyboard pointer 
Device:                  Apple SMC power/lid events	Capabilities:            keyboard switch
Device:                  Apple MTP multi-touch	Capabilities:            pointer gesture
Device:                  Apple MTP multi-touch Force Click	Capabilities:            keyboard 
Device:                  Apple MTP keyboard	Capabilities:            keyboard 
Device:                  MacBook Pro J616 Headphone Jack	Capabilities:            keyboard 
Device:                  MacBook Pro J616 Jack Headphone Jack	Capabilities:            keyboard 
### touchid
found 1 devices
Device at /net/reactivated/Fprint/Device/0
Using device /net/reactivated/Fprint/Device/0
ListEnrolledFingers failed: GDBus.Error:net.reactivated.Fprint.Error.PermissionDenied: Not Authorized: net.reactivated.fprint.device.verify
### sep
[   10.022086] apple_sep 406600000.sep: sensor: data-ready interrupt configured
[   10.035933] apple_sep 406600000.sep: sbio: lock state of user 1000 is 0x0228 (lockout clear: unlock-token password-validated)
[   10.035990] apple_sep 406600000.sep: scrd: cold-match credential established true (3 live)
[   10.102302] apple_sep 406600000.sep: Touch ID: waits for the first password since this boot (as macOS after a restart); every verify is refused until then
/sys/bus/platform/drivers/apple_sep
hwrng current=apple-sep available=apple-sep none
hwrng read=64 bytes, distinct byte values in 4 KiB=257
trusted key add: 164292286
trusted key len=226
### smc
macsmc_battery: temp=25300; 
macsmc_ac: 
macsmc_hwmon: SMC IH0R=0; SMC IHCR=0; SMC IIDR=0; SMC IINC=0; SMC IMVC=976; SMC IMVR=0; SMC IP0b=24; SMC IP1b=20; SMC IP1l=0; SMC IP2b=12; SMC I3F2=201; SMC IP3b=1; SMC IP4b=7; SMC IP5l=0; SMC IP7b=12; SMC IP7l=117; SMC IP9b=12; SMC IP9l=0; SMC IPBR=39; SMC IPMC=172; SMC IPSC=101; SMC I5SR=27; SMC IPal=0; SMC IPb
fans: 0 0 
ac_online=1
N: Name="Apple SMC power/lid events"
rtc0=macsmc-rtc macsmc-rtc wakealarm=
rtc1=apple-pmu-rtc 509014000.spmi:pmic@e:rtc wakealarm=yes
### battery
status=Full
capacity=100
cycle_count=18
voltage_now=13078000
current_now=0
energy_full=97572600
energy_full_design=97800600
charge_control_end_threshold=100
charge_behaviour=[auto] inhibit-charge force-discharge auto-discharge
limit write: set 80 -> read 80, restored 100
### magsafe + usb-pd
macsmc-ac: type=Mains online=1 usb_type= 
macsmc-battery: type=Battery online= usb_type= POWER_SUPPLY_VOLTAGE_MAX=13153000 POWER_SUPPLY_VOLTAGE_NOW=13078000 
tps6598x-source-psy-1-08: type=USB online=1 usb_type=C [PD] 
tps6598x-source-psy-1-0a: type=USB online=0 usb_type=[C] PD 
tps6598x-source-psy-1-0c: type=USB online=1 usb_type=C [PD] 
tps6598x-source-psy-2-0c: type=USB online=0 usb_type=C [PD] 
port0 dr=[device] pr=[sink] opmode=usb_power_delivery partner=yes 0.0
port1 dr=[host] device pr=source [sink] opmode=usb_power_delivery partner=yes 0.0
port2 dr=[host] device pr=[source] sink opmode=usb_power_delivery partner=yes 0.0
port3 dr=host [device] pr=source [sink] opmode=default partner=no 

apple::kbd_backlight input5::capslock input5::compose input5::kana input5::numlock input5::scrolllock 
### cpu-info
CPU(s):                                  14
On-line CPU(s) list:                     0-13
Model name:                              Apple M4 Pro
BIOS Model name:                         Apple M4 Pro T6040 CPU @ 4.5GHz
CPU(s) scaling MHz:                      69%
CPU max MHz:                             2592.0000
CPU min MHz:                             1020.0000
Model name:                              Apple M4 Pro
BIOS Model name:                         Apple M4 Pro T6040 CPU @ 4.5GHz
CPU(s) scaling MHz:                      34%
CPU max MHz:                             4512.0000
CPU min MHz:                             1260.0000
policy0 cpus=0 5 6 7 8 max=4512000 min=1260000 gov=schedutil
policy1 cpus=1 2 3 4 max=2592000 min=1020000 gov=schedutil
policy9 cpus=9 10 11 12 13 max=4512000 min=1260000 gov=schedutil
RESULT cpu-info working online 0-13 (14 CPUs), 3 cpufreq clusters
### cpufreq
policy0 cpu0 idle=1260000 busy=4512000 max=4512000 after=2868000
policy1 cpu1 idle=1788000 busy=2592000 max=2592000 after=1788000
policy9 cpu9 idle=2868000 busy=4512000 max=4512000 after=1260000
RESULT cpufreq working every cluster reaches >=95% of cpuinfo_max under 1-core load and drops after
### cpuidle
driver=apple_idle governor=menu
cpu0 WFI:+0x/0.0% WFI:+108x/98.5%
cpu1 WFI:+0x/0.0% WFI:+613x/95.7%
cpu2 WFI:+0x/0.0% WFI:+428x/96.9%
cpu3 WFI:+1x/0.0% WFI:+297x/95.5%
cpu4 WFI:+1x/0.0% WFI:+894x/97.0%
cpu5 WFI:+0x/0.0% WFI:+68x/104.0%
cpu6 WFI:+0x/0.0% WFI:+22x/112.3%
cpu7 WFI:+0x/0.0% WFI:+24x/126.4%
cpu8 WFI:+0x/0.0% WFI:+26x/119.2%
cpu9 WFI:+0x/0.0% WFI:+386x/100.9%
cpu10 WFI:+0x/0.0% WFI:+42x/119.5%
cpu11 WFI:+0x/0.0% WFI:+14x/117.6%
cpu12 WFI:+0x/0.0% WFI:+99x/100.9%
cpu13 WFI:+0x/0.0% WFI:+19x/99.9%
### perf-pmu
apple_t6040_pmu breakpoint kprobe software tracepoint uprobe 
paranoid=2
cpu0: cycles=2143235889 instructions=13035148658
cpu1: cycles=1296581378 instructions=4978509189
cpu9: cycles=2140760141 instructions=13196791179
### sme

sme_default_vector_length=
sme exec rc=-4 
### sleep this boot
mem_sleep=s2idle [deep]
### reboot
  -2 a76d2fa1faca472cba04320488ebbcdc Tue 2026-12-15 19:20:00 AEDT Tue 2026-12-15 19:51:36 AEDT
  -1 cea03d1b97fb45c68c6302a366bacdc1 Tue 2026-12-15 19:51:57 AEDT Tue 2026-12-15 19:52:19 AEDT
   0 87e64ab5415f439da82702c0353c624e Tue 2026-12-15 19:52:38 AEDT Tue 2026-12-15 20:12:46 AEDT
2026-12-15T19:52:19+11:00 mbp systemd-shutdown[1]: Watchdog running with a hardware timeout of 1min.
2026-12-15T19:52:19+11:00 mbp systemd-shutdown[1]: Syncing filesystems and block devices.
2026-12-15T19:52:19+11:00 mbp systemd-shutdown[1]: Sending SIGTERM to remaining processes...
prev boot kernel: Linux version 7.3.0-gxb1214bn
watchdog0 identity=Apple SoC Watchdog timeout=60 state=active
RuntimeWatchdogUSec=1min RebootWatchdogUSec=1min 
### nvram
/dev/mtd0 /dev/mtd0ro /dev/mtd1 /dev/mtd1ro /dev/mtd2 /dev/mtd2ro /dev/mtd3 /dev/mtd3ro /dev/mtd4 /dev/mtd4ro  /dev/mtd: by-name 
dev:    size   erasesize  name
mtd0: 00004000 00004000 "aura_stage1.log"
mtd1: 00004000 00004000 "aura_stage2.log"
mtd2: 00094000 00004000 "adt"
mtd3: 00100000 00001000 "nvram"
mtd4: 00700000 00001000 "firmware"
asahi-nvram read: 47 variables

### nvme
nvme0n1 APPLE SSD AP0512Z 465.9G nvme
discard_max_bytes=2199023255040
256 MiB fsync write 2319 MB/s, cold read 2365 MB/s, sha MATCH
/: 23.9 GiB (25643835392 bytes) trimmed
new nvme error lines: 0
### ane
crw-rw----+ 1 root accel 261, 0 Dec 15 19:52 accel0
[    6.080250] ane_t6021 484000000.ane: H16 ANE: powered down
[    6.080257] ane_t6021 484000000.ane: H16 ANE: idle: parked until the next request
### media nodes
video0=apple-isp video10=apple-jpeg video11=apple-jpeg-dec video12=apple-jpeg video13=apple-jpeg-dec video14=apple-ave video15=apple-ave-mctf video16=avd video17=apple-prores video18=apple-prores-decode video19=apple-scaler 
### video
v4l2convert v4l2h264enc v4l2h265enc v4l2jpegenc v4l2slav1dec v4l2slh264dec v4l2slh265dec v4l2slvp9alphadec v4l2slvp9dec v4l2video12jpegenc 
h264: rc=0 frames=60 hw_md5=afe1f8b90959 sw_md5=afe1f8b90959 MATCH
hevc: rc=0 frames=60 hw_md5=c8edf2aa3279 sw_md5=c8edf2aa3279 MATCH
### av1
av1: rc=0 frames=60 hw_md5=d018837932c7 sw_md5=d018837932c7 MATCH
### video-enc
h264 enc rc=0 bytes=667339 h264,640,360,60 psnr=average:21.526919
h265 enc rc=0 bytes=790457 hevc,640,360,60 psnr=average:21.773487
### jpeg
jpeg enc rc=0 mjpeg,640,360 psnr=
### prores
/dev/video17=apple-prores
/dev/video18=apple-prores-decode
/dev/video17 out: 'NV16' 'P216' 'NV24' 'P416'  cap: 'PRES' 
/dev/video18 out: 'PRES' 'PRRW'  cap: 'NV16' 'P216' 'NV24' 'P416' 
### scaler
scaler rc=0 bytes=6220800 expect=5184000 psnr=average:8.815065
apple-scaler
### usb
Bus 001 Device 001: ID 1d6b:0002 Linux Foundation 2.0 root hub
Bus 002 Device 001: ID 1d6b:0003 Linux Foundation 3.0 root hub
Bus 003 Device 001: ID 1d6b:0002 Linux Foundation 2.0 root hub
Bus 004 Device 001: ID 1d6b:0003 Linux Foundation 3.0 root hub
/:  Bus 001.Port 001: Dev 001, Class=root_hub, Driver=xhci-hcd/1p, 480M
/:  Bus 002.Port 001: Dev 001, Class=root_hub, Driver=xhci-hcd/1p, 10000M
/:  Bus 003.Port 001: Dev 001, Class=root_hub, Driver=xhci-hcd/1p, 480M
/:  Bus 004.Port 001: Dev 001, Class=root_hub, Driver=xhci-hcd/1p, 10000M
### usb4-pcie + tb5
0-0 name=Apple Inc. iOS gen=4 rx=x tx=x auth=1
0-1 name=Linux m2-mm gen= rx=20.0 Gb/sx2 tx=20.0 Gb/sx2 auth=
1-0 name=Apple Inc. iOS gen=4 rx=x tx=x auth=1
2-0 name=Apple Inc. iOS gen=4 rx=x tx=x auth=1
   |- name:          TBT5
   |- generation:    USB4
   |- status:        disconnected
-[0000:00]-+-00.0-[01]--+-00.0  Broadcom Inc. and subsidiaries BCM4388 802.11ax Dual Band Wireless LAN Controller
           |            \-00.1  Broadcom Inc. and subsidiaries BCM4388 Bluetooth Controller
           \-01.0-[02]----00.0  Genesys Logic, Inc GL9755 SD Host Controller
### usb-a + ethernet + wol
wld0             UP             XX:XX:XX:XX:XX:XX <BROADCAST,MULTICAST,UP,LOWER_UP> 
thunderbolt0     UP             XX:XX:XX:XX:XX:XX <BROADCAST,MULTICAST,UP,LOWER_UP> 
### hdmi-cec
/dev/cec0
Driver Info:
	Driver Name                : apple-dcp
	Adapter Name               : 3a2e00000.dcp
	Capabilities               : 0x0000035e
### sdcard
mmc0 02:00.0 SD Host controller: Genesys Logic, Inc GL9755 SD Host Controller (rev 02)
### sensors-aop
aop-sensors-als: in_illuminance_input=0.596816 
aop-sensors-las: in_angl_raw=94 in_angl_raw=94 
aop-sensors-als-temp: in_temp_input=26031 in_temp_sampling_frequency=1 
aop-sensors-devmotion6: in_rot_quaternion_raw=1073706176 -8740505 479185 3900  
aop-sensors-accel: in_accel_x_raw=84 in_accel_y_raw=1044 in_accel_z_raw=-64426 
aop-sensors-gyro: in_anglvel_x_raw=28000 in_anglvel_y_raw=4000 in_anglvel_z_raw=4000 in_anglvel_x_raw=28000 in_anglvel_y_raw=4000 in_anglvel_z_raw=4000 
### kbd-backlight
apple::kbd_backlight max=255 set max->255 set 0->0 restored 0
### crypto-aes
name=cbc(aes) driver=cbc-aes-apple-sio prio=150 selftest=passed
name=ctr(aes) driver=ctr-aes-apple-sio prio=150 selftest=passed
name=ecb(aes) driver=ecb-aes-apple-sio prio=150 selftest=passed
cbc-aes-apple-sio key=128: [Errno 2] No such file or directory
cbc-aes-apple-sio key=256: [Errno 2] No such file or directory
ctr-aes-apple-sio key=128: [Errno 2] No such file or directory
ctr-aes-apple-sio key=256: [Errno 2] No such file or directory
ecb-aes-apple-sio key=128: [Errno 2] No such file or directory
ecb-aes-apple-sio key=256: [Errno 2] No such file or directory
### touchscreen
Device:                  Apple MTP multi-touch
Device:                  Apple MTP multi-touch Force Click
### new kernel warnings during sweep
> [ 1179.662524] thunderbolt-apple-acio 381ac0000.cio: RTKit: syslog message: w_speed_transport.c:398: Timeout for at_rt command response expired!!!. register=12
> [ 1179.762570] thunderbolt-apple-acio 381ac0000.cio: RTKit: syslog message: w_speed_transport.c:398: Timeout for at_rt command response expired!!!. register=12
> [ 1179.862620] thunderbolt-apple-acio 381ac0000.cio: RTKit: syslog message: w_speed_transport.c:398: Timeout for at_rt command response expired!!!. register=12
> [ 1179.962664] thunderbolt-apple-acio 381ac0000.cio: RTKit: syslog message: w_speed_transport.c:398: Timeout for at_rt command response expired!!!. register=12
> [ 1180.062718] thunderbolt-apple-acio 381ac0000.cio: RTKit: syslog message: w_speed_transport.c:398: Timeout for at_rt command response expired!!!. register=12
> [ 1180.162772] thunderbolt-apple-acio 381ac0000.cio: RTKit: syslog message: w_speed_transport.c:398: Timeout for at_rt command response expired!!!. register=12
> [ 1180.262814] thunderbolt-apple-acio 381ac0000.cio: RTKit: syslog message: w_speed_transport.c:398: Timeout for at_rt command response expired!!!. register=12
> [ 1180.362863] thunderbolt-apple-acio 381ac0000.cio: RTKit: syslog message: w_speed_transport.c:398: Timeout for at_rt command response expired!!!. register=12
DONE
===== PART 3: hvsweep2 =====
HOST Apple MacBook Pro (16-inch, M4 Pro) kernel=7.3.0+ stage2=dev-8785b07e4bf4 date=2026-12-15T09:12:57Z user=user
### gpu
user session=1 type=wayland
render.light api=None renderer=None version= us_per_submit_median=109.6524
render.light api=gl renderer=Apple M4 Pro (G16S B1) version=4.6 (Core Profile) Mesa 26.3.0-devel (git-07d1abe6e6) us_per_submit_median=112.3596
gpubench render.light vk rc=0 gl rc=0
### gpu-rt-mesh
device: Apple M4 Pro (G16S B1) (Mesa 26.3.0-devel (git-07d1abe6e6), Borealis, derived from Honeykrisp)
rt.rays {'us_per_submit': 227.3, 'mrays_s': 1153.16, 'latency_us': 224.5, 'record_cpu_us': 2.042, 'submit_cpu_us': 16.23, 'gpu_us': 128.2, 'gpu_gap_us': 98.46, 'us_per_submit_timed': 228, 'mrays_s_gpu': 2044.01}
gpubench rt.rays rc=0
new gpu fault lines: 0
### video
v4l2slav1dec v4l2slh264dec v4l2slh265dec v4l2slvp9alphadec v4l2slvp9dec 
h264: rc=0 frames=60 hw_md5=afe1f8b90959 ref_md5=afe1f8b90959 BIT-EXACT
hevc: rc=0 frames=60 hw_md5=c8edf2aa3279 ref_md5=c8edf2aa3279 BIT-EXACT
vp9: rc=0 frames=60 hw_md5=fca3b51896a9 ref_md5=fca3b51896a9 BIT-EXACT
### av1
av1: rc=0 frames=60 hw_md5=d018837932c7 ref_md5=d018837932c7 BIT-EXACT
### scaler
scaler 640x360->320x180 NV12 rc=0 bytes=5184000 expect=5184000 psnr_vs_ffmpeg_bilinear=average:35.773743
### crypto-aes (dm-crypt, apple driver vs CPU driver, bit-exact ciphertext)
cbc(aes) key=128 8MiB: cbc-aes-apple-sio ct=2f0f3459e601 vs cbc-aes-ce ct=2f0f3459e601 BIT-EXACT; decrypt roundtrip hw=OK
cbc(aes) key=256 8MiB: cbc-aes-apple-sio ct=c96aac7a4fa9 vs cbc-aes-ce ct=c96aac7a4fa9 BIT-EXACT; decrypt roundtrip hw=OK
ctr(aes) key=128 8MiB: ctr-aes-apple-sio ct=03d405854223 vs ctr-aes-ce ct=03d405854223 BIT-EXACT; decrypt roundtrip hw=OK
ctr(aes) key=256 8MiB: ctr-aes-apple-sio ct=1f69e36a67ac vs ctr-aes-ce ct=1f69e36a67ac BIT-EXACT; decrypt roundtrip hw=OK
driver       : ctr-aes-apple-sio
driver       : cbc-aes-apple-sio
apple driver refcnt/use: refcnt : 1 refcnt : 1 refcnt : 1 
### prores
dec=/dev/video18 enc=/dev/video17
prores HW decode rc=0 bytes=471040 psnr_vs_ffmpeg_decode=average:64.021787
EOS EVENT
K
prores HW encode bytes=0 icpf_at=-1
<
### sep
Joined session keyring: 1071921084
trusted key add (session keyring): 105211296
sealed blob bytes=226
trusted source=
### mics
65	sgv2.mic.j616	PipeWire	float32le 1ch 48000Hz	SUSPENDED
internal source=sgv2.mic.j616
internal mic rms -49.2 dBFS over 151552 samples (room ambience)
### camera (gst)
gst capture rc=0 bytes=62208000 distinct_bytes=53
### type-c ports
/var/lib/aurora-test/bsync-kit/hvsweep2.sh: line 126: warning: command substitution: ignored null byte in input
/var/lib/aurora-test/bsync-kit/hvsweep2.sh: line 126: /sys/devices/platform/509188000.spmi/spmi-1/1-08/of_node/connector/label: No such file or directory
port0 dev=1-08 of=usb-pd label=? psy=tps6598x-source-psy-1-08  online=1  dr=[device] pr=[sink] opmode=usb_power_delivery partner=yes
/var/lib/aurora-test/bsync-kit/hvsweep2.sh: line 126: warning: command substitution: ignored null byte in input
port1 dev=1-0c of=usb-pd label=USB-C Left Back psy=tps6598x-source-psy-1-0c  online=1  dr=[host] device pr=source [sink] opmode=usb_power_delivery partner=yes
/var/lib/aurora-test/bsync-kit/hvsweep2.sh: line 126: warning: command substitution: ignored null byte in input
port2 dev=2-0c of=usb-pd label=USB-C Right psy=tps6598x-source-psy-2-0c  online=0  dr=[host] device pr=[source] sink opmode=usb_power_delivery partner=yes
/var/lib/aurora-test/bsync-kit/hvsweep2.sh: line 126: warning: command substitution: ignored null byte in input
port3 dev=1-0a of=usb-pd label=USB-C Left Front psy=tps6598x-source-psy-1-0a  online=0  dr=host [device] pr=source [sink] opmode=default partner=no
macsmc-ac: online=1; battery status=Full current_now=0
### boot + sleep history
boot -11 kernel=7.3.0-735485e60c8c-49092825627.1-aurora-edge end=unclean/none s2idle=0 deep=0 exits=0
boot -10 kernel=7.3.0-735485e60c8c-49092825627.1-aurora-edge end=unclean/none s2idle=0 deep=0 exits=0
boot  -9 kernel=7.3.0-735485e60c8c-49092825627.1-aurora-edge end=unclean/none s2idle=0 deep=0 exits=0
boot  -8 kernel=7.3.0-735485e60c8c-49092825627.1-aurora-edge end=unclean/none s2idle=0 deep=0 exits=0
boot  -7 kernel=7.3.0-735485e60c8c-49092825627.1-aurora-edge end=unclean/none s2idle=0 deep=0 exits=0
boot  -6 kernel=7.3.0-735485e60c8c-49092825627.1-aurora-edge end=unclean/none s2idle=0 deep=0 exits=0
boot  -5 kernel=7.3.0-735485e60c8c-49092825627.1-aurora-edge end=unclean/none s2idle=0 deep=0 exits=0
boot  -4 kernel=7.3.0-735485e60c8c-49092825627.1-aurora-edge end=unclean/none s2idle=0 deep=0 exits=0
boot  -3 kernel=7.3.0+ end=unclean/none s2idle=1 deep=0 exits=1
boot  -2 kernel=7.3.0+ end=reboot s2idle=3 deep=3 exits=6
boot  -1 kernel=7.3.0-gxb1214bn end=unclean/none s2idle=0 deep=0 exits=0
boot   0 kernel=7.3.0+ end=unclean/none s2idle=0 deep=0 exits=0
DONE
===== PART 4: pprow =====
kernel=7.3.0+ start profile=performance; policies: policy0[0 5 6 7 8] hwmax=4512000 policy1[1 2 3 4] hwmax=2592000 policy9[9 10 11 12 13] hwmax=4512000 
## ppd=balanced tuned=balanced platform-profile=balanced idle: Total System Power=10548mW 
  policy0 cpu0 1T spin: cur=3996000 scaling_max=4512000 Total System Power=24046mW 
  policy1 cpu1 1T spin: cur=2592000 scaling_max=2592000 Total System Power=13044mW 
  policy9 cpu9 1T spin: cur=4044000 scaling_max=4512000 Total System Power=24305mW 
## ppd=power-saver tuned=powersave platform-profile=low-power idle: Total System Power=5096mW 
  policy0 cpu0 1T spin: cur=2868000 scaling_max=2868000 Total System Power=9846mW 
  policy1 cpu1 1T spin: cur=2592000 scaling_max=2592000 Total System Power=7165mW 
  policy9 cpu9 1T spin: cur=2868000 scaling_max=2868000 Total System Power=9788mW 
## ppd=performance tuned=aurora-performance platform-profile=performance idle: Total System Power=5088mW 
  policy0 cpu0 1T spin: cur=4044000 scaling_max=4512000 Total System Power=18070mW 
  policy1 cpu1 1T spin: cur=2592000 scaling_max=2592000 Total System Power=7199mW 
  policy9 cpu9 1T spin: cur=4044000 scaling_max=4512000 Total System Power=17614mW 
## ppd=balanced tuned=balanced platform-profile=balanced idle: Total System Power=5217mW 
  policy0 cpu0 1T spin: cur=4044000 scaling_max=4512000 Total System Power=17661mW 
  policy1 cpu1 1T spin: cur=2592000 scaling_max=2592000 Total System Power=7194mW 
  policy9 cpu9 1T spin: cur=4044000 scaling_max=4512000 Total System Power=17797mW 
restored profile=performance platform-profile=performance
===== PART 5: lidrow-mic =====
20:14:46 before: fprintd = ([objectpath '/net/reactivated/Fprint/Device/0'],) | default_source = sgv2.mic.j616
20:14:48 emulated SW_LID created (open): fprintd = ([objectpath '/net/reactivated/Fprint/Device/0'],) | source = sgv2.mic.j616
20:14:48 lid CLOSED (SW_LID=1)
20:14:49 closed +1.0s: fprintd = (@ao [],) | source = sgv2.voicing.j616.monitor
20:14:51 closed +3.0s: fprintd = (@ao [],) | source = sgv2.voicing.j616.monitor
20:14:51 lid OPENED (SW_LID=0)
20:14:53 opened +2.0s: fprintd = ([objectpath '/net/reactivated/Fprint/Device/1'],) | source = sgv2.mic.j616
20:14:53 emulated device destroyed
20:14:55 after: fprintd = ([objectpath '/net/reactivated/Fprint/Device/1'],) | default_source = sgv2.mic.j616
===== POST-CHECK =====
selinux=Enforcing failed=0 next= oops=0
```

## SME follow-up (20:24, read-only, same boot)

07adaadd carries linux#6008 (32e972a891cf, arm64.nosme fallback on Apple SoCs with SME but no SVE; stopgap tracked in linux#5960). The sweep's SMSTART/RDSVL/SMSTOP probe got SIGILL (rc -4); this explains it.

```text
## j616s SME check 2026-12-15T20:24:06+11:00 uname=7.3.0+ boot=87e64ab5-415f-439d-a827-02c0353c624e
cpuinfo sme flags: []
sme_default_vector_length: cat: /proc/sys/abi/sme_default_vector_length: No such file or directory
cmdline: BOOT_IMAGE=(hd0,gpt5)/vmlinuz-7.3.0+ root=UUID=... ro rootflags=subvol=root rhgb quiet loglevel=3 rd.udev.log_level=3 systemd.show_status=auto panic=10 systemd.watchdog_sec=60
CPU features: SYS_ID_AA64PFR1_EL1[27:24]: forced to 0
CPU features: SYS_ID_AA64SMFR0_EL1[63:63]: already set to 0
CPU features: SYS_ID_AA64SMFR0_EL1[61:61]: already set to 0
CPU features: SYS_ID_AA64SMFR0_EL1[60:60]: already set to 0
... 9 SMFR0 fields forced to 0
boot -4: Linux version 7.3.0-735485e60c8c-49092825627.1-aurora-edge forced=0
boot -5: Linux version 7.3.0-735485e60c8c-49092825627.1-aurora-edge forced=0
```

## Media follow-up (20:29-20:33, same boot 87e64ab5, lock held, read-only)

ffmpeg prores_v4l2m2m on /dev/video17 (input nv16/nv24, 8 frames 1920x1080 testsrc2). The ffmpeg psnr filter pairs frames by timestamp and gave a false ~24 dB, so PSNR is per frame on raw decoded output (Y, 10-bit scale, 1/61 sampling). JPEG: v4l2-ctl m2m decode of a 640x480 JPEG on both apple-jpeg-dec nodes, PSNR vs FFmpeg software decode.

```text
## 2026-12-15T20:29:15+11:00 7.3.0+ boot=87e64ab5-415f-439d-a827-02c0353c624e
video10=apple-jpeg video11=apple-jpeg-dec video12=apple-jpeg video13=apple-jpeg-dec video17=apple-prores video18=apple-prores-decode 
prores enc profile=0 rc=0 bytes=770367 probe=[apco,yuv422p10le,8 ] psnr_vs_src=average:24.427828 err=
prores enc profile=3 rc=0 bytes=3473445 probe=[apch,yuv422p10le,8 ] psnr_vs_src=average:24.472096 err=
prores enc profile=4 rc=0 bytes=5572598 probe=[ap4h,yuv444p12le,8 ] psnr_vs_src=average:24.472247 err=
--- jpeg HW decode
640,480,yuvj420p
'JPEG' <- out (/dev/video11)
'NV12' 'NV16' 'NV24' <- cap
EOS EVENT
K
psnr_vs_sw_decode=average:27.964513
/dev/video11 rc=0 out_bytes=460800 fmt=	Width/Height : 1920/1088 	Pixel Format : 'NV12' (Y/UV 4:2:0) 
'JPEG' <- out (/dev/video13)
'NV12' 'NV16' 'NV24' <- cap
EOS EVENT
K
psnr_vs_sw_decode=average:27.964513
/dev/video13 rc=0 out_bytes=460800 fmt=	Width/Height : 1920/1088 	Pixel Format : 'NV12' (Y/UV 4:2:0) 
new dmesg errors: 0
per-frame Y PSNR vs source (raw, -fps_mode passthrough):
hw-p0 (Proxy apco) frames 8: 39.8 40.2 40.3 40.7 39.8 40.1 40.3 40.1
hw-p3 (HQ apch)    frames 8: 67.0 66.5 66.4 66.3 66.0 66.0 66.2 65.9
hw-p4 (4444 ap4h)  frames 8: 67.0 66.4 66.4 66.2 66.0 65.9 66.2 66.0
sw-p3 prores_ks reference : 61.1 61.3 61.2 61.0 61.0 61.0 60.5 60.6
```

## tb-p2p follow-up (20:34): direct USB4 link to J473 (0-1, 20 Gb/s x2)

```text
thunderbolt0     UP             169.254.155.73/16 fe80::[masked]/64 
peer=169.254.155.1
5 packets transmitted, 0 received, +5 errors, 100% packet loss, time 1216ms
pipe 5
20.0 Gb/s
2
3
peer6_found=yes
5 packets transmitted, 5 received, 0% packet loss, time 1220ms
rtt min/avg/max/mdev = 0.164/0.237/0.349/0.065 ms
```
IPv4: no 169.254 neighbour answered (the peer's link-local v4 address is unknown); IPv6 link-local 5/5.

## Deep sleep on saved 07adaadd (reused CAMERA-CAL receipt, same saved install, earlier boot a76d2fa1, 19:24-19:28)

CAMERA-CAL 3-resume gate: s2idle x3 then deep, suspend_stats fail=0, camera 20/20 frames after every wake (62,208,000 B). Journal excerpt:

```text
Dec 15 19:24:51 [host] kernel: PM: suspend entry (s2idle)
Dec 15 19:25:12 [host] kernel: PM: suspend devices took 0.228 seconds
Dec 15 19:25:12 [host] kernel: PM: suspend exit
Dec 15 19:27:05 [host] kernel: PM: suspend entry (s2idle)
Dec 15 19:27:11 [host] kernel: PM: suspend devices took 0.232 seconds
Dec 15 19:27:11 [host] kernel: PM: suspend exit
Dec 15 19:27:17 [host] kernel: PM: suspend entry (s2idle)
Dec 15 19:27:23 [host] kernel: PM: suspend devices took 0.227 seconds
Dec 15 19:27:23 [host] kernel: PM: suspend exit
Dec 15 19:27:29 [host] kernel: PM: suspend entry (deep)
Dec 15 19:27:36 [host] kernel: PM: suspend devices took 0.259 seconds
Dec 15 19:27:36 [host] kernel: PM: suspend exit
CAMERA_SLEEPS=boot,s2idle
CAMERA_SLEEPS=boot,s2idle,s2idle
CAMERA_SLEEPS=boot,s2idle,s2idle,s2idle
CAMERA_SLEEPS=boot,s2idle,s2idle,s2idle,deep
mem_sleep=s2idle [deep]
suspend_stats: success=1 fail=0
```

## Reboot + eDP refresh/VRR (20:33, same boot 87e64ab5, read-only)

```text
### reboot (journal, saved 07adaadd boot a76d2fa1 -> next)
-3 95d9e7e206ac4271a80a289edb76352e Tue 2026-12-15 19:13:35 AEDT Tue 2026-12-15 19:19:41 AEDT
-2 a76d2fa1faca472cba04320488ebbcdc Tue 2026-12-15 19:20:00 AEDT Tue 2026-12-15 19:51:36 AEDT
-1 cea03d1b97fb45c68c6302a366bacdc1 Tue 2026-12-15 19:51:57 AEDT Tue 2026-12-15 19:52:19 AEDT
0 87e64ab5415f439da82702c0353c624e Tue 2026-12-15 19:52:38 AEDT Tue 2026-12-15 20:33:09 AEDT
2026-12-15T19:20:00+11:00 [host] kernel: Linux version 7.3.0+ (aurora@cloud-build) (clang version 22.1.6 (https://github.co
2026-12-15T19:51:36+11:00 [host] systemd-shutdown[1]: Using hardware watchdog /dev/watchdog0: 'Apple SoC Watchdog', version 0.
2026-12-15T19:51:36+11:00 [host] systemd-shutdown[1]: Watchdog running with a hardware timeout of 1min.
2026-12-15T19:51:36+11:00 [host] systemd-shutdown[1]: Syncing filesystems and block devices.
2026-12-15T19:51:36+11:00 [host] systemd-shutdown[1]: Sending SIGTERM to remaining processes...
2026-12-15T19:51:57+11:00 [host] kernel: Linux version 7.3.0-gxb1214bn (aurora@cloud-build) (clang version 22.1.6
2026-12-15T19:52:19+11:00 [host] systemd-shutdown[1]: Syncing filesystems and block devices.
2026-12-15T19:52:19+11:00 [host] systemd-shutdown[1]: Sending SIGTERM to remaining processes...
### refresh + vrr (eDP)
card2-eDP-1 connected modes=2764x1788 3456x2234 3976x2572 4608x2980 
	50 vrr_capable:
		value: 1
--
	83 vrr_capable:
		value: 0
--

2764x1788@120.000 2764x1788@48.000 2764x1788@50.000 2764x1788@60.000 3456x2234@120.000 3456x2234@47.952 3456x2234@48.000 3456x2234@50.000 3456x2234@59.940 3456x2234@60.000 3976x2572@120.000 3976x2572@48.000 3976x2572@50.000 3976x2572@60.000 4608x2980@120.000 4608x2980@48.000 4608x2980@50.000 4608x2980@60.000 ```

## WoWLAN (20:33-20:37): magic packets (UDP:9, x5, broadcast + unicast) from the buildbox on the same /24, rtcwake -d rtc1 -s 90 backstop

Deep (mem): no wake from the packet; the RTC alarm woke it. Filed https://github.com/aurora-silicon/linux/issues/6376
```text
before=1797327215.935270734
0
rtcwake: wakeup from "mem" using rtc1 at Tue Dec 15 09:35:06 2026
after=1797327306.630159440
1
0
Dec 15 20:33:35.964958 [host] kernel: PM: suspend entry (deep)
Dec 15 20:35:06.626158 [host] kernel: ieee80211 phy0: brcmf_cfg80211_suspend: WoWLAN wakes only from suspend-to-idle here, sleeping without it
buildbox: packets sent 10 s after the Mac stopped answering; ping back 85.3 s after the first packet (RTC backstop)
```
s2idle (freeze): woke 0.45 s after the first magic packet (send epoch ...380.245, freeze exit ...380.695), 44 s before the RTC alarm. The Wi-Fi firmware kept answering ping during s2idle.
```text
before=1797327334.066800957
rtcwake: wakeup from "freeze" using rtc1 at Tue Dec 15 09:37:05 2026
after=1797327380.695231702
Dec 15 20:35:34.099325 [host] kernel: PM: suspend entry (s2idle)
Dec 15 20:36:20.708543 [host] kernel: PM: suspend exit
```

## Geekbench 6.7.1 (20:38-20:43, same boot 87e64ab5, AC 100%, user session)

- CPU: https://browser.geekbench.com/v6/cpu/19600184 (rc=0)
- Vulkan compute, Apple M4 Pro (G16S B1), Mesa 26.3.0-45 Borealis: https://browser.geekbench.com/v6/compute/7017090 (rc=0), 0 GPU fault lines in dmesg
