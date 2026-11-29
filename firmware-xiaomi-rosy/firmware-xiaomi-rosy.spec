# Firmware of the Xiaomi Redmi 5 (rosy): ADSP (audio), modem, Wi-Fi/Bluetooth (WCNSS), video (venus) and the Adreno 506 zap shader, from the
# private repository below (extracted unmodified from Xiaomi's stock ROM; SOURCE.md there says from where). Proprietary: the right to
# redistribute these files has not been established, so the repository stays private and images with this package are for our own devices.
%global repo        https://github.com/Ersa-ECPX/firmware-qcom-msm8953-xiaomi-rosy
%global commit      502db01916e8b3a3244f4028f7ea54c019f80013
%global shortcommit %(c=%{commit}; echo ${c:0:7})

%global debug_package %{nil}
%global __strip /bin/true
%global __os_install_post %{nil}

Name:           firmware-xiaomi-rosy
Version:        0
Release:        2.git%{shortcommit}%{?dist}
Summary:        Firmware for the Xiaomi Redmi 5 (rosy): ADSP, modem, Wi-Fi, video and GPU

License:        LicenseRef-Proprietary
URL:            %{repo}
Source0:        %{repo}/archive/%{commit}/firmware-qcom-msm8953-xiaomi-rosy-%{commit}.tar.gz

BuildArch:      noarch
AutoReq:        no

%description
Signed firmware of the Qualcomm MSM8953 phone, installed where the mainline kernel asks for it: adsp.*, mba.mbn, modem.*, wcnss.* and
venus.* directly under /usr/lib/firmware, and the GPU zap shader under qcom/msm8953/xiaomi/rosy/. Proprietary firmware.

%prep
%autosetup -n firmware-qcom-msm8953-xiaomi-rosy-%{commit}

%build

%install
mkdir -p %{buildroot}/usr/lib
cp -a usr/lib/firmware %{buildroot}/usr/lib/firmware
find %{buildroot}/usr/lib/firmware -type f -exec chmod 0644 {} +

%files
/usr/lib/firmware/adsp.*
/usr/lib/firmware/mba.mbn
/usr/lib/firmware/modem.*
/usr/lib/firmware/venus.*
/usr/lib/firmware/wcnss.*
/usr/lib/firmware/qcom/msm8953/xiaomi/rosy

%changelog
* Sun Nov 29 2026 Ersa ECPX <packages@ersa.invalid> - 0-2.git502db01
- Build from Ersa-ECPX/firmware-qcom-msm8953-xiaomi-rosy (private): add ADSP, modem, WCNSS and venus firmware from the stock ROM
