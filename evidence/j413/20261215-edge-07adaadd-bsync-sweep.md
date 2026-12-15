# j413 sweep on saved default 07adaadd (BOARD-SYNC)

- Date: 2026-12-15 20:12-20:16 AEDT, lane BOARD-SYNC, zero-reboot silent sweep (lock held for the run, released after).
- Default install: aurora-silicon/linux 07adaadd88ab (7.3.0+, saved default), aura Stage 2 dev-8785b07e4bf4, Stage 1 1.0.0b20-179-gb8c198bd, OS/system fw 27.2.
- Kit: hvsweep-extra.sh + hvsweep.sh (gdm/root) + hvsweep2.sh (user session) + pprow.sh + lidrow-mic.py (emulated uinput SW_LID).
- Post-check: SELinux Enforcing, 0 failed units, next_entry empty, 0 oops. Serials/ECID omitted, MAC/BT addresses and SSID masked, hostnames redacted.
- Known kit faults in this run (not hardware results): PART 2 av1 + crypto-aes AF_ALG helper paths missing (PART 3 dm-crypt row is the AES result); device-security fwupdmgr option mismatch.

```text
===== PART 1: hvsweep-extra =====
### identity-and-packages
model=Apple MacBook Air (13-inch, M2, 2022) compat=apple,j413,apple,t8112,apple,arm-platform,
kernel=7.3.0+ uname_v=#1 SMP PREEMPT_DYNAMIC Tue, 15 Dec 2026 10:03:53 +1100
os-fw=27.2 sys-fw=27.2
stage1=1.0.0b20-179-gb8c198bd stage2=dev-8785b07e4bf4
boot_id=d95d7714-6780-45bd-9138-d6e2d72968da selinux=Enforcing failed=0
saved_entry=saved_entry=94373803a51445d0ac819938bea1778a-7.3.0+ next_entry=
oops_count=0
/dev/nvme0n1p6   61G   12G   47G  21% /
/dev/nvme0n1p5  974M  719M  188M  80% /boot
/dev/nvme0n1p4  499M  302M  198M  61% /boot/efi
pkg: kernel-aurora-7.3.0-47.fc45.aurora.aarch64
pkg: kernel-aurora-7.3.0-59.fc45.aurora.aarch64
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
pkg: uboot-aurora-2026.07-20.fc44.aarch64
pkg: update-aura-20261124-2.fc45.aurora.noarch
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
conn card1-DP-1: status=disconnected enabled=disabled
conn card1-DP-2: status=disconnected enabled=disabled
drm_info parse err: 'list' object has no attribute 'items'
### capture-privacy-and-cam-led
/sys/class/video4linux/video0/capture_privacy_indicator=kernel
### center-stage
        33. aurora-camera-denoise               [1.6.11, user@[host], pid:4565]
Video
### nfc
/sys/bus/spmi/drivers/apple-stockholm:
total 0
drwxr-xr-x. 2 root root     0 Dec 15 20:10 .
drwxr-xr-x. 5 root root     0 Dec 15 20:10 ..
lrwxrwxrwx. 1 root root     0 Dec 15 20:12 3-0c -> ../../../../devices/platform/soc/24a8d4000.spmi/spmi-3/3-0c
--w-------. 1 root root 16384 Dec 15 20:12 bind
lrwxrwxrwx. 1 root root     0 Dec 15 20:10 module -> ../../../../module/apple_stockholm
--w-------. 1 root root 16384 Dec 15 20:12 uevent
--w-------. 1 root root 16384 Dec 15 20:12 unbind
### nvram-roundtrip
nvram_tool=aurora-nvram vars=33
readback=system:aurora-hv-test=bsync20261215
after_del=VariableNotFound
### tb-p2p-and-usb4
tb 0-0: name=Apple Inc. iOS gen=4 rx=x tx=x auth=1
tb 1-0: name=Apple Inc. iOS gen=4 rx=x tx=x auth=1
tb domain0: name=  gen= rx=x tx=x auth=
tb domain1: name=  gen= rx=x tx=x auth=
### speakers-silent-check
active
36	auto_null	PipeWire	float32le 2ch 48000Hz	SUSPENDED
### vrr
[ 6051.891951] apple-dcp 231c00000.dcp: set_digital_out_mode() color mode depth:8 format:0 colorimetry:16 eotf:0 range:0 vrr:0
[ 6277.991519] apple-dcp 231c00000.dcp: set_digital_out_mode() color mode depth:8 format:0 colorimetry:16 eotf:0 range:0 vrr:0
[ 6287.919578] apple-dcp 231c00000.dcp: set_digital_out_mode() color mode depth:8 format:0 colorimetry:16 eotf:0 range:0 vrr:0
[ 6297.955032] apple-dcp 231c00000.dcp: set_digital_out_mode() color mode depth:8 format:0 colorimetry:16 eotf:0 range:0 vrr:0
### ane-check
total 0
drwxr-xr-x.  2 root root      60 Dec 15 17:59 .
drwxr-xr-x. 21 root root    5140 Dec 15 19:45 ..
crw-rw----+  1 root accel 261, 0 Dec 15 17:59 accel0
found_ane_bin=/var/lib/aurora-test/bsync/ane
found_ane_bin=/var/lib/aurora-test/bsync/ane-add
found_ane_bin=/var/lib/aurora-test/hv-night/ane-h14
### s2idle-and-deep-this-boot
mem_sleep=s2idle [deep]
success=6
fail=0
spin-table CPUs can park: the boot object brings them back
apple-sleep 23b700000.sleep: deep sleep is the default: boot object resumes 0
PM: suspend entry (s2idle)
PM: suspend exit
PM: suspend entry (deep)
apple-sleep 23b700000.sleep: back from sleep, boot object resumes 0 -> 1
PM: suspend exit
PM: suspend entry (deep)
apple-sleep 23b700000.sleep: back from sleep, boot object resumes 1 -> 2
PM: suspend exit
PM: suspend entry (s2idle)
PM: suspend exit
PM: suspend entry (s2idle)
PM: suspend exit
PM: suspend entry (deep)
apple-sleep 23b700000.sleep: back from sleep, boot object resumes 2 -> 3
PM: suspend exit
EXTRA_DONE
===== PART 2: hvsweep =====
HOST Apple MacBook Air (13-inch, M2, 2022) kernel=7.3.0+ stage2=dev-8785b07e4bf4 osfw=27.2 boot=d95d7714-6780-45bd-9138-d6e2d72968da date=2026-12-15T09:12:24Z user=gdm-greeter
CMDLINE BOOT_IMAGE=(hd0,gpt5)/vmlinuz-7.3.0+ root=UUID=... ro rootflags=... rhgb quiet loglevel=3 rd.udev.log_level=3 systemd.show_status=auto rootflags=...
### boot
system=running failed_units=0 session=c1 type=wayland state=active default_kernel=/boot/vmlinuz-7.3.0+ next_entry=empty selinux=Enforcing
RESULT boot working default kernel 7.3.0+ booted to a wayland active desktop session (0 failed units)
### stub-272
os-fw-version=27.2 stage2=dev-8785b07e4bf4
### display
card1-DP-1 status=disconnected enabled=disabled modes=
card1-DP-2 status=disconnected enabled=disabled modes=
card1-eDP-1 status=connected enabled=enabled modes=2560x1664 5120x3328 4268x2776 
apple-panel-bl max=525 was=218 set=262 actual=233 restored=218
RESULT display working card1-eDP-1 connected 2560x1664, backlight write taken and restored (see lines)
### notch
chosen show-notch=present
card1-eDP-1 modes: 2048x1332 2560x1664 2944x1912 3412x2216 3840x2496 4268x2776 5120x3328 
/proc/device-tree/soc/dcp@231c00000 notch-height=00000040
/proc/device-tree/soc/dcp@231c00000 notch-height=00000040
└──Monitor eDP-1 (Built-in display)
   ├──Current mode
Logical monitors:
└──Logical monitor #1
   ├──Scale: 2.0
       └──eDP-1 (Built-in display)
### refresh
       ├──5120x3328@60.000
       ├──4268x2776@60.000
       ├──3840x2496@60.000
       ├──3412x2216@60.000
       ├──2944x1912@60.000
       ├──2560x1664@60.000
       └──2048x1332@60.000
### ext-display
card1-DP-1 status=disconnected enabled=disabled monitor= '' mode=[]
card1-DP-2 status=disconnected enabled=disabled monitor= '' mode=[]
### display-audio
 0 [AppleJ413Mic   ]: aop_audio - MacBook Air Microphones
                      MacBook Air Microphones
 1 [AppleJ413      ]: macaudio - MacBook Air J413
                      MacBook Air J413
 8 [DisplayPort    ]: apple_dcp - Apple DisplayPort
                      Apple DisplayPort audio
 9 [USBC           ]: apple_dcp - Apple USB-C DisplayPort
                      Apple USB-C DisplayPort audio
45	sgv2.voicing.j413	PipeWire	float32le 12ch 48000Hz	SUSPENDED
### gpu
	apiVersion         = 1.4.363
	deviceName         = Apple M2 (G14G B0)
	driverName         = Borealis
	driverInfo         = Mesa 26.3.0-devel (git-e186063e44), Borealis, derived from Honeykrisp
	conformanceVersion = 0.0.0.0
{"schema":"gpubench-result/1","lane":"suite","test":"render.light","params":{},"mode":"queue","depth":1,"warmup_ms":100,"runs":2,"run_ms":200,"metrics":{"us_per_submit":{"unit":"us","better":"lower","median":335.5941,"p5":333.0602,"p95":338.1279,"n":2,"samples":[332.7787,338.4095]},"latency_us":{"unit":"us","better":"lower","median":317.959,"p5":269.4237,"p95":344.3293,"n":1192},"submit_cpu_us":{"unit":"us","better":"lower","median":39.25,"p5":26.1066,"p95":42.2269,"n":1192},"record_cpu_us":{"unit":"us","better":"lower","median":19.5415,"p5":13.083,"p95":21.0609,"n":1192},"gpu_us":{"unit":"us","better":"lower","median":51.8545,"p5":51.1661,"p95":83.875,"n":1624},"gpu_gap_us":{"unit":"us","better":"lower","median":298.542,"p5":256.8526,"p95":396.9519,"n":1624},"us_per_submit_timed":{"unit":"us","better":"lower","median":348.4321,"p5":344.1216,"p95":419.4586,"n":3,"samples":[348.4321,343.6426,427.3504]}},"counts":{"submits":1192},"status":"ok","primary":"us_per_submit"}
{"schema":"gpubench-result/1","lane":"suite","test":"render.light","params":{},"mode":"queue","depth":1,"executor":{"api":"gl","renderer":"Apple M2 (G14G B0)","vendor":"Mesa","version":"4.6 (Core Profile) Mesa 26.3.0-devel (git-e186063e44)","suite_sha":"ae90a40","loader_driver_override":"","compute":true,"timer_queries":true,"fma":true,"timer_bits":64},"warmup_ms":300,"runs":1,"run_ms":300,"metrics":{"us_per_submit":{"unit":"us","better":"lower","median":340.5221,"p5":340.5221,"p95":340.5221,"n":1,"samples":[340.5221]},"latency_us":{"unit":"us","better":"lower","median":340.334,"p5":205.334,"p95":457.918,"n":881},"submit_cpu_us":{"unit":"us","better":"lower","median":65.417,"p5":17.75,"p95":76.667,"n":881},"record_cpu_us":{"unit":"us","better":"lower","median":3.25,"p5":0.833,"p95":3.958,"n":881},"gpu_us":{"unit":"us","better":"lower","median":294.1045,"p5":280,"p95":321.3274,"n":1788},"gpu_gap_us":{"unit":"us","better":"lower","median":200.042,"p5":181.0833,"p95":218.2619,"n":1788},"us_per_submit_timed":{"unit":"us","better":"lower","median":503.3557,"p5":502.5969,"p95":504.1171,"n":3,"samples":[504.2017,503.3557,502.5126]}},"counts":{"submits":881},"status":"ok","primary":"us_per_submit"}
gpubench vk rc=0 gl rc=0
### gpu-rt-mesh
ext: VK_KHR_acceleration_structure VK_KHR_ray_query 
	rayQuery = true
device: Apple M2 (G14G B0) (Mesa 26.3.0-devel (git-e186063e44), Borealis, derived from Honeykrisp)
{"schema":"gpubench-result/1","lane":"rt","test":"rt.rays","params":{"kind":"coherent","rays":262144,"preset":"medium","mesh-tris":20000,"meshes":10,"instances":256,"water-tris":32768,"seed":1234,"tmax":400,"alpha":true},"mode":"queue","depth":1,"status":"ok","warmup_ms":200,"runs":3,"run_ms":250,"primary":"mrays_s","metrics":{"us_per_submit":{"unit":"us","better":"lower","median":3899.32,"p5":3886.37,"p95":3900.95,"n":3,"samples":[3884.93,3901.13,3899.32]},"mrays_s":{"unit":"Mray/s","better":"higher","median":67.23,"p5":67.2,"p95":67.45,"n":3,"samples":[67.48,67.2,67.23]},"latency_us":{"unit":"us","better":"lower","median":3878.14,"p5":3836.31,"p95":3921.98,"n":195},"record_cpu_us":{"unit":"us","better":"lower","median":7.708,"p5":7.154,"p95":9.55,"n":195},"submit_cpu_us":{"unit":"us","better":"lower","median":39.38,"p5":37.77,"p95":48.71,"n":195},"gpu_us":{"unit":"us","better":"lower","median":3554.96,"p5":3538.02,"p95":3577.54,"n":191},"gpu_gap_us":{"unit":"us","better":"lower","median":356.9,"p5":343.1,"p95":434.4,"n":190},"us_per_submit_timed":{"unit":"us","better":"lower","median":3953.99,"p5":3949.59,"p95":3967.53,"n":3,"samples":[3953.99,3949.11,3969.04]},"mrays_s_gpu":{"unit":"Mray/s","better":"higher","median":73.74,"p5":73.27,"p95":74.09,"n":191}},"counts":{"submits":195,"submits_timed":191},"info":{"api":"vulkan","device":"Apple M2 (G14G B0)","driver":"Mesa 26.3.0-devel (git-e186063e44), Borealis, derived from Honeykrisp","scene_unique_tris":231820,"scene_instanced_tris":5128474,"scene_instances":272,"scene_build_gpu_ms":14.32},"elapsed_s":1.887}
gpubench rt.rays rc=0
new gpu fault lines: 0
### gpu-neural
VK_KHR_cooperative_matrix
### speakers
  speakerguardd-v2-seat.path loaded active waiting Follow seat0's user for speaker protection (speakerguardd v2)
  speakerguardd-v2.service   loaded active running Speaker protection supervisor (in-graph, macOS-parity)
sgv2.voicing.j413
### headphones
	Name: sgv2.voicing.j413
numid=1,iface=CARD,name='Headphone Jack'   : values=off numid=32,iface=MIXER,name='Headphone Switch'   : values=off numid=41,iface=MIXER,name='Headphone Playback Mux' numid=28,iface=MIXER,name='Jack ADC HPF Switch'   : values=on numid=25,iface=MIXER,name='Jack ADC PGA Capture Volume'   : values=24 numid=24,iface=MIXER,name='Jack ADC Preamp Capture Volume'   : values=1 numid=26,iface=MIXER,name='Jack ADC WNF Switch'   : values=on numid=23,iface=MIXER,name='Jack DAC Playback Volume'   : values=230,230 numid=54,iface=MIXER,name='Jack DACA Select' numid=55,iface=MIXER,name='Jack DACB Select' numid=29,iface=MIXER,name='Jack HPF Corner Frequency'   : values=1 numid=30,iface=MIXER,name='Jack Impedance'   : values=0 numid=56,iface=MIXER,name='Jack SDOUT1 Select' numid=27,iface=MIXER,name='Jack WNF Corner Frequency'   : values=1 
### mics
default source=effect_output.j413-mic
mic rms -39.4 dBFS over 149914 samples (room ambience)
### camera
node=/dev/video0
led=
	[0]: 'NV12' (Y/UV 4:2:0)
		Size: Discrete 1080x1920
		Size: Discrete 1280x720
		Size: Discrete 1280x960
		Size: Discrete 1328x1760
		Size: Discrete 1440x1440
		Size: Discrete 1440x1920
		Size: Discrete 1760x1328
		Size: Discrete 1920x1080
		Size: Discrete 1920x1440
		Size: Discrete 480x640
		Size: Discrete 640x480
capture rc=0 bytes=93312000 uniq_bytes_sample=20 led_during= led_after=
### wifi
iface=wld0
Connected to XX:XX:XX:XX:XX:XX (on wld0)
	SSID: [masked]
	freq: 5785.0
	signal: -53 dBm
	rx bitrate: 400.0 MBit/s
	tx bitrate: 400.0 MBit/s
	channel 157 (5785 MHz), width: 40 MHz, center1: 5795 MHz
	txpower 31.00 dBm
3 packets transmitted, 3 received, 0% packet loss, time 2003ms
rtt min/avg/max/mdev = 5.229/5.312/5.363/0.059 ms
### wifi-6ghz
6GHz channels enabled: 0 disabled: 0
country AU: DFS-ETSI
country 99: DFS-UNSET
associated freq=5785
scan-dump BSS on 6 GHz: 0
### wifi7
EHT lines: 0
### thread
no ieee802154 class device
### bluetooth
	Name: aurora
	Powered: yes
	Discovering: no
devices seen in 8 s scan: 29
### input
Device:                  Apple SMC power/lid events	Capabilities:            keyboard switch
Device:                  Apple MTP multi-touch	Capabilities:            pointer gesture
Device:                  Apple MTP multi-touch Force Click	Capabilities:            keyboard 
Device:                  Apple MTP keyboard	Capabilities:            keyboard 
Device:                  MacBook Air J413 Headphone Jack	Capabilities:            keyboard 
### touchid
found 1 devices
Device at /net/reactivated/Fprint/Device/0
Using device /net/reactivated/Fprint/Device/0
ListEnrolledFingers failed: GDBus.Error:net.reactivated.Fprint.Error.PermissionDenied: Not Authorized: net.reactivated.fprint.device.verify
### sep
[ 6052.697868] apple_sep 25e400000.sep: the enclave is back from its sleep request
[ 6298.770447] apple_sep 25e400000.sep: the enclave is back from its sleep request
/sys/bus/platform/drivers/apple_sep
hwrng current=apple-sep available=apple-sep none
hwrng read=64 bytes, distinct byte values in 4 KiB=257
trusted key add: 415665708
keyctl_read_alloc: Permission denied
trusted key len=0
### smc
macsmc_battery: temp=24400; 
macsmc_ac: 
macsmc_hwmon: Rail IR4l=12; Rail IR5b=17; Rail IR8b=41; Rail IRcl=31; PMU IP8l=19; PMU IPBR=30; PMU IPkl=0; AC Input Current=863; P-cluster IP0b=56; E-cluster IPbb=22; GPU IP1b=62; PMU IP2b=125; PMU IP4b=30; PMU IP7b=19; PMU IP7l=2; PMU IP9b=19; Charger Input Voltage=4940; PMU VP9b=836; PMU VP9l=1801; PMU VPdb=12
macsmc_soc_die: 
fans: 
ac_online=1
N: Name="Apple SMC power/lid events"
rtc0=macsmc-rtc macsmc-rtc wakealarm=
rtc1=apple-pmu-rtc 23d714000.spmi:pmic@e:rtc wakealarm=yes
### battery
status=Full
capacity=100
cycle_count=97
voltage_now=13119000
current_now=0
energy_full=50285400
energy_full_design=52018200
charge_control_end_threshold=100
charge_behaviour=[auto] inhibit-charge force-discharge auto-discharge
limit write: set 80 -> read 80, restored 100
### magsafe + usb-pd
macsmc-ac: type=Mains online=1 usb_type= 
macsmc-battery: type=Battery online= usb_type= POWER_SUPPLY_VOLTAGE_MAX=13319000 POWER_SUPPLY_VOLTAGE_NOW=13119000 
tps6598x-source-psy-0-0038: type=USB online=1 usb_type=C [PD] 
tps6598x-source-psy-0-003a: type=USB online=0 usb_type=[C] PD 
tps6598x-source-psy-0-003f: type=USB online=0 usb_type=[C] PD 
port0 dr=[device] pr=[sink] opmode=default partner=no 
port1 dr=host [device] pr=source [sink] opmode=default partner=no 
port2 dr=[host] device pr=source [sink] opmode=usb_power_delivery partner=yes 0.0
0-0038 0-003a 0-003f 
input7::capslock input7::compose input7::kana input7::numlock input7::scrolllock kbd_backlight 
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
CPU(s) scaling MHz:                      34%
CPU max MHz:                             3504.0000
CPU min MHz:                             660.0000
policy0 cpus=0 1 2 3 max=2424000 min=600000 gov=schedutil
policy4 cpus=4 5 6 7 max=3504000 min=660000 gov=schedutil
RESULT cpu-info working online 0-7 (8 CPUs), 2 cpufreq clusters
### cpufreq
policy0 cpu0 idle=1752000 busy=2424000 max=2424000 after=1752000
policy4 cpu4 idle=660000 busy=3504000 max=3504000 after=660000
RESULT cpufreq working every cluster reaches >=95% of cpuinfo_max under 1-core load and drops after
### cpuidle
driver=apple_idle governor=menu
cpu0 WFI:+1x/0.0% CPU PD:+398x/98.9%
cpu1 WFI:+53x/0.2% CPU PD:+626x/96.4%
cpu2 WFI:+4x/0.0% CPU PD:+454x/98.5%
cpu3 WFI:+6x/0.0% CPU PD:+500x/97.0%
cpu4 WFI:+0x/0.0% CPU PD:+219x/98.9%
cpu5 WFI:+1x/0.0% CPU PD:+153x/99.3%
cpu6 WFI:+0x/0.0% CPU PD:+142x/100.4%
cpu7 WFI:+0x/0.0% CPU PD:+137x/100.4%
### perf-pmu
apple_avalanche_pmu apple_blizzard_pmu breakpoint kprobe software tracepoint uprobe 
paranoid=2
cpu0: cycles=1214459419 instructions=4048646548
cpu4: cycles=1653002372 instructions=9562402496
### sme

sme_default_vector_length=
sme exec rc=-4 
### sleep this boot
mem_sleep=s2idle [deep]
      3 PM: suspend entry (deep)
      3 PM: suspend entry (s2idle)
      6 PM: suspend exit
### reboot
  -2 4f7784cbada546ae977b02ee77c1d028 Tue 2026-12-15 17:13:58 AEDT Tue 2026-12-15 17:53:16 AEDT
  -1 e6bdddd70d394fc6a205899192fd20a4 Tue 2026-12-15 17:53:29 AEDT Tue 2026-12-15 17:58:58 AEDT
   0 d95d7714678045bd9138d6e2d72968da Tue 2026-12-15 17:59:10 AEDT Tue 2026-12-15 20:13:06 AEDT
2026-12-15T17:58:58+11:00 [host] systemd-shutdown[1]: Watchdog running with a hardware timeout of 2min.
2026-12-15T17:58:58+11:00 [host] systemd-shutdown[1]: Syncing filesystems and block devices.
2026-12-15T17:58:58+11:00 [host] systemd-shutdown[1]: Sending SIGTERM to remaining processes...
prev boot kernel: Linux version 7.3.0+
watchdog0 identity=Apple SoC Watchdog timeout=30 state=inactive
RuntimeWatchdogUSec=0 RebootWatchdogUSec=2min 
### nvram
/dev/mtd0 /dev/mtd0ro /dev/mtd1 /dev/mtd1ro /dev/mtd2 /dev/mtd2ro /dev/mtd3 /dev/mtd3ro /dev/mtd4 /dev/mtd4ro  /dev/mtd: by-name 
dev:    size   erasesize  name
mtd0: 00004000 00004000 "aura_stage1.log"
mtd1: 00004000 00004000 "aura_stage2.log"
mtd2: 00060000 00004000 "adt"
mtd3: 00100000 00001000 "nvram"
mtd4: 00700000 00001000 "firmware"
asahi-nvram read: 33 variables

### nvme
nvme0n1 APPLE SSD AP0256Z 233.8G nvme
discard_max_bytes=2199023255040
256 MiB fsync write 1299 MB/s, cold read 1278 MB/s, sha MATCH
/: 48.5 GiB (52031221760 bytes) trimmed
new nvme error lines: 0
### ane
crw-rw----+ 1 root accel 261, 0 Dec 15 17:59 accel0
### media nodes
video0=apple-isp video10=apple-prores video11=apple-prores-decode video12=apple-scaler video13=apple-jpeg video14=apple-jpeg-dec video15=avd video16=apple-jpeg video17=apple-jpeg-dec video18=apple-ave 
### video
v4l2convert v4l2h264enc v4l2h265enc v4l2jpegenc v4l2proresenc v4l2slh264dec v4l2slh265dec v4l2slvp9alphadec v4l2slvp9dec v4l2video16jpegenc 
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
/dev/video10=apple-prores
/dev/video11=apple-prores-decode
/dev/video10 out: 'NV16' 'P216' 'NV24' 'P416'  cap: 'PRES' 
/dev/video11 out: 'PRES' 'PRRW'  cap: 'NV16' 'P216' 'NV24' 'P416' 
### scaler
scaler rc=0 bytes=6220800 expect=5184000 psnr=average:8.815065
apple-scaler
### usb
Bus 001 Device 001: ID 1d6b:0002 Linux Foundation 2.0 root hub
Bus 002 Device 001: ID 1d6b:0003 Linux Foundation 3.0 root hub
/:  Bus 001.Port 001: Dev 001, Class=root_hub, Driver=xhci-hcd/1p, 480M
/:  Bus 002.Port 001: Dev 001, Class=root_hub, Driver=xhci-hcd/1p, 10000M
### usb4-pcie + tb5
0-0 name=Apple Inc. iOS gen=4 rx=x tx=x auth=1
1-0 name=Apple Inc. iOS gen=4 rx=x tx=x auth=1
   |- name:          TBT5
   |- generation:    USB4
   |- status:        disconnected
-[0000:00]---00.0-[01]--+-00.0  Broadcom Inc. and subsidiaries BCM4387 802.11ax Dual Band Wireless LAN Controller
                        \-00.1  Broadcom Inc. and subsidiaries BRCM4387 Bluetooth Controller
### usb-a + ethernet + wol
wld0             UP             XX:XX:XX:XX:XX:XX <BROADCAST,MULTICAST,UP,LOWER_UP> 
### hdmi-cec
no cec device
### sdcard
### sensors-aop
aop-sensors-accel: in_accel_x_raw=1131 in_accel_y_raw=-1370 in_accel_z_raw=-65443 
aop-sensors-als: in_illuminance_input=22.543249 
aop-sensors-gyro: in_anglvel_x_raw=0 in_anglvel_y_raw=24000 in_anglvel_z_raw=-8000 in_anglvel_x_raw=0 in_anglvel_y_raw=24000 in_anglvel_z_raw=-8000 
aop-sensors-las: in_angl_raw=115 in_angl_raw=115 
aop-sensors-devmotion6: in_rot_quaternion_raw=1073643712 11022863 9444610 -96965  
aop-sensors-als-temp: in_temp_input=24437 in_temp_sampling_frequency=1 
### kbd-backlight
kbd_backlight max=255 set max->255 set 0->0 restored 0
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
DONE
===== PART 3: hvsweep2 =====
HOST Apple MacBook Air (13-inch, M2, 2022) kernel=7.3.0+ stage2=dev-8785b07e4bf4 date=2026-12-15T09:13:14Z user=user
### gpu
user session=1 type=unspecified
render.light api=None renderer=None version= us_per_submit_median=348.6357
render.light api=gl renderer=Apple M2 (G14G B0) version=4.6 (Core Profile) Mesa 26.3.0-devel (git-e186063e44) us_per_submit_median=265.0177
gpubench render.light vk rc=0 gl rc=0
### gpu-rt-mesh
device: Apple M2 (G14G B0) (Mesa 26.3.0-devel (git-e186063e44), Borealis, derived from Honeykrisp)
rt.rays {'us_per_submit': 3798.64, 'mrays_s': 69.01, 'latency_us': 3791.61, 'record_cpu_us': 7.312, 'submit_cpu_us': 36.21, 'gpu_us': 3550.33, 'gpu_gap_us': 247.8, 'us_per_submit_timed': 3802.61, 'mrays_s_gpu': 73.84}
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
cbc(aes) key=128 8MiB: cbc-aes-apple-sio ct=b8714f164f3b vs cbc-aes-ce ct=b8714f164f3b BIT-EXACT; decrypt roundtrip hw=OK
cbc(aes) key=256 8MiB: cbc-aes-apple-sio ct=9f7764ed6d78 vs cbc-aes-ce ct=9f7764ed6d78 BIT-EXACT; decrypt roundtrip hw=OK
ctr(aes) key=128 8MiB: ctr-aes-apple-sio ct=85b9ab926e51 vs ctr-aes-ce ct=85b9ab926e51 BIT-EXACT; decrypt roundtrip hw=OK
ctr(aes) key=256 8MiB: ctr-aes-apple-sio ct=38c1470d07b4 vs ctr-aes-ce ct=38c1470d07b4 BIT-EXACT; decrypt roundtrip hw=OK
driver       : ctr-aes-apple-sio
driver       : cbc-aes-apple-sio
apple driver refcnt/use: refcnt : 1 refcnt : 1 refcnt : 1 
### prores
dec=/dev/video11 enc=/dev/video10
prores HW decode rc=0 bytes=471040 psnr_vs_ffmpeg_decode=average:64.021787
EOS EVENT
K
prores HW encode bytes=0 icpf_at=-1
<
### sep
Joined session keyring: 778055868
trusted key add (session keyring): 943811739
sealed blob bytes=226
trusted source=
### mics
internal source=
### camera (gst)
gst capture rc=0 bytes=84787200 distinct_bytes=15
### type-c ports
/var/lib/aurora-test/bsync-kit/hvsweep2.sh: line 126: warning: command substitution: ignored null byte in input
/var/lib/aurora-test/bsync-kit/hvsweep2.sh: line 126: /sys/devices/platform/soc/235010000.i2c/i2c-0/0-003a/of_node/connector/label: No such file or directory
port0 dev=0-003a of=usb-pd label=? psy=tps6598x-source-psy-0-003a  online=0  dr=[device] pr=[sink] opmode=default partner=no
/var/lib/aurora-test/bsync-kit/hvsweep2.sh: line 126: warning: command substitution: ignored null byte in input
port1 dev=0-003f of=usb-pd label=USB-C Left-front psy=tps6598x-source-psy-0-003f  online=0  dr=host [device] pr=source [sink] opmode=default partner=no
/var/lib/aurora-test/bsync-kit/hvsweep2.sh: line 126: warning: command substitution: ignored null byte in input
port2 dev=0-0038 of=usb-pd label=USB-C Left-back psy=tps6598x-source-psy-0-0038  online=1  dr=[host] device pr=source [sink] opmode=usb_power_delivery partner=yes
usb-pd@38: USB-C Left-back  magsafe=0
usb-pd@3a:   magsafe=0
usb-pd@3f: USB-C Left-front  magsafe=0
macsmc-ac: online=1; battery status=Full current_now=0
### boot + sleep history
boot -11 kernel=7.3.0-735485e60c8c-49092825627.1-aurora-edge end=unclean/none s2idle=0 deep=0 exits=0
boot -10 kernel=7.3.0-2a26332f75b4-49337344392.1-aurora-edge end=unclean/none s2idle=1 deep=2 exits=3
boot  -9 kernel=7.3.0-735485e60c8c-49092825627.1-aurora-edge end=unclean/none s2idle=0 deep=0 exits=0
boot  -8 kernel=7.3.0-735485e60c8c-49092825627.1-aurora-edge end=unclean/none s2idle=0 deep=0 exits=0
boot  -7 kernel=7.3.0-gxb1214bb+ end=unclean/none s2idle=0 deep=0 exits=0
boot  -6 kernel=7.3.0-735485e60c8c-49092825627.1-aurora-edge end=unclean/none s2idle=0 deep=0 exits=0
boot  -5 kernel=7.3.0+ end=unclean/none s2idle=0 deep=0 exits=0
boot  -4 kernel=7.3.0-735485e60c8c-49092825627.1-aurora-edge end=unclean/none s2idle=0 deep=0 exits=0
boot  -3 kernel=7.3.0-64.fc45.aurora.aarch64 end=unclean/none s2idle=0 deep=0 exits=0
boot  -2 kernel=7.3.0-735485e60c8c-49092825627.1-aurora-edge end=unclean/none s2idle=0 deep=0 exits=0
boot  -1 kernel=7.3.0+ end=unclean/none s2idle=1 deep=0 exits=1
boot   0 kernel=7.3.0+ end=unclean/none s2idle=3 deep=3 exits=6
DONE
===== PART 4: pprow =====
kernel=7.3.0+ start profile=balanced; policies: policy0[0 1 2 3] hwmax=2424000 policy4[4 5 6 7] hwmax=3504000 
## ppd=balanced tuned=Itseemsthattuneddaemonisnotrunning,presetprofileisnotactivated.
balanced platform-profile=balanced idle: Total System Power=4170mW 
  policy0 cpu0 1T spin: cur=2424000 scaling_max=2424000 Total System Power=5290mW 
  policy4 cpu4 1T spin: cur=3408000 scaling_max=3504000 Total System Power=10915mW 
## ppd=power-saver tuned=Itseemsthattuneddaemonisnotrunning,presetprofileisnotactivated.
balanced platform-profile=low-power idle: Total System Power=1981mW 
  policy0 cpu0 1T spin: cur=2004000 scaling_max=2004000 Total System Power=3046mW 
  policy4 cpu4 1T spin: cur=1968000 scaling_max=1968000 Total System Power=4058mW 
## ppd=performance tuned=Itseemsthattuneddaemonisnotrunning,presetprofileisnotactivated.
balanced platform-profile=performance idle: Total System Power=1986mW 
  policy0 cpu0 1T spin: cur=2424000 scaling_max=2424000 Total System Power=3207mW 
  policy4 cpu4 1T spin: cur=3408000 scaling_max=3504000 Total System Power=8831mW 
## ppd=balanced tuned=Itseemsthattuneddaemonisnotrunning,presetprofileisnotactivated.
balanced platform-profile=balanced idle: Total System Power=2049mW 
  policy0 cpu0 1T spin: cur=2424000 scaling_max=2424000 Total System Power=3179mW 
  policy4 cpu4 1T spin: cur=3408000 scaling_max=3504000 Total System Power=8817mW 
restored profile=balanced platform-profile=balanced
===== PART 5: lidrow-mic =====
20:14:35 before: fprintd = ([objectpath '/net/reactivated/Fprint/Device/0'],) | default_source = @DEFAULT_SOURCE@
20:14:37 emulated SW_LID created (open): fprintd = ([objectpath '/net/reactivated/Fprint/Device/0'],) | source = @DEFAULT_SOURCE@
20:14:37 lid CLOSED (SW_LID=1)
20:14:38 closed +1.0s: fprintd = (@ao [],) | source = @DEFAULT_SOURCE@
20:14:40 closed +3.0s: fprintd = (@ao [],) | source = @DEFAULT_SOURCE@
20:14:40 lid OPENED (SW_LID=0)
20:14:42 opened +2.0s: fprintd = ([objectpath '/net/reactivated/Fprint/Device/1'],) | source = @DEFAULT_SOURCE@
20:14:42 emulated device destroyed
20:14:44 after: fprintd = ([objectpath '/net/reactivated/Fprint/Device/1'],) | default_source = @DEFAULT_SOURCE@
===== POST-CHECK =====
selinux=Enforcing failed=0 next= oops=0
```
