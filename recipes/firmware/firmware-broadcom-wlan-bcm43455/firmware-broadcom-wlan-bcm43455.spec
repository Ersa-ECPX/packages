%global commit d1b6c22ea5837cf96783dcfa95134e12a2a1d2d1

Name:           firmware-broadcom-wlan-bcm43455
Version:        1
Release:        1.gitd1b6c22%{?dist}
Summary:        BCM43455 SDIO Wi-Fi and combo Bluetooth firmware
License:        LicenseRef-Broadcom-bcm43xx
URL:            https://github.com/Ersa-Studios/linux-mecha-firmware
Source0:        %{url}/archive/%{commit}/linux-mecha-firmware-%{commit}.tar.gz
BuildArch:      noarch
AutoReq:        no
AutoProv:       no

%description
The BCM43455 SDIO Wi-Fi image and calibration data, plus the BCM4345C0
Bluetooth controller image, pinned from the earlier Comet firmware collection.
Board-specific NVRAM is in a separate device package.

%prep
%autosetup -n linux-mecha-firmware-%{commit}

%build
:

%install
for name in brcmfmac43455-sdio.bin brcmfmac43455-sdio.clm_blob BCM4345C0.1MW.hcd; do
  install -Dm0644 "firmware/brcm/$name" "%{buildroot}/usr/lib/firmware/brcm/$name"
done
install -Dm0644 firmware/brcm/LICENCE.broadcom_bcm43xx \
  %{buildroot}/usr/share/licenses/%{name}/LICENCE.broadcom_bcm43xx

%files
/usr/lib/firmware/brcm/brcmfmac43455-sdio.bin
/usr/lib/firmware/brcm/brcmfmac43455-sdio.clm_blob
/usr/lib/firmware/brcm/BCM4345C0.1MW.hcd
%license /usr/share/licenses/%{name}/LICENCE.broadcom_bcm43xx
