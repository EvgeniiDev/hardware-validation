# j473 sweep on saved default 07adaadd (BOARD-SYNC)

- Date: 2026-12-15 20:12-20:16 AEDT, lane BOARD-SYNC, zero-reboot silent sweep (lock held for the run, released after).
- Default install: aurora-silicon/linux 07adaadd88ab (7.3.0+, saved default), aura Stage 2 dev-8785b07e4bf4, Stage 1 1.0.0b20-179-gb8c198bd, OS/system fw 27.2.
- Kit: hvsweep-extra.sh + hvsweep.sh (gdm/root) + hvsweep2.sh (user session) + pprow.sh + lidrow-mic.py (emulated uinput SW_LID).
- Post-check: SELinux Enforcing, 0 failed units, next_entry empty, 0 oops. Serials/ECID omitted, MAC/BT addresses and SSID masked, hostnames redacted.
- Known kit faults in this run (not hardware results): PART 2 av1 + crypto-aes AF_ALG helper paths missing (PART 3 dm-crypt row is the AES result); device-security fwupdmgr option mismatch.

```text
===== PART 1: hvsweep-extra =====
### identity-and-packages
model=Apple Mac mini (M2, 2023) compat=apple,j473,apple,t8112,apple,arm-platform,
kernel=7.3.0+ uname_v=#1 SMP PREEMPT_DYNAMIC Tue, 15 Dec 2026 10:03:53 +1100
os-fw=27.2 sys-fw=27.2
stage1=1.0.0b20-179-gb8c198bd stage2=dev-8785b07e4bf4
boot_id=76080424-5c67-4127-8ec6-aeb3fccfd39b selinux=Enforcing failed=0
saved_entry=saved_entry=7ebac7681f1a4c23b42161b9c58009ba-7.3.0+ next_entry=
oops_count=0
/dev/nvme0n1p7  104G   49G   53G  49% /
/dev/nvme0n1p6  974M  493M  414M  55% /boot
/dev/nvme0n1p5  499M  251M  249M  51% /boot/efi
pkg: kernel-aurora-7.3.0-40.fc44.aurora.aarch64
pkg: mesa-aurora-vulkan-drivers-26.3.0-46.fc45.aurora.aarch64
pkg: mesa-aurora-dri-drivers-26.3.0-46.fc45.aurora.aarch64
pkg: mesa-aurora-libOpenCL-26.3.0-46.fc45.aurora.aarch64
pkg: speakerguardd-v2-1.0.0~alpha.2-0.75.20261211gitb9a33b4ca07f.fc45.aarch64
pkg: aurora-power-budget-0.1.13-12.fc45.noarch
pkg: aurora-platform-44-67.fc45.noarch
pkg: aurora-audio-4.1-26.fc45.noarch
pkg: alsa-ucm-conf-aurora-10-12.fc45.noarch
pkg: fwupd-2.1.10-1.fc45.aarch64
pkg: gnome-control-center-51.1-1.fc45.aurora4.aarch64
pkg: aurora-camera-denoise-0.1.0-16.fc45.aarch64
pkg: aurora-camera-denoise-framing-0.1.0-16.fc45.aarch64
pkg: uboot-aurora-2026.07-19.fc45.aarch64
pkg: update-aura-20261124-11.fc45.aurora.noarch
pkg: mutter-51.1-31.fc45.aurora.aarch64
pkg: gnome-shell-51.1-1.fc45.aurora12.aarch64
### secure-boot
lockdown=[none] integrity confidentiality
SecureBoot disabled
Platform is in Setup Mode
efivar SecureBoot=0
### device-security
Failed to parse arguments: Unknown option --no-auto-refresh
### hdcp
[    1.151244] apple-dcp 231c00000.dcp: HDCP: transmitter on SEP channel 5
[    1.151719] apple-dcp 271c00000.dcp: HDCP: transmitter on SEP channel 7
[    1.195215] apple-dcp 271c00000.dcp: HDCP: started the DP device endpoint 0x27
[    1.196585] apple-dcp 271c00000.dcp: HDCP: started the HDCP interface endpoint 0x2b
[    1.196902] apple-dcp 231c00000.dcp: HDCP: started the DP device endpoint 0x27
[    1.200377] apple-dcp 231c00000.dcp: HDCP: started the HDCP interface endpoint 0x2b
[    2.602782] apple-dcp 231c00000.dcp: AFK[ep:2b]: new service AppleDCPDPTXHDCP1Controller on channel 5
[    2.603722] apple-dcp 231c00000.dcp: AFK[ep:2b]: new service AppleDCPDPTXHDCP2Controller on channel 7
[   10.967393] apple_sep 25e400000.sep: attach: 7 endpoints advertised in 18 messages
[   13.257168] apple_sep 25e400000.sep: ready in 3118 ms: 12 endpoints (cntl sbio scrd sse hdcp xars sks xarm hibe pnon skdl stac), key store open
conn card1-DP-1: status=disconnected enabled=disabled
conn card1-DP-2: status=disconnected enabled=disabled
conn card1-HDMI-A-1: status=connected enabled=enabled
### capture-privacy-and-cam-led
### center-stage
        39. aurora-camera-denoise               [1.6.11, user@m2-mm, pid:1969]
 │      60. DisplayPort                         [alsa]
Video
 │      75. Apple AVE video encoder             [v4l2]
### nfc
[    8.339365] apple-stockholm 3-08: NCI 1.0 controller, manufacturer 0x04, firmware 880102d2, 5 RF interfaces; parked off
/sys/bus/spmi/drivers/apple-stockholm:
total 0
drwxr-xr-x. 2 root root     0 Dec 15 09:13 .
drwxr-xr-x. 5 root root     0 Dec 15 09:13 ..
lrwxrwxrwx. 1 root root     0 Dec 15 09:14 3-08 -> ../../../../devices/platform/soc/24a8d4000.spmi/spmi-3/3-08
--w-------. 1 root root 16384 Dec 15 09:14 bind
lrwxrwxrwx. 1 root root     0 Dec 15 09:13 module -> ../../../../module/apple_stockholm
--w-------. 1 root root 16384 Dec 15 09:14 uevent
--w-------. 1 root root 16384 Dec 15 09:14 unbind
### nvram-roundtrip
nvram_tool=aurora-nvram vars=36
readback=system:aurora-hv-test=bsync20261215
after_del=VariableNotFound
### tb-p2p-and-usb4
thunderbolt0     UP             XX:XX:XX:XX:XX:XX <BROADCAST,MULTICAST,UP,LOWER_UP> 
end0             UP             XX:XX:XX:XX:XX:XX <BROADCAST,MULTICAST,UP,LOWER_UP> 
tb 0-0: name=Apple Inc. iOS gen=4 rx=x tx=x auth=1
tb 0-1: name=Linux mbp gen= rx=20.0 Gb/sx2 tx=20.0 Gb/sx2 auth=
tb 0-1.0: name=  gen= rx=x tx=x auth=
tb 1-0: name=Apple Inc. iOS gen=4 rx=x tx=x auth=1
tb domain0: name=  gen= rx=x tx=x auth=
tb domain1: name=  gen= rx=x tx=x auth=
### speakers-silent-check
active
44	sgv2.voicing.j473	PipeWire	float32le 2ch 48000Hz	SUSPENDED
79	alsa_output.platform-238330000.audio-controller.HiFi__HDMI1__sink	PipeWire	s24-32le 2ch 48000Hz	SUSPENDED
80	alsa_output.platform-sound.HiFi__Headphones__sink	PipeWire	s32le 2ch 48000Hz	SUSPENDED
### vrr
       ├──1920x1080@120.000
       ├──1920x1080@60.000
       ├──1680x1050@60.000
       ├──1440x900@60.000
       ├──1280x1024@60.000
       ├──1280x960@60.000
       ├──1280x800@60.000
       ├──1280x720@60.000
       ├──1024x768@60.000
       ├──800x600@60.000
[    2.375928] apple-dcp 231c00000.dcp: set_digital_out_mode() color mode depth:10 format:0 colorimetry:10 eotf:0 range:0 vrr:0
### ane-check
total 0
drwxr-xr-x.  2 root root      60 Dec 15 09:13 .
drwxr-xr-x. 22 root root    4980 Dec 15 09:13 ..
crw-rw----+  1 root accel 261, 0 Dec 15 09:13 accel0
found_ane_bin=/var/lib/aurora-test/bsync/ane
found_ane_bin=/var/lib/aurora-test/hv-night/ane-h14
### s2idle-and-deep-this-boot
mem_sleep=s2idle [deep]
success=0
fail=0
spin-table CPUs can park: the boot object brings them back
apple-sleep 23b700000.sleep: deep sleep is the default: boot object resumes 0
EXTRA_DONE
===== PART 2: hvsweep =====
HOST Apple Mac mini (M2, 2023) kernel=7.3.0+ stage2=dev-8785b07e4bf4 osfw=27.2 boot=76080424-5c67-4127-8ec6-aeb3fccfd39b date=2026-12-15T09:14:31Z user=user
CMDLINE BOOT_IMAGE=(hd0,gpt6)/vmlinuz-7.3.0+ root=UUID=... ro rootflags=... rhgb quiet loglevel=3 rd.udev.log_level=3 systemd.show_status=auto panic=10 systemd.watchdog_sec=60
### boot
system=running failed_units=0 session=1 type=wayland state=active default_kernel=/boot/vmlinuz-7.3.0+ next_entry=empty selinux=Enforcing
RESULT boot working default kernel 7.3.0+ booted to a wayland active desktop session (0 failed units)
### stub-272
os-fw-version=27.2 stage2=dev-8785b07e4bf4
### display
card1-DP-1 status=disconnected enabled=disabled modes=
card1-DP-2 status=disconnected enabled=disabled modes=
card1-HDMI-A-1 status=connected enabled=enabled modes=1920x1080 1920x1080 1920x1080 
RESULT display untested no connected eDP
### notch
chosen show-notch=absent
cat: '/sys/class/drm/card*-eDP-*/modes': No such file or directory
card*-eDP-* modes: 
   ├──Current mode
Logical monitors:
└──Logical monitor #1
   ├──Scale: 1.0
### refresh
       ├──1920x1080@180.002
       ├──1920x1080@144.000
       ├──1920x1080@120.000
       ├──1920x1080@119.930
       ├──1920x1080@119.880
       ├──1920x1080@119.877
       ├──1920x1080@60.000
       ├──1920x1080@59.963
       ├──1920x1080@59.940
       ├──1920x1080@59.934
       ├──1920x1080@50.000
       ├──1680x1050@143.879
       ├──1680x1050@119.891
       ├──1680x1050@119.863
       ├──1680x1050@60.000
       ├──1680x1050@59.954
       ├──1680x1050@59.883
       ├──1600x900@143.926
       ├──1600x900@119.948
       ├──1600x900@119.837
       ├──1600x900@59.946
       ├──1600x900@59.825
       ├──1440x1080@143.798
       ├──1440x1080@119.925
### ext-display
card1-DP-1 status=disconnected enabled=disabled monitor= '' mode=[]
card1-DP-2 status=disconnected enabled=disabled monitor= '' mode=[]
card1-HDMI-A-1 status=connected enabled=enabled monitor=ACR 'QG270 S3' mode=['1920x1080']
### display-audio
 0 [AppleJ473      ]: macaudio - Mac mini J473
                      Mac mini J473
 8 [HDMI           ]: apple_dcp - Apple HDMI
                      Apple HDMI audio
 9 [USBC           ]: apple_dcp - Apple USB-C DisplayPort
                      Apple USB-C DisplayPort audio
44	sgv2.voicing.j473	PipeWire	float32le 2ch 48000Hz	SUSPENDED
79	alsa_output.platform-238330000.audio-controller.HiFi__HDMI1__sink	PipeWire	s24-32le 2ch 48000Hz	SUSPENDED
80	alsa_output.platform-sound.HiFi__Headphones__sink	PipeWire	s32le 2ch 48000Hz	SUSPENDED
### gpu
	apiVersion         = 1.4.363
	deviceName         = Apple M2 (G14G B0)
	driverName         = Borealis
	driverInfo         = Mesa 26.3.0-devel (git-e186063e44), Borealis, derived from Honeykrisp
	conformanceVersion = 0.0.0.0
{"schema":"gpubench-result/1","lane":"suite","test":"render.light","params":{},"mode":"queue","depth":1,"warmup_ms":100,"runs":2,"run_ms":200,"metrics":{"us_per_submit":{"unit":"us","better":"lower","median":344.8368,"p5":343.2315,"p95":346.4421,"n":2,"samples":[346.6205,343.0532]},"latency_us":{"unit":"us","better":"lower","median":310.146,"p5":283.6535,"p95":339.6417,"n":1160},"submit_cpu_us":{"unit":"us","better":"lower","median":39.25,"p5":33.8729,"p95":43.5851,"n":1160},"record_cpu_us":{"unit":"us","better":"lower","median":19.333,"p5":16.959,"p95":20.25,"n":1160},"gpu_us":{"unit":"us","better":"lower","median":75.5,"p5":74.75,"p95":78.625,"n":1308},"gpu_gap_us":{"unit":"us","better":"lower","median":365.334,"p5":337.7794,"p95":432.7767,"n":1308},"us_per_submit_timed":{"unit":"us","better":"lower","median":455.5809,"p5":451.8786,"p95":468.0933,"n":3,"samples":[469.4836,451.4673,455.5809]}},"counts":{"submits":1160},"status":"ok","primary":"us_per_submit"}
{"schema":"gpubench-result/1","lane":"suite","test":"render.light","params":{},"mode":"queue","depth":1,"executor":{"api":"gl","renderer":"Apple M2 (G14G B0)","vendor":"Mesa","version":"4.6 (Core Profile) Mesa 26.3.0-devel (git-e186063e44)","suite_sha":"ae90a40","loader_driver_override":"","compute":true,"timer_queries":true,"fma":true,"timer_bits":64},"warmup_ms":300,"runs":1,"run_ms":300,"metrics":{"us_per_submit":{"unit":"us","better":"lower","median":458.0153,"p5":458.0153,"p95":458.0153,"n":1,"samples":[458.0153]},"latency_us":{"unit":"us","better":"lower","median":444.125,"p5":417.55,"p95":498.2294,"n":655},"submit_cpu_us":{"unit":"us","better":"lower","median":63.75,"p5":56.6127,"p95":75.292,"n":655},"record_cpu_us":{"unit":"us","better":"lower","median":3.416,"p5":2.2917,"p95":3.916,"n":655},"gpu_us":{"unit":"us","better":"lower","median":279.458,"p5":263.6586,"p95":301.8414,"n":1837},"gpu_gap_us":{"unit":"us","better":"lower","median":197.041,"p5":171.7088,"p95":216.5334,"n":1837},"us_per_submit_timed":{"unit":"us","better":"lower","median":483.871,"p5":480.3871,"p95":504.4682,"n":3,"samples":[483.871,480,506.7568]}},"counts":{"submits":655},"status":"ok","primary":"us_per_submit"}
gpubench vk rc=0 gl rc=0
### gpu-rt-mesh
ext: VK_KHR_acceleration_structure VK_KHR_ray_query 
	rayQuery = true
device: Apple M2 (G14G B0) (Mesa 26.3.0-devel (git-e186063e44), Borealis, derived from Honeykrisp)
{"schema":"gpubench-result/1","lane":"rt","test":"rt.rays","params":{"kind":"coherent","rays":262144,"preset":"medium","mesh-tris":20000,"meshes":10,"instances":256,"water-tris":32768,"seed":1234,"tmax":400,"alpha":true},"mode":"queue","depth":1,"status":"ok","warmup_ms":200,"runs":3,"run_ms":250,"primary":"mrays_s","metrics":{"us_per_submit":{"unit":"us","better":"lower","median":3260.96,"p5":3250.21,"p95":3267.68,"n":3,"samples":[3260.96,3268.43,3249.01]},"mrays_s":{"unit":"Mray/s","better":"higher","median":80.39,"p5":80.22,"p95":80.65,"n":3,"samples":[80.39,80.2,80.68]},"latency_us":{"unit":"us","better":"lower","median":3207.50,"p5":3183.75,"p95":3506.23,"n":231},"record_cpu_us":{"unit":"us","better":"lower","median":7.375,"p5":6.917,"p95":8.875,"n":231},"submit_cpu_us":{"unit":"us","better":"lower","median":37.96,"p5":36.92,"p95":51.81,"n":231},"gpu_us":{"unit":"us","better":"lower","median":2865.29,"p5":2848.71,"p95":2886.27,"n":231},"gpu_gap_us":{"unit":"us","better":"lower","median":356.2,"p5":342.7,"p95":460.4,"n":230},"us_per_submit_timed":{"unit":"us","better":"lower","median":3243.25,"p5":3235.79,"p95":3332.77,"n":3,"samples":[3234.97,3243.25,3342.72]},"mrays_s_gpu":{"unit":"Mray/s","better":"higher","median":91.49,"p5":90.82,"p95":92.02,"n":231}},"counts":{"submits":231,"submits_timed":231},"info":{"api":"vulkan","device":"Apple M2 (G14G B0)","driver":"Mesa 26.3.0-devel (git-e186063e44), Borealis, derived from Honeykrisp","scene_unique_tris":231820,"scene_instanced_tris":5128474,"scene_instances":272,"scene_build_gpu_ms":12.3},"elapsed_s":1.832}
gpubench rt.rays rc=0
new gpu fault lines: 0
### gpu-neural
VK_KHR_cooperative_matrix
### speakers
  speakerguardd-v2-seat.path loaded active waiting Follow seat0's user for speaker protection (speakerguardd v2)
  speakerguardd-v2.service   loaded active running Speaker protection supervisor (in-graph, macOS-parity)
sgv2.voicing.j473
### headphones
	Name: sgv2.voicing.j473
	Name: alsa_output.platform-238330000.audio-controller.HiFi__HDMI1__sink
	Active Port: [Out] HDMI1
	Name: alsa_output.platform-sound.HiFi__Headphones__sink
		device.icon_name = "audio-headphones"
	Active Port: [Out] Headphones
numid=1,iface=CARD,name='Headphone Jack'   : values=off numid=17,iface=MIXER,name='Headphone Switch'   : values=on numid=26,iface=MIXER,name='Headphone Playback Mux' numid=13,iface=MIXER,name='Jack ADC HPF Switch'   : values=on numid=10,iface=MIXER,name='Jack ADC PGA Capture Volume'   : values=0 numid=9,iface=MIXER,name='Jack ADC Preamp Capture Volume'   : values=1 numid=11,iface=MIXER,name='Jack ADC WNF Switch'   : values=on numid=8,iface=MIXER,name='Jack DAC Playback Volume'   : values=230,230 numid=30,iface=MIXER,name='Jack DACA Select' numid=31,iface=MIXER,name='Jack DACB Select' numid=14,iface=MIXER,name='Jack HPF Corner Frequency'   : values=1 numid=15,iface=MIXER,name='Jack Impedance'   : values=0 numid=32,iface=MIXER,name='Jack SDOUT1 Select' numid=12,iface=MIXER,name='Jack WNF Corner Frequency'   : values=1 
### mics
default source=alsa_input.platform-sound.HiFi__Headset__source
mic rms -240.0 dBFS over 0 samples (room ambience)
### camera
node=
led=
### wifi
iface=wld0
	channel 1 (2412 MHz), width: 20 MHz, center1: 2412 MHz
	txpower 31.00 dBm
3 packets transmitted, 0 received, 100% packet loss, time 2081ms

### wifi-6ghz
6GHz channels enabled: 59 disabled: 0
country 00: DFS-UNSET
country 99: DFS-UNSET
associated freq=
scan-dump BSS on 6 GHz: 0
### wifi7
EHT lines: 0
### thread
no ieee802154 class device
### bluetooth
	Name: m2-mm
	Powered: yes
	Discovering: no
devices seen in 8 s scan: 23
### input
Device:                  231c00000.dcp	Capabilities:            keyboard pointer 
Device:                  Apple SMC power/lid events	Capabilities:            keyboard 
Device:                  Mac mini J473 Headphone Jack	Capabilities:            keyboard 
Device:                  Apple Inc. Magic Trackpad	Capabilities:            pointer gesture
Device:                  Ryan's Magic Keyboard	Capabilities:            keyboard 
### touchid
Impossible to get devices: GDBus.Error:org.freedesktop.DBus.Error.NameHasNoOwner: Could not activate remote peer 'net.reactivated.Fprint': unit failed
### sep
[   13.256508] apple_sep 25e400000.sep: bringup: the device tree describes no fingerprint sensor; /dev/sep-bio is not published
[   13.257168] apple_sep 25e400000.sep: ready in 3118 ms: 12 endpoints (cntl sbio scrd sse hdcp xars sks xarm hibe pnon skdl stac), key store open
[   13.705888] apple_sep 25e400000.sep: hwrng: registered after ready-phase survey (attempt 1)
[   14.388084] apple_sep 25e400000.sep: Touch ID: waits for the first password since this boot (as macOS after a restart); every verify is refused until then
/sys/bus/platform/drivers/apple_sep
hwrng current=apple-sep available=apple-sep none
hwrng read=64 bytes, distinct byte values in 4 KiB=257
trusted key add: 227506352
keyctl_read_alloc: Permission denied
trusted key len=0
### smc
macsmc_hwmon: Rail IR4l=19; Rail IR5b=23; Rail IR8b=35; Rail IRcl=79; AC Input Current=407; P-cluster IP0b=99; E-cluster IPbb=19; GPU IP1b=63; PMU IP2b=88; PMU IP4b=38; PMU IP7b=29; PMU IP7l=2; PMU IP9b=22; Fan=1705; AC Input Voltage=12177; PMU VP9l=1801; PMU VPdb=1252; Rail VR4l=734; Rail VR5b=781; Rail VR6b=787
macsmc_soc_die: 
fans: 1694 
ac_online=
N: Name="Apple SMC power/lid events"
rtc0=macsmc-rtc macsmc-rtc wakealarm=
rtc1=apple-pmu-rtc 23d714000.spmi:pmic@e:rtc wakealarm=yes
### battery
### magsafe + usb-pd
hid-XX:XX:XX:XX:XX:XX-battery-144: type=Battery online=1 usb_type= 
hid-XX:XX:XX:XX:XX:XX-battery-144: type=Battery online=1 usb_type= 
tps6598x-source-psy-0-0038: type=USB online=0 usb_type=C [PD] 
tps6598x-source-psy-0-003f: type=USB online=0 usb_type=[C] PD 
port0 dr=host [device] pr=[source] sink opmode=usb_power_delivery partner=yes 0.0
port1 dr=host [device] pr=source [sink] opmode=default partner=no 
0-0038 0-003f 
input8::capslock input8::compose input8::kana input8::numlock input8::scrolllock 
### cpu-info
CPU(s):                                  8
On-line CPU(s) list:                     0-7
Model name:                              Blizzard-M2
BIOS Model name:                         Apple M2 T8112 CPU @ 3.5GHz
CPU(s) scaling MHz:                      72%
CPU max MHz:                             2424.0000
CPU min MHz:                             600.0000
Model name:                              Avalanche-M2
BIOS Model name:                         Apple M2 T8112 CPU @ 3.5GHz
CPU(s) scaling MHz:                      19%
CPU max MHz:                             3504.0000
CPU min MHz:                             660.0000
policy0 cpus=0 1 2 3 max=2424000 min=600000 gov=schedutil
policy4 cpus=4 5 6 7 max=3504000 min=660000 gov=schedutil
RESULT cpu-info working online 0-7 (8 CPUs), 2 cpufreq clusters
### cpufreq
policy0 cpu0 idle=912000 busy=2424000 max=2424000 after=600000
policy4 cpu4 idle=660000 busy=3504000 max=3504000 after=660000
RESULT cpufreq working every cluster reaches >=95% of cpuinfo_max under 1-core load and drops after
### cpuidle
driver=apple_idle governor=menu
cpu0 WFI:+78x/0.2% CPU PD:+1609x/98.6%
cpu1 WFI:+121x/0.4% CPU PD:+1415x/93.0%
cpu2 WFI:+16x/0.0% CPU PD:+1257x/99.4%
cpu3 WFI:+17x/0.0% CPU PD:+1167x/99.0%
cpu4 WFI:+0x/0.0% CPU PD:+860x/99.6%
cpu5 WFI:+0x/0.0% CPU PD:+63x/103.9%
cpu6 WFI:+0x/0.0% CPU PD:+19x/103.8%
cpu7 WFI:+0x/0.0% CPU PD:+34x/102.8%
### perf-pmu
apple_avalanche_pmu apple_blizzard_pmu breakpoint kprobe software tracepoint uprobe 
paranoid=2
cpu0: cycles=1215016937 instructions=4081079496
cpu4: cycles=1745172849 instructions=10133988188
### sme

sme_default_vector_length=
sme exec rc=-4 
### sleep this boot
mem_sleep=s2idle [deep]
### reboot
  -2 4a0898edc26645b1b17f32d9eb0dd261 Tue 2026-12-15 09:05:58 UTC Tue 2026-12-15 09:11:57 UTC
  -1 4c65e7e0b0be4baf8d1121bc57ae217b Tue 2026-12-15 09:12:16 UTC Tue 2026-12-15 09:13:03 UTC
   0 760804245c6741278ec6aeb3fccfd39b Tue 2026-12-15 09:13:24 UTC Tue 2026-12-15 09:15:10 UTC
2026-12-15T09:13:03+00:00 m2-mm systemd-shutdown[1]: Watchdog running with a hardware timeout of 1min.
2026-12-15T09:13:03+00:00 m2-mm systemd-shutdown[1]: Syncing filesystems and block devices.
2026-12-15T09:13:03+00:00 m2-mm systemd-shutdown[1]: Sending SIGTERM to remaining processes...
prev boot kernel: Linux version 7.3.0-gxb1214bn
watchdog0 identity=Apple SoC Watchdog timeout=60 state=active
RuntimeWatchdogUSec=1min RebootWatchdogUSec=1min 
### nvram
/dev/mtd0 /dev/mtd0ro /dev/mtd1 /dev/mtd1ro /dev/mtd2 /dev/mtd2ro /dev/mtd3 /dev/mtd3ro /dev/mtd4 /dev/mtd4ro  /dev/mtd: by-name 
dev:    size   erasesize  name
mtd0: 00004000 00004000 "aura_stage1.log"
mtd1: 00100000 00001000 "nvram"
mtd2: 00004000 00004000 "aura_stage2.log"
mtd3: 00700000 00001000 "firmware"
mtd4: 00064000 00004000 "adt"
asahi-nvram read: 36 variables

### nvme
nvme0n1 APPLE SSD AP0256Z 233.8G nvme
discard_max_bytes=2199023255040
256 MiB fsync write 1303 MB/s, cold read 1215 MB/s, sha MATCH
/: 54.4 GiB (58458226688 bytes) trimmed
new nvme error lines: 0
### ane
crw-rw----+ 1 root accel 261, 0 Dec 15 09:13 accel0
[   10.934287] ane_t6021 26a000000.ane: H16 ANE: powered down
[   10.934292] ane_t6021 26a000000.ane: H16 ANE: idle: parked until the next request
### media nodes
video10=apple-jpeg video11=apple-jpeg-dec video12=apple-jpeg video13=apple-jpeg-dec video14=apple-prores video15=apple-prores-decode video16=apple-scaler video17=avd video18=apple-ave 
### video
v4l2convert v4l2h264enc v4l2h265enc v4l2jpegenc v4l2proresenc v4l2slh264dec v4l2slh265dec v4l2slvp9alphadec v4l2slvp9dec v4l2video12jpegenc 
h264: rc=0 frames=60 hw_md5=afe1f8b90959 sw_md5=afe1f8b90959 MATCH
hevc: rc=0 frames=60 hw_md5=c8edf2aa3279 sw_md5=c8edf2aa3279 MATCH
### av1
/var/lib/aurora-test/bsync-kit/hvsweep.sh: line 211: /var/lib/aurora-test/hvsweep/d-av1.yuv: No such file or directory
stat: cannot statx '/var/lib/aurora-test/hvsweep/d-av1.yuv': No such file or directory
/var/lib/aurora-test/bsync-kit/hvsweep.sh: line 211: /(640*360*3/2) : arithmetic syntax error: operand expected (error token is "/(640*360*3/2) ")
### video-enc
h264 enc rc=0 bytes=669617 h264,640,360,60 psnr=average:21.526749
h265 enc rc=0 bytes=790196 hevc,640,360,60 psnr=average:21.521267
### jpeg
jpeg enc rc=0 mjpeg,640,360 psnr=
### prores
/dev/video14=apple-prores
/dev/video15=apple-prores-decode
/dev/video14 out: 'NV16' 'P216' 'NV24' 'P416'  cap: 'PRES' 
/dev/video15 out: 'PRES' 'PRRW'  cap: 'NV16' 'P216' 'NV24' 'P416' 
### scaler
scaler rc=0 bytes=6220800 expect=5184000 psnr=average:8.815065
apple-scaler
### usb
Bus 001 Device 001: ID 1d6b:0002 Linux Foundation 2.0 root hub
Bus 001 Device 002: ID 2109:2817 VIA Labs, Inc. USB2.0 Hub             
Bus 002 Device 001: ID 1d6b:0003 Linux Foundation 3.0 root hub
Bus 002 Device 002: ID 2109:0817 VIA Labs, Inc. USB3.0 Hub             
Bus 002 Device 003: ID 090c:1000 Silicon Motion, Inc. - Taiwan (formerly Feiya Technology Corp.) Flash Drive
/:  Bus 001.Port 001: Dev 001, Class=root_hub, Driver=xhci_hcd/2p, 480M
    |__ Port 001: Dev 002, If 0, Class=Hub, Driver=hub/4p, 480M
/:  Bus 002.Port 001: Dev 001, Class=root_hub, Driver=xhci_hcd/2p, 10000M
    |__ Port 001: Dev 002, If 0, Class=Hub, Driver=hub/4p, 5000M
    |__ Port 002: Dev 003, If 0, Class=Mass Storage, Driver=usb-storage, 5000M
### usb4-pcie + tb5
0-0 name=Apple Inc. iOS gen=4 rx=x tx=x auth=1
0-1 name=Linux mbp gen= rx=20.0 Gb/sx2 tx=20.0 Gb/sx2 auth=
1-0 name=Apple Inc. iOS gen=4 rx=x tx=x auth=1
   |- name:          TBT5
   |- generation:    USB4
   |- status:        disconnected
-[0000:00]-+-00.0-[01]--+-00.0  Broadcom Inc. and subsidiaries BCM4388 802.11ax Dual Band Wireless LAN Controller
           |            \-00.1  Broadcom Inc. and subsidiaries BCM4388 Bluetooth Controller
           +-01.0-[02]----00.0  ASMedia Technology Inc. ASM2142/ASM3142 USB 3.1 Host Controller
           \-02.0-[03]----00.0  Broadcom Inc. and subsidiaries NetXtreme BCM57762 Gigabit Ethernet PCIe
### usb-a + ethernet + wol
thunderbolt0     UP             XX:XX:XX:XX:XX:XX <BROADCAST,MULTICAST,UP,LOWER_UP> 
end0             UP             XX:XX:XX:XX:XX:XX <BROADCAST,MULTICAST,UP,LOWER_UP> 
wld0             DOWN           XX:XX:XX:XX:XX:XX <NO-CARRIER,BROADCAST,MULTICAST,UP> 
end0:  Speed: 1000Mb/s; Duplex: Full; Supports Wake-on: g; Wake-on: g; Link detected: yes;
### hdmi-cec
/dev/cec0
Driver Info:
	Driver Name                : apple-dcp
	Adapter Name               : 231c00000.dcp
	Capabilities               : 0x0000035e
### sdcard
### sensors-aop
### kbd-backlight
no kbd_backlight led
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
### new kernel warnings during sweep
DONE
===== PART 3: hvsweep2 =====
HOST Apple Mac mini (M2, 2023) kernel=7.3.0+ stage2=dev-8785b07e4bf4 date=2026-12-15T09:15:18Z user=user
### gpu
user session=1 type=wayland
render.light api=None renderer=None version= us_per_submit_median=409.7987
render.light api=gl renderer=Apple M2 (G14G B0) version=4.6 (Core Profile) Mesa 26.3.0-devel (git-e186063e44) us_per_submit_median=375.9398
gpubench render.light vk rc=0 gl rc=0
### gpu-rt-mesh
device: Apple M2 (G14G B0) (Mesa 26.3.0-devel (git-e186063e44), Borealis, derived from Honeykrisp)
rt.rays {'us_per_submit': 3223.76, 'mrays_s': 81.32, 'latency_us': 3201.69, 'record_cpu_us': 7.583, 'submit_cpu_us': 37.83, 'gpu_us': 2864.94, 'gpu_gap_us': 362.4, 'us_per_submit_timed': 3238.47, 'mrays_s_gpu': 91.5}
gpubench rt.rays rc=0
new gpu fault lines: 0
### video
v4l2slh264dec v4l2slh265dec v4l2slvp9alphadec v4l2slvp9dec 
h264: rc=0 frames=60 hw_md5=afe1f8b90959 ref_md5=afe1f8b90959 BIT-EXACT
hevc: rc=0 frames=60 hw_md5=c8edf2aa3279 ref_md5=c8edf2aa3279 BIT-EXACT
vp9: rc=0 frames=60 hw_md5=fca3b51896a9 ref_md5=fca3b51896a9 BIT-EXACT
### av1
no v4l2slav1dec element (no AV1 decoder exposed)
### scaler
scaler 640x360->320x180 NV12 rc=0 bytes=5184000 expect=5184000 psnr_vs_ffmpeg_bilinear=average:35.773743
### crypto-aes (dm-crypt, apple driver vs CPU driver, bit-exact ciphertext)
cbc(aes) key=128 8MiB: cbc-aes-apple-sio ct=d95baa1484ba vs cbc-aes-ce ct=d95baa1484ba BIT-EXACT; decrypt roundtrip hw=OK
cbc(aes) key=256 8MiB: cbc-aes-apple-sio ct=f49aaace4fbb vs cbc-aes-ce ct=f49aaace4fbb BIT-EXACT; decrypt roundtrip hw=OK
ctr(aes) key=128 8MiB: ctr-aes-apple-sio ct=6e7c27969262 vs ctr-aes-ce ct=6e7c27969262 BIT-EXACT; decrypt roundtrip hw=OK
ctr(aes) key=256 8MiB: ctr-aes-apple-sio ct=a268bc22d1f7 vs ctr-aes-ce ct=a268bc22d1f7 BIT-EXACT; decrypt roundtrip hw=OK
driver       : ctr-aes-apple-sio
driver       : cbc-aes-apple-sio
apple driver refcnt/use: refcnt : 1 refcnt : 1 refcnt : 1 
### prores
dec=/dev/video15 enc=/dev/video14
prores HW decode rc=0 bytes=471040 psnr_vs_ffmpeg_decode=average:64.021787
EOS EVENT
K
prores HW encode bytes=0 icpf_at=-1
<
### sep
Joined session keyring: 140107165
trusted key add (session keyring): 614681303
sealed blob bytes=226
trusted source=
### mics
81	alsa_input.platform-sound.HiFi__Headset__source	PipeWire	s32le 1ch 48000Hz	SUSPENDED
internal source=
### camera (gst)
### type-c ports
/var/lib/aurora-test/bsync-kit/hvsweep2.sh: line 126: warning: command substitution: ignored null byte in input
port0 dev=0-0038 of=usb-pd label=USB-C Back-left psy=tps6598x-source-psy-0-0038  online=0  dr=host [device] pr=[source] sink opmode=usb_power_delivery partner=yes
/var/lib/aurora-test/bsync-kit/hvsweep2.sh: line 126: warning: command substitution: ignored null byte in input
port1 dev=0-003f of=usb-pd label=USB-C Back-right psy=tps6598x-source-psy-0-003f  online=0  dr=host [device] pr=source [sink] opmode=default partner=no
usb-pd@38: USB-C Back-left  magsafe=0
usb-pd@3f: USB-C Back-right  magsafe=0
macsmc-ac: online=; battery status= current_now=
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
boot  -2 kernel=7.3.0+ end=reboot s2idle=1 deep=0 exits=1
boot  -1 kernel=7.3.0-gxb1214bn end=unclean/none s2idle=0 deep=0 exits=0
boot   0 kernel=7.3.0+ end=unclean/none s2idle=0 deep=0 exits=0
DONE
===== PART 4: pprow =====
kernel=7.3.0+ start profile=balanced; policies: policy0[0 1 2 3] hwmax=2424000 policy4[4 5 6 7] hwmax=3504000 
## ppd=balanced tuned=Itseemsthattuneddaemonisnotrunning,presetprofileisnotactivated.
balanced platform-profile=balanced idle: Total System Power=4797mW 
  policy0 cpu0 1T spin: cur=2424000 scaling_max=2424000 Total System Power=6278mW 
  policy4 cpu4 1T spin: cur=3504000 scaling_max=3504000 Total System Power=12063mW 
## ppd=power-saver tuned=Itseemsthattuneddaemonisnotrunning,presetprofileisnotactivated.
balanced platform-profile=low-power idle: Total System Power=4784mW 
  policy0 cpu0 1T spin: cur=2004000 scaling_max=2004000 Total System Power=5892mW 
  policy4 cpu4 1T spin: cur=1968000 scaling_max=1968000 Total System Power=7051mW 
## ppd=performance tuned=Itseemsthattuneddaemonisnotrunning,presetprofileisnotactivated.
balanced platform-profile=performance idle: Total System Power=4785mW 
  policy0 cpu0 1T spin: cur=2424000 scaling_max=2424000 Total System Power=6258mW 
  policy4 cpu4 1T spin: cur=3504000 scaling_max=3504000 Total System Power=11930mW 
## ppd=balanced tuned=Itseemsthattuneddaemonisnotrunning,presetprofileisnotactivated.
balanced platform-profile=balanced idle: Total System Power=4819mW 
  policy0 cpu0 1T spin: cur=2424000 scaling_max=2424000 Total System Power=6242mW 
  policy4 cpu4 1T spin: cur=3504000 scaling_max=3504000 Total System Power=11966mW 
restored profile=balanced platform-profile=balanced
===== POST-CHECK =====
selinux=Enforcing failed=0 next= oops=0
```
