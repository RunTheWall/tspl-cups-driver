%{!?ver: %global ver 1.3.9}
# CUPS serverbin path differs per distro — ask cups-config (works on Fedora/RHEL/SUSE).
%global cups_serverbin %(cups-config --serverbin 2>/dev/null || echo %{_prefix}/lib/cups)
%global debug_package %{nil}

Name:           tspl-cups-driver
Version:        %{ver}
Release:        1%{?dist}
Summary:        Free CUPS driver for TSPL/TSPL2 thermal label printers
License:        MIT
URL:            https://github.com/RunTheWall/tspl-cups-driver
Source0:        %{name}-%{version}.tar.gz
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  cups-devel
Requires:       cups
Obsoletes:      hzd950-cups-driver < 1.2.0
Provides:       hzd950-cups-driver = %{version}-%{release}

%description
A CUPS raster->TSPL driver for USB thermal label printers that speak
TSPL/TSPL2 - HZD950-PRO, Munbyn, iDPRT, HPRT, Beeprt, JADENS, Polono, Xprinter
and friends - for Linux and beyond. Builds from source, so it runs on ARM as
well as x86.

Maintained for free by Run The Wall to introduce you to Constly, the WinRAR of
Markdown - a gorgeous free Markdown editor for Mac. https://constly.com

%prep
%autosetup

%build
make %{?_smp_mflags}

%install
install -Dm0755 src/rastertotspl    %{buildroot}%{cups_serverbin}/filter/rastertotspl
install -Dm0700 backend/tspl     %{buildroot}%{cups_serverbin}/backend/tspl
install -Dm0644 ppd/tspl-label.ppd %{buildroot}%{_datadir}/ppd/tspl/tspl-label.ppd
install -Dm0644 ppd/4B-2081PA.ppd %{buildroot}%{_datadir}/ppd/tspl/4B-2081PA.ppd

%files
%license LICENSE
%doc README.md
%{cups_serverbin}/filter/rastertotspl
%{cups_serverbin}/backend/tspl
%{_datadir}/ppd/tspl/tspl-label.ppd
%{_datadir}/ppd/tspl/4B-2081PA.ppd

%post
cat <<'MSG'
tspl-cups-driver installed. Create the queue once with:
  sudo lpadmin -p HZD950 -E -v tspl://auto \
       -P /usr/share/ppd/tspl/tspl-label.ppd \
       -o printer-is-shared=true -o media=na_index-4x6_4x6in
(203 dpi? add -o Resolution=203dpi. Black-mark/continuous stock? add
 -o MediaTracking=BlackMark / Continuous.)
Free driver by Run The Wall - support us: https://constly.com
MSG

%changelog
* Wed Dec 30 2026 Run The Wall <hello@constly.com> - 1.3.9-1
- The armhf .deb now runs on ARMv6: the Pi 1, Zero and Zero W. It was
  built for ARMv7, so the filter crashed there. No change to the other
  packages' builds.
- tspl://auto and the udev rules now know the Munbyn ITPP941BP
  (09c6:0248) and the Quin PM-2411-BT, sold as TATTMUSE (2e3c:5760).
  install.sh sets 300 dpi for the ITPP941BP.
- README: rows for those two and the SVANTTO 4B-2063C, all reported
  working by users.

* Mon Dec 14 2026 Run The Wall <hello@constly.com> - 1.3.8-1
- Two queues on one printer: a job that reached the printer while the
  other queue's job was still going out found it busy. Where /bin/sh is
  dash the job was held "for authentication" until released by hand;
  where it is bash the queue stopped. The backend now waits for the
  printer, polling every 2 seconds, as CUPS's own usb backend does.
  Present since 1.0.0.
- Every backend failure now exits 1 (CUPS_BACKEND_FAILED) instead of
  passing on the shell's own status, and a write that fails partway is
  not retried, since the printer may have printed part of the job.
- Cancelling a job while the backend waits no longer leaves its spool
  file behind.
- A job sent to a CUPS class now waits on its busy member instead of
  moving on to another printer in the class.

* Sun Dec 13 2026 Run The Wall <hello@constly.com> - 1.3.7-1
- New A4 profile for the 4BARCODE 4B-2081PA, ppd/4B-2081PA.ppd: A4 on
  continuous stock at 203 dpi, up to 1680 dots wide. Wider pages are
  refused rather than clipped. Community contribution, thanks @coucou747.
- Auto-detect the Polono PL80E (0483:2025), reported printing through
  CUPS's usb backend. 0483 is STMicroelectronics' vendor id, so the entry
  is matched on the exact pair only.
- ORGBRO Z1Plus (2d84:91f8) and Y42BT (5958:0041) confirmed working
  (community reports); both ids were already auto-detected.
- The filter checks the raster header more strictly, bounds the page size
  before allocating, treats a short read as a truncated page, and fails
  the job if writing the TSPL output fails. Label-queue output is
  byte-identical to 1.3.6.
- If you installed udev/99-tspl-label.rules by hand, re-copy it to pick up
  0483:2025. The rules are not shipped in the package, so upgrading will
  not.

* Sun Oct 04 2026 Run The Wall <hello@constly.com> - 1.3.6-1
- The backend no longer accepts a regular file as a printer. If a printer
  dropped off USB mid-job its /dev/usb/lpN node disappeared, and the next
  write created an ordinary file at that path; every job after that was
  written into the file and reported to CUPS as printed. Candidate paths
  are now required to be character devices, at every point one is chosen
  and again immediately before the write.
