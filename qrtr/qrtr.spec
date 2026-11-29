# Qualcomm IPC Router (QRTR): the userspace library and tools for the kernel's net/qrtr, from linux-msm/qrtr.
# Built as postmarketOS and Alpine build it (qrtr 1.2): the userspace name service (qrtr-ns) is switched off, because the kernel has
# had its own name service (net/qrtr/ns.c, present in the msm8953-mainline 7.3 tree) and a second one would compete with it.
# Source0 is a release tarball; scripts/build-rpms refuses it unless its SHA-512 is the one below (also the one in Alpine's recipe,
# community/qrtr, checked 2026-11-29).
%global sha512 aec1dfc598a70f0128d81a56faab74a2a7676dc0c4ff2e858f76aaf815afb5b785af0cf18427212f92aec3c61297af3f94a64671ec5e161c4a340d2edcfaabdd

Name:           qrtr
Version:        1.2
Release:        1
Summary:        Userspace library and tools for the Qualcomm IPC Router
License:        BSD-3-Clause
URL:            https://github.com/linux-msm/qrtr
Source0:        %{url}/archive/v%{version}/qrtr-v%{version}.tar.gz

BuildRequires:  meson
BuildRequires:  gcc

%description
libqrtr and the tools for the Qualcomm IPC Router, the kernel socket family (AF_QIPCRTR) that Qualcomm SoCs use to reach their modem,
DSP and other remote processors. The userspace name service is not built; the kernel provides it.

%package devel
Summary:        Development files for qrtr
Requires:       %{name} = %{version}-%{release}

%description devel
Header and pkg-config file of libqrtr, for building rmtfs and tqftpserv.

%prep
%autosetup -n qrtr-%{version}

%build
%meson -Dqrtr-ns=disabled -Dsystemd-service=disabled
%meson_build

%install
%meson_install

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%license LICENSE
%{_bindir}/*
%{_libdir}/libqrtr.so.*

%files devel
%{_includedir}/libqrtr.h
%{_libdir}/libqrtr.so
%{_libdir}/pkgconfig/qrtr.pc

%changelog
* Sun Nov 29 2026 Ersa ECPX <packages@ersa.invalid> - 1.2-1
- Initial spec, after Alpine's community/qrtr (name service disabled)
