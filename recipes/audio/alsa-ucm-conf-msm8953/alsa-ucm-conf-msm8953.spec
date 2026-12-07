# ALSA UCM configuration for Qualcomm MSM8953 devices: msm8953-mainline's fork of alsa-ucm-conf (based on upstream 1.2.13).
# It already has ucm2/conf.d/xiaomi-rosy, which matches the kernel's sound card name for the Redmi 5 (model = "xiaomi-rosy" in the
# device tree) and uses the onclite HiFi profile, besides the other boards of the family and the msm8953-wcd codec sequences. The
# commit is the one postmarketOS packages in soc-qcom-msm8953 (its ucm subpackage, which also provides alsa-ucm-conf).
# Pinned source: scripts/build-rpms exports exactly this commit with `git archive`.
# Change forkurl and the commit when the tree is forked to Ersa-ECPX.
%global commit      501bb905f2a34c0a9a4afbf6db190cb9e9cbec91
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global forkurl     https://github.com/msm8953-mainline/alsa-ucm-conf

Name:           alsa-ucm-conf-msm8953
Version:        1.2.13
Release:        0.2.git%{shortcommit}%{?dist}
Summary:        ALSA UCM configuration for Qualcomm MSM8953 devices

License:        BSD-3-Clause
URL:            %{forkurl}
Source0:        %{forkurl}/archive/%{commit}/alsa-ucm-conf-%{commit}.tar.gz

# The rosy use case does not exist upstream (the fork's xiaomi-rosy config points at the Redmi 7's, which has no speaker).
Source1:        rosy-HiFi.conf
Source2:        xiaomi-rosy.conf

BuildArch:      noarch

# It installs over the files of the distribution's alsa-ucm-conf, which audio software depends on, so it replaces that package.
Provides:       alsa-ucm-conf = %{version}
Conflicts:      alsa-ucm-conf

%description
UCM (Use Case Manager) configuration files for the audio hardware of Qualcomm MSM8953 phones: the msm8953 codec sequences and a
configuration per board, selected by the sound card name from the device tree (for the Xiaomi Redmi 5, xiaomi-rosy). It is the
msm8953-mainline fork of alsa-ucm-conf and replaces the distribution package.

%prep
%autosetup -n alsa-ucm-conf-%{commit}

%build

%install
install -d %{buildroot}%{_datadir}/alsa
cp -a ucm2 %{buildroot}%{_datadir}/alsa/
install -Dm0644 %{SOURCE1} %{buildroot}%{_datadir}/alsa/ucm2/Xiaomi/rosy/HiFi.conf
install -Dm0644 %{SOURCE2} %{buildroot}%{_datadir}/alsa/ucm2/conf.d/xiaomi-rosy/xiaomi-rosy.conf

%files
%license LICENSE
%{_datadir}/alsa/ucm2

%changelog
* Sun Nov 29 2026 Ersa ECPX <packages@ersa.invalid> - 1.2.13-0.2.git501bb90
- Add the Xiaomi Redmi 5 (rosy) use case with a Speaker device; point xiaomi-rosy at it; set RX3 Digital Volume at boot

* Sun Nov 29 2026 Ersa ECPX <packages@ersa.invalid> - 1.2.13-0.1.git501bb90
- Initial spec for msm8953-mainline's alsa-ucm-conf at 501bb90
