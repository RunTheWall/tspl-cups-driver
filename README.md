<p align="center">
  <img src="assets/hero.png" width="100%"
       alt="A USB thermal label printer shared over Wi-Fi or Ethernet to Mac, iPhone, Windows and Linux — via a Raspberry Pi (or any Linux) running CUPS and the Run The Wall TSPL driver">
</p>

<h1 align="center">tspl-cups-driver</h1>

<p align="center">
  <b>A free, open-source CUPS driver for USB thermal label printers that speak TSPL/TSPL2.</b><br>
  Turn a USB-tethered label printer into a <b>shared network printer for every device</b> —
  Mac, iPhone, Windows, Linux — driverless.<br>
  Runs on <b>Linux &amp; Raspberry Pi (arm64 / armhf)</b>, so the printer you already own works there too.
</p>

<p align="center">
  <a href="https://github.com/RunTheWall/tspl-cups-driver/actions/workflows/ci.yml"><img src="https://github.com/RunTheWall/tspl-cups-driver/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="https://github.com/RunTheWall/tspl-cups-driver/releases/latest"><img src="https://img.shields.io/github/v/release/RunTheWall/tspl-cups-driver?color=2f6bff" alt="latest release"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-2f6bff" alt="MIT"></a>
</p>

<p align="center">
  <b>Runs on</b>
  <img src="https://img.shields.io/badge/Raspberry%20Pi-C51A4A?logo=raspberrypi&logoColor=white" alt="Raspberry Pi">
  <img src="https://img.shields.io/badge/Debian%20%2F%20Ubuntu-A81D33?logo=debian&logoColor=white" alt="Debian / Ubuntu">
  <img src="https://img.shields.io/badge/Fedora%20%2F%20RHEL-51A2DA?logo=fedora&logoColor=white" alt="Fedora / RHEL">
  <img src="https://img.shields.io/badge/Arch-1793D1?logo=archlinux&logoColor=white" alt="Arch">
  <br><br><b>Prints from</b>
  <img src="https://img.shields.io/badge/macOS-AirPrint-000000?logo=apple&logoColor=white" alt="macOS">
  <img src="https://img.shields.io/badge/iOS%20%2F%20iPadOS-000000?logo=apple&logoColor=white" alt="iOS / iPadOS">
  <img src="https://img.shields.io/badge/Windows%2010%2F11-0078D6?logo=windows&logoColor=white" alt="Windows">
  <img src="https://img.shields.io/badge/Linux-IPP-FCC624?logo=linux&logoColor=black" alt="Linux">
</p>

