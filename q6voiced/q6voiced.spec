# Userspace QDSP6 voice driver daemon: connects call audio to ModemManager over D-Bus (q6voiced 0.3.1, the postmarketOS project, now
# at gitlab.nura.eco/nura/q6voiced). Source0 is a release tarball; scripts/build-rpms refuses it unless its SHA-512 is the one below
# (also the one in the postmarketOS recipe, checked 2026-11-29). The OpenRC script is not installed; the systemd unit is.
%global sha512 ab41adb9724747054b660794df7bcb73afb55f5ce086a5b3f9b1c8107048a7febb54a6e3415a47f01d2b715f9012a9508ca17a9f84b72061503d214b01b1bbb0

Name:           q6voiced
Version:        0.3.1
Release:        1
Summary:        Userspace QDSP6 voice driver daemon for ModemManager
License:        MIT
URL:            https://gitlab.nura.eco/nura/q6voiced
Source0:        %{url}/-/archive/%{version}/q6voiced-%{version}.tar.gz

BuildRequires:  meson >= 1.10
BuildRequires:  gcc
BuildRequires:  pkgconfig(alsa)
BuildRequires:  pkgconfig(dbus-1)

%description
q6voiced opens the voice call audio path of the Qualcomm QDSP6 audio DSP when ModemManager reports a call, so that call audio flows
between the modem and the sound card.

%prep
%autosetup -n q6voiced-%{version}

%build
%meson -Dopenrc=disabled -Dsystemd=enabled
%meson_build

%install
%meson_install

%files
%license LICENSE
%{_bindir}/q6voiced
%{_unitdir}/q6voiced.service

%changelog
* Sun Nov 29 2026 Ersa ECPX <packages@ersa.invalid> - 0.3.1-1
- Initial spec, after the postmarketOS recipe (OpenRC script not installed)
