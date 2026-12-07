%global commit d1b6c22ea5837cf96783dcfa95134e12a2a1d2d1

Name:           firmware-nxp-imx8mm-mecha-comet-rev3
Version:        1
Release:        1.gitd1b6c22%{?dist}
Summary:        Rev3 board calibration for the i.MX8M Mini Comet
License:        LicenseRef-Broadcom-bcm43xx
URL:            https://github.com/Ersa-Studios/linux-mecha-firmware
Source0:        %{url}/archive/%{commit}/linux-mecha-firmware-%{commit}.tar.gz
BuildArch:      noarch
AutoReq:        no
AutoProv:       no
Requires:       firmware-broadcom-wlan-bcm43455

%description
The AW-CM256SM NVRAM calibration file used by the BCM43455 on the Rev3
Comet. The board's device tree identifies itself as fsl,imx8mm-evk; the
matching firmware filename is installed without changing the generic blob.

%prep
%autosetup -n linux-mecha-firmware-%{commit}

%build
:

%install
install -Dm0644 firmware/brcm/brcmfmac43455-sdio.AW-CM256SM.txt \
  %{buildroot}/usr/lib/firmware/brcm/brcmfmac43455-sdio.fsl,imx8mm-evk.txt
install -Dm0644 firmware/brcm/LICENCE.broadcom_bcm43xx \
  %{buildroot}/usr/share/licenses/%{name}/LICENCE.broadcom_bcm43xx

%files
/usr/lib/firmware/brcm/brcmfmac43455-sdio.fsl,imx8mm-evk.txt
%license /usr/share/licenses/%{name}/LICENCE.broadcom_bcm43xx
