# Loads the firmware that sits on the dedicated partitions of a Qualcomm phone (modem, persist, ...) for the kernel, at boot
# (msm-firmware-loader 1.9.0, postmarketOS). Source0 is a release tarball; scripts/build-rpms refuses it unless its SHA-512 is the one
# below (also the one in the postmarketOS recipe, main/msm-firmware-loader, checked 2026-11-29).
# Not packaged: the hexagonrpcd drop-ins of that recipe (hexagonrpcd is not in Tumbleweed) and the OpenRC scripts.
%global sha512 2c83289c67588a2dfa9623c7f5b4b94de5d9ca89fbace1c1f49036a87f2803ed2334402a8af598966ed55ad9a9e72e873f41f21305d620830334f87f8e316014

Name:           msm-firmware-loader
Version:        1.9.0
Release:        1
Summary:        Load firmware from the dedicated partitions of Qualcomm devices
License:        MIT
URL:            https://gitlab.postmarketos.org/postmarketOS/msm-firmware-loader
Source0:        %{url}/-/archive/%{version}/msm-firmware-loader-%{version}.tar.gz

BuildArch:      noarch

%description
Mounts the firmware partitions of a Qualcomm device at boot, links the blobs it finds there into one directory that the kernel is
given as an extra firmware path, and so lets one root filesystem serve several devices as long as their blobs are on the device.
The firmware stays on the phone: nothing proprietary is in this package.

%prep
%autosetup -n msm-firmware-loader-%{version}

%build

%install
install -Dm0755 msm-firmware-loader.sh %{buildroot}%{_bindir}/msm-firmware-loader.sh
install -Dm0755 msm-firmware-loader-unpack.sh %{buildroot}%{_bindir}/msm-firmware-loader-unpack.sh
# upstream's units name /usr/sbin; the scripts are installed in %{_bindir}
install -Dm0644 msm-firmware-loader.service %{buildroot}%{_unitdir}/msm-firmware-loader.service
install -Dm0644 msm-firmware-loader-unpack.service %{buildroot}%{_unitdir}/msm-firmware-loader-unpack.service
sed -i 's|/usr/sbin/|%{_bindir}/|g' %{buildroot}%{_unitdir}/msm-firmware-loader*.service

%files
%license LICENSE
%{_bindir}/msm-firmware-loader.sh
%{_bindir}/msm-firmware-loader-unpack.sh
%{_unitdir}/msm-firmware-loader.service
%{_unitdir}/msm-firmware-loader-unpack.service

%changelog
* Sun Nov 29 2026 Ersa ECPX <packages@ersa.invalid> - 1.9.0-1
- Initial spec, after the postmarketOS recipe (units pointed at %{_bindir})
