%global commit 19e2b79ff682fc3a546383a04b84e77a404347c9
%global atf_commit 616a4588f333522d50a55bedd2b9a90a51474a75
%global mkimage_commit 4ea367f2f8df1543891d62d29ae9bfaa423f442d
%global source3_sha512 34f69f773ce6a7cd0c00237e31ebbc9de1cfd61937a9ece3c6173876b5a47036c57a25ab8694c7c0ef33cecd7ca4de908fb9cede89349ef2b701eac7ab9d5b14

Name:           u-boot-nxp-imx8mm-mecha-comet-rev3
Version:        2023.04
Release:        1.git19e2b79%{?dist}
Summary:        SPL, BL31 and U-Boot boot image for Mecha Comet Rev3
License:        GPL-2.0-or-later AND BSD-3-Clause AND LicenseRef-NXP-LA-OPT-SW
URL:            https://github.com/ersascape/u-boot
Source0:        %{url}/archive/%{commit}/u-boot-%{commit}.tar.gz
Source1:        https://github.com/ersascape/imx-atf/archive/%{atf_commit}/imx-atf-%{atf_commit}.tar.gz
Source2:        https://github.com/ersascape/imx-mkimage/archive/%{mkimage_commit}/imx-mkimage-%{mkimage_commit}.tar.gz
Source3:        https://www.nxp.com/lgfiles/NMG/MAD/YOCTO/firmware-imx-8.20.bin
ExclusiveArch:  aarch64
AutoReq:        no
BuildRequires:  bc
BuildRequires:  bison
BuildRequires:  flex
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  dtc
BuildRequires:  swig
BuildRequires:  python3-devel
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(gnutls)
BuildRequires:  pkgconfig(zlib)
BuildRequires:  pkgconfig(uuid)

%description
Pinned SPL, ARM Trusted Firmware BL31 and U-Boot assembled with imx-mkimage
and NXP LPDDR4 training firmware. The package provides a flashable artifact;
installation does not write boot firmware to any device.

%prep
%setup -q -c -n boot-%{name}
tar -xzf %{SOURCE1}
tar -xzf %{SOURCE2}
echo "%{source3_sha512}  %{SOURCE3}" | sha512sum -c -
sh %{SOURCE3} --auto-accept

%build
make -C imx-atf-%{atf_commit} %{?_smp_mflags} PLAT=imx8mm bl31
uboot="$PWD/u-boot-%{commit}"
make -C "$uboot" mecha_cometm_gen1_defconfig
make -C "$uboot" %{?_smp_mflags}
mk="$PWD/imx-mkimage-%{mkimage_commit}"
fw="$PWD/firmware-imx-8.20"
install -m0644 "$uboot/spl/u-boot-spl.bin" "$mk/iMX8M/u-boot-spl.bin"
install -m0644 "$uboot/u-boot-nodtb.bin" "$mk/iMX8M/u-boot-nodtb.bin"
install -m0644 "$uboot/arch/arm/dts/mecha-comet.dtb" "$mk/iMX8M/mecha-comet.dtb"
install -m0644 "$uboot/arch/arm/dts/mecha-comet.dtb" "$mk/iMX8M/mecha-comet-evk.dtb"
install -m0755 "$uboot/tools/mkimage" "$mk/iMX8M/mkimage_uboot"
install -m0644 "imx-atf-%{atf_commit}/build/imx8mm/release/bl31.bin" "$mk/iMX8M/bl31.bin"
install -m0644 "$fw"/firmware/ddr/synopsys/lpddr4*.bin "$mk/iMX8M/"
install -m0644 "$fw"/firmware/hdmi/cadence/signed_*imx8m.bin "$mk/iMX8M/"
# This host-only packer needs zlib, but not a static host C runtime.
make -C "$mk" CFLAGS="-O2 -Wall -std=c99" SOC=iMX8MM PLAT=mecha-comet flash_evk

%install
install -Dm0644 "imx-mkimage-%{mkimage_commit}/iMX8M/flash.bin" \
  %{buildroot}/usr/share/u-boot/comet-m/phone-boot.img
install -Dm0644 firmware-imx-8.20/COPYING \
  %{buildroot}/usr/share/licenses/%{name}/COPYING-NXP

%files
/usr/share/u-boot/comet-m/phone-boot.img
%license /usr/share/licenses/%{name}/COPYING-NXP