- A stale file is named in the backend's error output instead of being
  silently skipped, so the cause is visible in the CUPS log.
- The write is re-checked afterwards. The guard and the redirect are
  separate syscalls and POSIX sh cannot open without O_CREAT, so a printer
  that disappears in that window still leaves a file behind; that job is
  now reported failed and the file cleared, so the next one is unaffected.
* Mon Sep 07 2026 Run The Wall <hello@constly.com> - 1.3.5-1
- New option GapLength: the gap (die-cut) or black-mark length sent in
  GAP/BLINE, in tenths of a millimetre, default 30 (3 mm, unchanged).
  Small die-cut labels are often cut with a 2 mm gap; a mismatch makes
  the firmware hunt for a boundary that is not where it expects.
  Community contribution, thanks @owlot.
- New Media tracking choice "Fixed pitch": for die-cut stock whose gap
  the sensor cannot hold (short labels, gaps at the 2 mm sensor floor).
  Sends GAP 0 and puts the full label + gap pitch in SIZE, so the
  printer feeds blind and stays in register.
- The default TSPL stream is byte-identical to 1.3.4. Whole-millimetre
  gaps still go out as "GAP 3 mm,0 mm"; only a fractional GapLength
  emits a decimal. Continuous queues are unchanged.
- GapLength under 1 mm on a sensor mode would go out as GAP 0, which the
  firmware reads as "continuous" and remembers across jobs; that now
  warns and falls back to 3 mm. Over the TSPL maximum of 25.4 mm clamps.
- The per-page log line now reports the SIZE height, tracking mode and
  gap actually sent.

* Wed Sep 02 2026 Run The Wall <hello@constly.com> - 1.3.4-1
- Auto-detect the 123inkt LW650XL PRO / "QIN LabelPrinter" (2e3c:5757) —
  community contribution, tested on real hardware (thanks @owlot). 300 dpi
  head; ieee1284_id says CMD:XPP,XL with no TSPL string, like the XP-420B.
- 2e3c is Artery's AT32 MCU vendor id, not a printer maker's, so the entry
  is matched on the exact pair only.
- Fix: tspl://auto could find no printer at all when cupsd ran in the
  foreground (cupsd -f) from a directory holding a file named like a
  wildcard entry (2d84:...). The known-id list is now matched with
  pathname expansion off.
- If you installed udev/99-tspl-label.rules by hand, re-copy it to pick up
  2e3c:5757. The rules are not shipped in the package, so upgrading will
  not.

* Sat Aug 22 2026 Run The Wall <hello@constly.com> - 1.3.3-1
- Auto-detect Zhuhai Poskey's second vendor id, 2d37, so the Xprinter
  XP-420B is found by tspl://auto (reported on 2d37:83d7).
- Device URI: write a USB id as vid-pid, e.g. tspl://2d37-83d7. CUPS reads
  the ":pid" of the old colon spelling as a port number and rejects the URI
  unless the pid is all digits, which refused 0fe6:811e and 2d84:b528. The
  colon form still resolves where CUPS accepts it.
- tspl://AUTO now works in any case, like the ids do.
- If you installed udev/99-tspl-label.rules by hand, re-copy it to pick up
  2d37. The rules are not shipped in the package, so upgrading will not.

* Fri Jul 31 2026 Run The Wall <hello@constly.com> - 1.3.2-1
- Auto-detect the FlashLabel Y43BT / Yxwl OEM engine (5958:0041) — community
  contribution, tested on real hardware (thanks @rcaril).
- HPRT SK41 confirmed working on 20d1:7008 (community report).

* Mon Jul 06 2026 Run The Wall <hello@constly.com> - 1.3.1-1
- Backend: spool the job and write it in one burst. Fixes multi-copy /
  multi-page jobs losing every page after the first: TSPL printers expect
  the whole job in one piece (checked by byte capture on our bench unit).

* Mon Jul 06 2026 Run The Wall <hello@constly.com> - 1.3.0-1
- Fix N copies printing N^2 labels (device copies via raster NumCopies).
- Spec-compliant "SIZE 100 mm" spacing; MediaTracking option (gap /
  black-mark / continuous / printer default); printer-default speed choice.
- Clip pages to head width; validate raster input; per-serial udev links.
- Hardware-free smoke tests in CI; README/USB-id fact-check corrections.

* Mon Jul 06 2026 Run The Wall <hello@constly.com> - 1.2.0-1
- Renamed hzd950-cups-driver -> tspl-cups-driver; tspl:// device URI.

* Sat Jul 05 2026 Run The Wall <hello@constly.com> - 1.1.0-1
- Generic multi-model TSPL support (Munbyn/iDPRT/HPRT/Beeprt/JADENS/...); 203 dpi.

* Fri Jul 03 2026 Run The Wall <hello@constly.com> - 1.0.3-1
- Version bump; verifies repo auto-upgrade path.

* Fri Jul 03 2026 Run The Wall <hello@constly.com> - 1.0.2-1
- Signed apt/dnf package repositories on GitHub Pages.

* Fri Jul 03 2026 Run The Wall <hello@constly.com> - 1.0.1-1
- Add PrintSpeed "1 in/sec" for heavy-ink jobs.

* Fri Jul 03 2026 Run The Wall <hello@constly.com> - 1.0.0-1
- Initial package: raster->TSPL filter, backend, PPD.
