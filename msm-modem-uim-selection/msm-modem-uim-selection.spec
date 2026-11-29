# SIM slot selection for Qualcomm modems: the uim-selection part of msm-modem (version 13, gitlab.nura.eco/nura/msm-modem, formerly
# postmarketOS). A service that, before ModemManager starts, picks the SIM slot with qmicli once rmtfs has the modem running.
# The other parts of msm-modem (wwan-port for old SoCs, downstream for downstream kernels) are off, as is OpenRC.
# Source0 is a release tarball; scripts/build-rpms refuses it unless its SHA-512 is the one below, which is the checksum of the tarball
# as downloaded on 2026-11-29 (no packaging recipe of postmarketOS or Alpine was found to compare it with).
%global sha512 f293d63f3e770618d6c5218b41e2c97d6446cdb745e0b531c816a0d1513486ac29106bbad8d027e5949bb9d4e1b4b27d14572b48c23967e2a0f0bcb24244e0bc

Name:           msm-modem-uim-selection
Version:        13
Release:        1
Summary:        SIM slot selection for Qualcomm modems
License:        GPL-3.0-or-later
URL:            https://gitlab.nura.eco/nura/msm-modem
Source0:        %{url}/-/archive/%{version}/msm-modem-%{version}.tar.gz

BuildArch:      noarch
BuildRequires:  meson >= 1.1
BuildRequires:  gcc
# The script runs qmicli; the unit requires rmtfs.service and starts before ModemManager.service
Requires:       libqmi-tools
Requires:       rmtfs

%description
msm-modem-uim-selection selects the active SIM slot of a Qualcomm modem through QMI (qmicli) after rmtfs has started the modem and
before ModemManager looks for it. SIM_WAIT_TIME sets how long it waits for a SIM to appear.

%prep
%autosetup -n msm-modem-%{version}

%build
%meson -Dopenrc=false -Dsystemd=true -Duim-selection=true -Dwwan-port=false -Ddownstream=false
%meson_build

%install
%meson_install

%files
%license LICENSE
%{_libexecdir}/msm-modem-uim-selection
%{_unitdir}/msm-modem-uim-selection.service
%{_unitdir}/rmtfs.service.d/msm-modem-uim-selection.override.conf

%changelog
* Sun Nov 29 2026 Ersa ECPX <packages@ersa.invalid> - 13-1
- Initial spec for the uim-selection part of msm-modem 13
