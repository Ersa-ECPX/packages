# NXP firmware-imx is a self-extracting archive governed by its COPYING and SCR.txt.
# The DDR files are build inputs for imx-mkimage, kept outside /usr/lib/firmware.
%global sha512 34f69f773ce6a7cd0c00237e31ebbc9de1cfd61937a9ece3c6173876b5a47036c57a25ab8694c7c0ef33cecd7ca4de908fb9cede89349ef2b701eac7ab9d5b14

Name:           firmware-nxp-imx8mm
Version:        8.20
Release:        1%{?dist}
Summary:        NXP i.MX8M Mini SDMA and LPDDR4 training firmware
License:        LicenseRef-NXP-LA-OPT-SW
URL:            https://www.nxp.com/
Source0:        https://www.nxp.com/lgfiles/NMG/MAD/YOCTO/firmware-imx-%{version}.bin
BuildArch:      noarch
AutoReq:        no
AutoProv:       no

%description
The i.MX8M Mini SDMA firmware used at runtime and the four 202006 LPDDR4
training binaries required when assembling the board's SPL boot image.
NXP's license and software content register are installed with the files.

%prep
echo "%{sha512}  %{SOURCE0}" | sha512sum -c -
sh %{SOURCE0} --auto-accept
cd firmware-imx-%{version}
test -f COPYING && test -f SCR.txt

%build
:

%install
base=firmware-imx-%{version}
install -Dm0644 "$base/firmware/sdma/sdma-imx7d.bin" \
  %{buildroot}/usr/lib/firmware/imx/sdma/sdma-imx7d.bin
for stage in 1d 2d; do
  for memory in imem dmem; do
    name="lpddr4_pmu_train_${stage}_${memory}_202006.bin"
    install -Dm0644 "$base/firmware/ddr/synopsys/$name" \
      "%{buildroot}/usr/share/firmware-nxp/imx8mm/ddr/$name"
  done
done
install -Dm0644 "$base/COPYING" %{buildroot}/usr/share/licenses/%{name}/COPYING
install -Dm0644 "$base/SCR.txt" %{buildroot}/usr/share/licenses/%{name}/SCR.txt

%files
/usr/lib/firmware/imx/sdma/sdma-imx7d.bin
/usr/share/firmware-nxp/imx8mm/ddr/
%license /usr/share/licenses/%{name}/COPYING
%license /usr/share/licenses/%{name}/SCR.txt
