# Trivial File Transfer Protocol server over QRTR (tqftpserv), from linux-msm/tqftpserv: serves firmware files to the modem and DSPs.
# Source0 is a release tarball; scripts/build-rpms refuses it unless its SHA-512 is the one below (also the one in Alpine's recipe,
# community/tqftpserv, checked 2026-11-29). xz and zstd support are built in because firmware files are usually stored compressed.
%global sha512 1e43ef53633baf8b06132dc84bf8274ab9cf96c7d5c4c99b31d908f03ed6e90fc1a67ade76220ef2ed87eac8be50f5ac2de554ec3a604f026054ba6609364a74

Name:           tqftpserv
Version:        1.3
Release:        1
Summary:        TFTP server over the Qualcomm IPC Router
License:        BSD-3-Clause
URL:            https://github.com/linux-msm/tqftpserv
Source0:        %{url}/archive/v%{version}/tqftpserv-v%{version}.tar.gz

BuildRequires:  meson
BuildRequires:  gcc
BuildRequires:  qrtr-devel
BuildRequires:  pkgconfig(libzstd)
BuildRequires:  pkgconfig(liblzma)
Requires:       qrtr

%description
tqftpserv answers the TFTP requests that the modem and the other remote processors of a Qualcomm SoC send over the Qualcomm IPC
Router when they load firmware, reading the files from the firmware directories of the system.

%prep
%autosetup -n tqftpserv-%{version}

%build
%meson -Dsystemd-unit-prefix=%{_unitdir}/
%meson_build

%install
%meson_install

%files
%license LICENSE
%{_bindir}/tqftpserv
%{_bindir}/populate-readwrite.sh
%{_unitdir}/tqftpserv.service
%{_unitdir}/tqftpserv-populate-readwrite.service

%changelog
* Sun Nov 29 2026 Ersa ECPX <packages@ersa.invalid> - 1.3-1
- Initial spec, after Alpine's community/tqftpserv
