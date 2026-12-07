# Qualcomm remote filesystem service (rmtfs), from linux-msm/rmtfs: serves the modem's file storage requests over QRTR.
# Source0 is a release tarball; scripts/build-rpms refuses it unless its SHA-512 is the one below (also the one in Alpine's recipe,
# community/rmtfs, checked 2026-11-29). Alpine's OpenRC files are not used: upstream's systemd units and udev rules are installed.
%global sha512 0cd4dfe00e9a679563a631d8f28f7336c79b016e0c15f1bf20529243944b86b31a01a82a0ddb244d13aafbf04fc31ea9d82d8055d49d843cfba0739f7a802e95

Name:           rmtfs
Version:        1.3
Release:        1
Summary:        Qualcomm remote filesystem service
License:        BSD-3-Clause
URL:            https://github.com/linux-msm/rmtfs
Source0:        %{url}/archive/v%{version}/rmtfs-v%{version}.tar.gz

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  pkgconfig(libudev)
BuildRequires:  qrtr-devel
Requires:       qrtr

%description
rmtfs answers the modem's requests for its persistent storage (the remote filesystem) over the Qualcomm IPC Router, using the modem
partitions of the device. It ships the systemd units and the udev rules that upstream provides.

%prep
%autosetup -n rmtfs-%{version}

%build
%make_build prefix=%{_prefix} CFLAGS="%{optflags}"

%install
%make_install prefix=%{_prefix}

%files
%license LICENSE
%{_bindir}/rmtfs
%{_unitdir}/rmtfs.service
%{_unitdir}/rmtfs-dir.service
%{_prefix}/lib/udev/rules.d/rmtfs.rules

%changelog
* Sun Nov 29 2026 Ersa ECPX <packages@ersa.invalid> - 1.3-1
- Initial spec, after Alpine's community/rmtfs
