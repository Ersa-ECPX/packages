# Keeps the system time at an offset to a real-time clock that works but cannot be written (swclock-offset 0.3.0). Many phones have such
# an RTC: one script writes the offset between the RTC (/sys/class/rtc/rtc0) and the system clock to a file at shutdown, another reads it at boot.
# Source0 is a release tarball; scripts/build-rpms refuses it unless its SHA-512 is the one below, which is also the one in
# postmarketOS's recipe (main/swclock-offset, checked 2026-11-29; the tarball from gitlab.nura.eco and from gitlab.postmarketos.org
# are identical). Only the scripts and the systemd units are built: the OpenRC files are not installed.
%global sha512 7779deaf688dd25b9abe8161c8a0651d11b1a44785ff4495a1c4a8b9ba2108a9e73c47cbdb3f8669c4e2e85bea884145f66311c9ce674c1464538695a9852dc0

Name:           swclock-offset
Version:        0.3.0
Release:        1
Summary:        Keep the system time at an offset to a non-writable RTC
License:        GPL-3.0-or-later
URL:            https://gitlab.nura.eco/nura/swclock-offset
Source0:        %{url}/-/archive/%{version}/swclock-offset-%{version}.tar.gz

BuildArch:      noarch
# The scripts are POSIX shell and use /sys/class/rtc/rtc0/since_epoch, date and mkdir (checked in 0.3.0); nothing else is required.

%description
For devices whose real-time clock keeps time but cannot be set. At shutdown the offset between the RTC and the system clock is saved
under /var/cache; at boot it is read back and applied, so the time in user space stays right across reboots. Installs the scripts, two
systemd services and swclock-offset.target. The services still have to be enabled by a preset.

%prep
%autosetup -n swclock-offset-%{version}

%build

%install
# The Makefile's `install` target also installs the OpenRC scripts; `bin` and `systemd` are the scripts and the systemd units
make DESTDIR=%{buildroot} prefix=%{_prefix} cachedir=%{_localstatedir}/cache bin systemd

%files
%license LICENSE
%{_bindir}/swclock-offset-boot
%{_bindir}/swclock-offset-shutdown
%{_unitdir}/swclock-offset.target
%{_unitdir}/swclock-offset-boot.service
%{_unitdir}/swclock-offset-shutdown.service

%changelog
* Sun Nov 29 2026 Ersa ECPX <packages@ersa.invalid> - 0.3.0-1
- Initial spec, after postmarketOS's recipe (OpenRC files not installed)