> 💙 **Maintained for free by [Run The Wall](https://github.com/RunTheWall).** We don't want your money — we give
> away tools like this to introduce you to **[Constly, our genuinely great free Markdown editor →
> constly.com](https://constly.com)**. If it saved you an afternoon, that's the whole payment we wanted.
> *(The driver logs one thank-you line to your CUPS log per job — no tracking, no phone-home.)*

## Supported printers

Most 4×6 USB label printers speak the **same TSPL/TSPL2** language, so one driver covers them on Linux
and ARM. We can only physically test the printers we own, so support is graded
honestly:

**✅ Confirmed working** (verified on real hardware): **HZD950-PRO / HERO** (our bench unit), plus
community-verified **HPRT SK41**, **FlashLabel Y43BT**, **Y42BT**, **Xprinter XP-420B**, **ORGBRO Z1Plus**,
**123inkt LW650XL PRO** and **Munbyn ITPP941BP** — thank you, reporters!

Everything else is 🟢 **TSPL-confirmed** (vendor/community docs say it speaks TSPL and our command set
*should* drive it) or 🟡 **community-reported** — **not yet verified by us.**
**[Got one working?](https://github.com/RunTheWall/tspl-cups-driver/issues)** Tell us and we'll move it to
Confirmed and add its USB id to auto-detect.

| Printer | dpi | USB id | Status |
|---|---|---|---|
| **HZD950-PRO / HERO** | 300 | `0fe6:811e` | ✅ **Tested** |
| **Munbyn ITPP941 / 941B** (941P: see note) | 203 | `09c6:0426` / generic | 🟢 TSPL |
| **Munbyn ITPP941BP** | 300 | `09c6:0248` | ✅ **Tested** |
| **iDPRT SP410 / SP420** | 203 | `20d1:7008` | 🟢 TSPL |
| **HPRT SK41** | 203 | `20d1:7008` | ✅ **Tested** |
| **HPRT N41 / SL42** | 203 | `20d1` family (inferred) | 🟢 TSPL |
| **Beeprt BY-426** (shared OEM engine) | 203 | `09c6:0426` | 🟢 TSPL |
| **JADENS JD-168 / JD-268BT** | 203 | `09c6:0426` | 🟢 TSPL |
| **Polono PL420** | 203 | unknown | 🟡 community |
| **Polono PL80E** | 203 | `0483:2025` | 🟡 community; native USB backend, TSPL backend unverified |
| **Xprinter XP-420B** | 203 | `2d37:83d7` | ✅ **Tested** |
| **Xprinter XP-460B / 470B** | 203 | `2d84:b528` (460B) / varies | 🟢 TSPL |
| **ORGBRO Z1Plus** | 203 | `2d84:91f8` | ✅ **Tested** |
| **4BARCODE 4B-2081PA** (A4 profile) | 203 | `2d84:236b` | 🟡 community; native USB backend, TSPL backend unverified |
| **SVANTTO 4B-2063C** (4BARCODE) | 203 | not reported | 🟡 community; reported working, USB id not reported |
| **Phomemo PM-241 / D520** | 203 | (unverified) | 🟡 community |
| **TATTMUSE / Quin PM-2411-BT** | 203 | `2e3c:5760` | 🟡 community; reported working, `tspl://auto` unverified |
| **FlashLabel Y43BT** | 203 | `5958:0041` | ✅ **Tested** |
| **Y42BT** | 203 | `5958:0041` | ✅ **Tested** |
| **123inkt LW650XL PRO** ("QIN LabelPrinter") | 300 | `2e3c:5757` | ✅ **Tested** |

<sub>Munbyn's vendor specs list the 941 / 941B as 203 dpi TSPL; the 300 dpi "941P 3.0" has no public
spec confirming TSPL yet, though an ITPP941BP (300 dpi, `09c6:0248`) that identifies itself as
`ITPP941P` has been confirmed printing. The AirPrint "941AP" speaks OPL (excluded below). Polono is
grouped with the TSPL clone family by community reports, and a PL80E has since reported `CMD:TSPL2` and printed. The
oft-repeated "HPRT rebadge" claim still has no public evidence (different FCC grantees). The PL80E
reports `0483:2025`, not the `20d1` id of the HPRT SK41. The PL420 stays 🟡 until someone reports one.</sub>

<sub>The Y43BT is a 203 dpi head but the PPD defaults to 300 dpi, so add
  `-o Resolution=203dpi` to the `lpadmin` line below or labels print oversized
  and clipped. `5958` is the Yxwl OEM engine, so other Y4xBT rebadges should
  match the same id; a Y42BT has since reported `5958:0041` too. Xprinter units
  are built by Zhuhai Poskey, who are registered under <b>two</b> vendor ids,
  `2d84` and `2d37`; we've seen a 420B report `2d37`, and a 460B and an ORGBRO
  Z1Plus (`2d84:91f8`) report `2d84`, so check yours rather than assuming. Both
  ids are auto-detected. The LW650XL PRO shows up as `2e3c`, which is the Artery
  AT32 microcontroller vendor id rather than a printer maker's, so it is matched on
  the exact `2e3c:5757` pair only. The PM-2411-BT (`2e3c:5760`) shares that
  vendor id and is matched the same way. The Polono PL80E reports `0483`, the
  STMicroelectronics vendor id that many unrelated STM32-based devices share, so
  it too is matched on the exact `0483:2025` pair only.</sub>

**Check yours in 10 seconds** (prints nothing): `cat /sys/class/usbmisc/lp0/device/ieee1284_id` —
many TSPL printers self-describe with `TSPL` in the `CMD:` / `COMMAND SET:` field (the HZD950-PRO
reports `COMMAND SET:TSPL`), no driver needed. **A missing `TSPL` there doesn't mean no:** the
XP-420B advertises `CMD:CEZD`, the LW650XL PRO `CMD:XPP,XL`, and both speak TSPL perfectly well, so if
the model is on the list above, just try it. You can also
ask the printer itself: `printf '~!T\r\n' | sudo tee /dev/usb/lp0 >/dev/null; sudo timeout 2 head -c 32
/dev/usb/lp0` — but many clones are **write-only over USB**, so no reply proves nothing; go by the id
string or just try a print.

**Not this driver** (different language): Munbyn **AirPrint / "OPL"** models (use AirPrint directly),
**Phomemo M110 / M120 / D30 / M02** & mini printers (**ESC/POS**), **Brother QL** / **DYMO** (proprietary
raster), **Zebra** (ZPL/EPL — already well-supported), and **Rollo / OFFNOVA** (TSPL, but they ship their
own arm64 drivers).

## Install

### 1 · Add the package repo — recommended

Add it once, then install and **upgrade by name** like any system package. Signed, hosted free on GitHub Pages.

```bash
# Debian / Ubuntu / Raspberry Pi OS
curl -fsSL https://runthewall.github.io/tspl-cups-driver/apt/KEY.gpg | sudo tee /usr/share/keyrings/tspl.gpg >/dev/null
echo "deb [signed-by=/usr/share/keyrings/tspl.gpg] https://runthewall.github.io/tspl-cups-driver/apt ./" | sudo tee /etc/apt/sources.list.d/tspl.list
sudo apt update && sudo apt install tspl-cups-driver
```
```bash
# Fedora / RHEL / openSUSE
sudo curl -fsSL https://runthewall.github.io/tspl-cups-driver/rpm/tspl.repo -o /etc/yum.repos.d/tspl.repo
sudo dnf install tspl-cups-driver
```

### 2 · Or the all-in-one script (also shares it + prints a welcome label)

```bash
git clone https://github.com/RunTheWall/tspl-cups-driver
cd tspl-cups-driver && sudo ./install.sh
```
Builds from source if you have a compiler; otherwise **downloads a prebuilt binary for your CPU** (no
build tools needed). Turns on network sharing + AirPrint on the way. Plug the printer in first: the
script sets the queue's resolution from its USB id (300 dpi for the printers listed at 300 in the
table above, 203 dpi for everything else, and 203 dpi if it finds no printer).

### Create the print queue

Packages install the driver files only; create a queue once (the script does this for you). Name it
anything — `HZD950` is just the default:

```bash
sudo lpadmin -p HZD950 -E -v tspl://auto -P /usr/share/ppd/tspl/tspl-label.ppd \
     -o printer-is-shared=true -o media=na_index-4x6_4x6in
# 203 dpi printer (most of them)?  add:  -o Resolution=203dpi
```

`tspl://auto` finds a known TSPL printer. If yours has an unlisted USB id, the backend prints the id it
sees — pin it with `-v tspl://<vid>-<pid>` (e.g. `tspl://2d37-83d7`), `-v tspl://<usb-serial>` or
`-v tspl:///dev/usb/lp0` (and please
[open an issue](https://github.com/RunTheWall/tspl-cups-driver/issues) with the id so we auto-detect it).

> **Write the USB id with a dash, not a colon.** CUPS reads the `:pid` of `tspl://<vid>:<pid>` as a
> port number and rejects the URI outright (`lpadmin: Bad device-uri`) unless the pid happens to be all
> digits — `20d1:7008` is accepted while `0fe6:811e`, `2d84:b528` and `2d37:83d7` are refused. The dash
> form always works; the colon form still works for the ids CUPS accepts, so existing queues are fine.

<details>
<summary>Also: one-off <code>.deb</code>/<code>.rpm</code> download · Arch (AUR / PKGBUILD) · NixOS</summary>

Every release is built by GitHub Actions for **amd64 / arm64 / armhf** — grab one from
[**Releases**](https://github.com/RunTheWall/tspl-cups-driver/releases/latest):

```bash
sudo apt install ./tspl-cups-driver_*_arm64.deb        # Debian/Ubuntu/Pi (or _amd64 / _armhf)
sudo dnf install ./tspl-cups-driver-*.x86_64.rpm       # Fedora/RHEL (or .aarch64)

# Arch — build the shipped PKGBUILD (AUR listing pending):
( cd tspl-cups-driver/packaging/aur && makepkg -si )

# NixOS — add to your CUPS drivers:
#   services.printing.drivers = [ inputs.tspl.packages.${pkgs.system}.default ];
#   flake input: github:RunTheWall/tspl-cups-driver
```
Packaging sources live in [`packaging/`](packaging/) and [`flake.nix`](flake.nix).
</details>

### 4BARCODE 4B-2081PA A4 queue

The installer and packages also ship `4B-2081PA.ppd`. Create the A4 queue with
its native USB backend (replace the URI with your printer's own, from `lpinfo -v`):

```bash
sudo lpadmin -p 4B-2081PA -E \
  -v 'usb://4BARCODE/4B-2081PA?serial=00000000000011' \
  -P /usr/share/ppd/tspl/4B-2081PA.ppd
```

This profile defaults to A4, continuous media, and printer-default speed.
The 1680-dot limit (210 bitmap bytes) is a provisional software ceiling, not
a verified print-head specification. A4 needs 1678 dots at 203 dpi. Wider
pages are refused rather than clipped. NixOS installs this PPD in the CUPS
model directory; select it through CUPS there.
The USB id already matches the backend's `2d84:*` auto-detection, but printing
this model through `tspl://auto` has not been verified.

## Connect from a Mac / iPhone / PC — no driver

The Pi renders, so **clients never install a driver** — they just add the shared queue.

- **Mac / iPhone / iPad** — it appears in **Add Printer** as **AirPrint**; pick it, done. (`install.sh`
  applies the one server-side fix that makes this work: `BrowseDNSSDSubTypes _print,_universal` in
  `cupsd.conf`, so macOS offers driverless AirPrint instead of a wrong "Generic PostScript" driver.)
- **Windows 10/11 · Linux** — auto-discovered as an IPP Everywhere / Mopria printer; add it driverless.
- **Helpers** — [`client/add-printer.command`](client/add-printer.command) (Mac; auto-discovers over
  Bonjour) and a downloadable [`.mobileconfig`](client/RTW-HZD950-airprint.mobileconfig) profile.

## Print options

| Option | Values | → TSPL |
|---|---|---|
| **Print Mode** (halftone) | **Default** (threshold — crisp text/barcodes) · **Gathering** (dither — greys/photos) · None · Diffusion · Error Diffusion | — (rendered into the bitmap) |
| **Darkness** | `0`–`15` (default 8) | `DENSITY` |
| **Print Speed** | `1`–`6` in/sec (default 4) · Printer default (sends nothing) | `SPEED` |
| **Media tracking** | **Die-cut (gap)** · Black-mark · Continuous · Fixed pitch (die-cut, sensor off) · Printer setting | `GAP` / `BLINE` |
| **Gap / black-mark length** | `1.5`–`5` mm (default 3 mm) | the length in `GAP`/`BLINE`; on Fixed pitch, added to `SIZE` |
| **Resolution** | `203` / `300` dpi | — |

Loaded **black-mark or continuous stock** instead of die-cut labels? Set it per queue —
`-o MediaTracking=BlackMark` or `Continuous` — sending the default gap-sensor command to gapless
media makes the printer hunt for a gap and error out. And after any media change, run the printer's
**hold-the-feed-button calibration** and make sure the queue's page size matches the physical labels:
labels come out skipped or misplaced when `SIZE` disagrees with the stock. Note `PrinterDefault`
sends no boundary command at all — and GAP/BLINE **persist in printer memory**, so such a queue
inherits whatever the last job set (e.g. `GAP 0` from a Continuous queue sharing the printer).

**Gap length.** The `3 mm` in `GAP 3 mm,0 mm` is the TSC factory default and what every other TSPL
driver sends, but small die-cut labels are often cut with a **2 mm** gap, the minimum TSC rates its
sensors for. If labels lose register, measure the gap and set it: `-o GapLength=20` (tenths of a
millimetre; a bare `-o GapLength=2` or `-o GapLength=2.5` is read as millimetres). Values under 1 mm
are refused on the sensor modes: TSPL takes `GAP 0` as "continuous", and the printer remembers it.

**Fixed pitch.** Some clone sensors cannot hold a very short pitch (a 12 mm label with a 2 mm gap, say):
the first label prints, the next feed faults, whatever `GAP` says. `-o MediaTracking=FixedPitch`
takes the sensor out of the loop: it sends `GAP 0` like Continuous but puts the full **label + gap**
pitch in `SIZE` (from `GapLength`), so the printer feeds blind and stays in register. Plain
**Continuous** is untouched: on a continuous roll the page height *is* the feed length.

Two things come with running blind. The **last label stops short of the tear bar** — positioning to
tear-off needs the gap sensor, so it sits half out until the next job pushes it through; that is the
printer, not a lost job. And the pitch is only as good as your measurement: `GapLength` has to match
the real gap or the image walks a little further along the roll with every label. Measure it, print a
few, and check the last one still lands where the first did. Set the queue back to **Die-cut (gap)**
and the printer re-syncs on the next job.

<details>
<summary><b>Two queues: crisp labels + a "photo" (Gathering) queue</b></summary>

**Print Mode** is a halftone choice and the best one depends on content — **Default** (threshold) for crisp
text/barcodes/QR, **Gathering** (clustered-dot dither) for greys/photos/watermarks. The filter honours each
queue's **PPD default**, so run **two queues on the same printer** and pick per job:

```bash
# crisp labels (Default / threshold)
sudo lpadmin -p HZD950 -E -v tspl://auto -P /usr/share/ppd/tspl/tspl-label.ppd \
  -o printer-is-shared=true -o PrintMode=5 -o Darkness=8 -o PrintSpeed=50
# photo / Gathering (greys, watermarks)
sudo lpadmin -p HZD950-Photo -E -v tspl://auto -P /usr/share/ppd/tspl/tspl-label.ppd \
  -o printer-is-shared=true -o PrintMode=3 -o Darkness=7 -o PrintSpeed=20
```
Baked into the queue default, this works even for driverless clients (AirPrint/IPP-Everywhere) that can't
show the option menus — they just pick the right queue. Values: **PrintMode** `5`=Default `3`=Gathering
`0`=None `2`=Diffusion `4`=ErrorDiffusion · **Darkness** `0`–`15` · **PrintSpeed** = in/sec ×10
(`0` = leave it to the printer) · **MediaTracking** `Gap`/`BlackMark`/`Continuous`/`FixedPitch`/`PrinterDefault`
· **GapLength** = mm ×10 (`20` = 2 mm). `lpadmin -o GapLength=` only keeps values the PPD lists
(`15 20 25 30 40 50`); for any other value use `-o GapLength-default=17`, which CUPS then applies to
every job on the queue.
</details>

<details>
<summary><b>How it works · build from source · multiple printers · notes</b></summary>

```
your app ─► CUPS ─► gstoraster ─► rastertotspl ─► TSPL ─► tspl backend ─► printer
                                  (this repo)             (this repo)
```

- **`rastertotspl`** (C filter) reads the CUPS raster and emits TSPL —
  `SIZE / GAP|BLINE / DENSITY / SPEED / DIRECTION / REFERENCE / CLS / BITMAP … / PRINT`. The 8-bit page is
  flattened to 1-bit dots with the selected **Print Mode** dither (bitmaps, not printer fonts — so no
  per-model font quirks).
- **`tspl`** (shell backend) writes the TSPL straight to the printer's `usblp` device, located **by USB
  id/serial** so it survives reboots and coexists with other USB printers. It **spools the whole job,
  then writes it in one burst**: byte-capture testing on our bench printer showed that TSPL printers expect
  each job in one piece, so drivers that stream it at render speed can lose **every page after the
  first** on multi-copy and multi-page jobs.

**Build from source:** needs `gcc`, `make`, CUPS dev headers (`sudo apt install build-essential libcups2-dev`,
or the dnf/pacman/zypper equivalent), then `make`.

**Multiple USB printers?** `tspl://auto` only picks a printer whose USB id is on our known list, so it
won't grab your laser or inkjet. Two of those entries (`2d84`, `2d37`) match a whole vendor, Poskey,
whose range is label printers — if you own some other Poskey device, pin the queues explicitly rather
than relying on auto. Pin by `vid-pid`/node. Drop in
[`udev/99-tspl-label.rules`](udev/99-tspl-label.rules) for a stable
`/dev/usb/tspl-label` symlink — and with **two label printers**, pin each queue to its per-unit
`/dev/usb/tspl-label-<serial>` link (the bare symlink points at whichever enumerated last).

**Notes:** CUPS 2.4 prints a "printer drivers are deprecated" warning — harmless; classic PPD+filter
drivers work for years yet. Reverse-engineered cleanly from the printer's own TSPL output; no vendor code
is redistributed.

**Coming from another driver where 2 copies printed 1 label, or a multi-page PDF stopped after page
one?** That's the mid-print data loss described above: TSPL printers expect the whole job in one piece,
and a driver that streams it can lose pages. This driver spools since v1.3.1, so all pages print.
If you still see missing pages *here*, that's a bug we want:
[report it](https://github.com/RunTheWall/tspl-cups-driver/issues/new?template=bug.yml) with your model.
</details>

<details>
<summary><b>Ubuntu adds a second, wrong printer when you plug yours in</b></summary>

Ubuntu tries to set up every USB printer by itself. When it has no driver for one it can pick a wrong
one (seen: an ITPP941BP set up with an HP DesignJet T920 driver), and the queue comes back on every
replug if you only delete it. To stop that for your printer alone, put its USB id from `lsusb` into
this rule (`09c6` and `0248` here):

```bash
sudo tee /etc/udev/rules.d/99-label-no-auto.rules <<'RULE'
ACTION=="add", SUBSYSTEM=="usb", ENV{DEVTYPE}=="usb_device", ATTR{idVendor}=="09c6", ATTR{idProduct}=="0248", ENV{SYSTEMD_WANTS}=""
RULE
sudo udevadm control --reload-rules
lpstat -v                         # find the wrong queue: the usb:// one you did not add, usually named after the model
sudo lpadmin -x WRONG_QUEUE_NAME  # delete it once
```

Keep the file name: the rule has to run after Ubuntu's `70-printers.rules` and before
`99-systemd.rules`. Or turn off automatic setup for **all** USB printers with
`sudo systemctl mask configure-printer@.service` (undo with `unmask`), then delete the wrong queue.
</details>

<details>
<summary><b>CUPS says the job printed, but nothing came out</b></summary>

If the printer drops off USB mid-job, its `/dev/usb/lpN` node disappears — and the next write
to that path **creates an ordinary file there**. From then on jobs are written into the file,
the write succeeds, and CUPS reports every one of them as printed.

Check whether the node is still a device:

```sh
stat -c '%n %F' /dev/usb/lp*     # each must say "character special file"
```

Anything else — `regular file`, or `regular empty file` if nothing reached it yet — is the
fault. Move it aside, then make the kernel recreate the node:

```sh
# the guard matters: without it a misdiagnosis moves a HEALTHY node off /dev
[ ! -c /dev/usb/lp0 ] && sudo mv /dev/usb/lp0 /var/tmp/lp0-stale.bin

# simplest: unplug the printer's USB cable and plug it back in. Otherwise rebind
# the interface. Its address is the first field of
#   dmesg | grep usblp   ->  usblp 1-1.3:1.0: usblp0: USB Bidirectional printer ...
# or  basename "$(readlink -f /sys/class/usbmisc/lp0/device)"  — sysfs survives
# the node being moved aside. Then:
echo 1-1.3:1.0 | sudo tee /sys/bus/usb/drivers/usblp/unbind
echo 1-1.3:1.0 | sudo tee /sys/bus/usb/drivers/usblp/bind
```

`udevadm trigger --action=add --subsystem-match=usbmisc` is the usual suggestion and is
usually not enough on its own: on devtmpfs the kernel creates the devnode during device
registration, and a synthetic uevent does not re-run that — it restores the symlinks but
not the node. Replug or rebind.

Since v1.3.6 the backend refuses to write anywhere but a character device, and names a stale file in its
error output instead of silently absorbing the job. It cannot rule the fault out entirely:
the check and the write are separate syscalls, so a printer that vanishes in that window
still leaves one file behind — but that job is reported failed, the file is cleared, and
the next one is not swallowed.

The drop-off itself is usually power or cabling — check `dmesg` for repeated
`usb N-N: USB disconnect` lines around the time printing stopped.
</details>

## Something not working? Tell us 🖨️

It's free, but we do want it to actually work for you — and **your report is how the
[Supported printers](#supported-printers) list grows.** No hoops, just GitHub Issues:

- **Your printer works — or doesn't?** → [**Open a printer report**](https://github.com/RunTheWall/tspl-cups-driver/issues/new?template=printer-report.yml).
  It asks for your model, `lsusb` USB id, the IEEE-1284 id (or `~!T` reply), and your distro/arch.
  Confirmed printers move to ✅ and get added to auto-detect.
- **Hit a bug?** → [**Open a bug report**](https://github.com/RunTheWall/tspl-cups-driver/issues/new?template=bug.yml)
  with your CUPS error log (`/var/log/cups/error_log` — please redact hostnames/IPs).
- **Just a question?** → [open an issue](https://github.com/RunTheWall/tspl-cups-driver/issues/new) anyway; we read them all.

If the driver saved you time, the nicest thank-you is trying [Constly](https://constly.com) 💙.

## License

MIT © [Run The Wall](https://runthewall.au). See [LICENSE](LICENSE). Built and maintained for free — support us by trying
**[Constly, our free Markdown editor → constly.com](https://constly.com)**.
