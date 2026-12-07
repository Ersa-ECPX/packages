# Pinned source: scripts/build-rpms exports exactly this commit of the checkout with `git archive`.
# Branch barni2000/7.3/develop of msm8953-mainline's Linux tree (Linux 7.3.0, Qualcomm MSM8953 / SDM450 / SDM632 phones).
# Change forkurl and the commit when the tree is forked to Ersa-ECPX.
%global commit      9e921a3c1eeba9c9826824c8aad6b288227c2682
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global forkurl     https://github.com/msm8953-mainline/linux

# `make kernelrelease` of this tree with ecp.config: VERSION.PATCHLEVEL.SUBLEVEL from the Makefile plus CONFIG_LOCALVERSION.
# %%build checks it, because the module directory below is named after it.
%global kbase       7.3.0
%global klocal      -ecp-msm8953
%global krel        %{kbase}%{klocal}

# Built with clang and the LLVM tools (make LLVM=1), as postmarketOS builds this kernel: clang targets aarch64 whatever the build
# host is, so there is no separate cross toolchain.
# A kernel is not stripped or debug-packaged by rpm: modules are stripped by the kernel build (INSTALL_MOD_STRIP, llvm-strip), and
# rpm's own strip would be the host's, not an aarch64 one, when this is built on another architecture.
# Read by scripts/build-rpms: clang builds for aarch64 on any host, so this is cross-built on the host's platform (--target from
# ExclusiveArch) and not compiled under qemu emulation.
%global cross 1

%global debug_package %{nil}
%global __strip /bin/true
%global _build_id_links none
%global __os_install_post %{nil}

Name:           kernel-msm8953
Version:        %{kbase}
Release:        0.6.git%{shortcommit}%{?dist}
Summary:        Linux kernel for Qualcomm MSM8953, SDM450 and SDM632 phones (msm8953-mainline)

License:        GPL-2.0-only WITH Linux-syscall-note
URL:            %{forkurl}
Source0:        %{forkurl}/archive/%{commit}/linux-%{commit}.tar.gz
# The kernel configuration postmarketOS uses for this SoC (linux-postmarketos-qcom-msm8953, config-postmarketos-qcom-msm8953.aarch64
# in pmaports device/community, SHA-512 c2c568d8...2dfb30, byte for byte as published; it is built from defconfig, msm8953.config and
# the device configs). It enables the display panel drivers of the supported phones (for rosy DRM_PANEL_XIAOMI_ROSY_*), the charger and
# fuel gauge, haptics, LEDs and sensors; defconfig + msm8953.config alone does not (checked: no rosy panel driver).
Source1:        config-postmarketos-qcom-msm8953.aarch64
# What the Ersa Compute Platform image needs on top of it: EROFS, dm-verity, btrfs and overlayfs built in, SELinux, a fixed kernel release.
Source2:        ecp.config
# scripts/build-rpms copies only top-level package files to SOURCES.
Patch0:         0001-ASoC-codecs-add-AW87319-speaker-amplifier-driver.patch
Patch1:         0002-dt-bindings-sound-add-Awinic-AW87319-amplifier.patch
Patch2:         0003-arm64-dts-qcom-sdm450-xiaomi-rosy-add-AW87319-amplifier.patch

ExclusiveArch:  aarch64
AutoReq:        no

BuildRequires:  bc
BuildRequires:  bison
BuildRequires:  flex
BuildRequires:  clang
BuildRequires:  lld
BuildRequires:  llvm
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  kmod
BuildRequires:  dtc
BuildRequires:  pkgconfig(libelf)
BuildRequires:  pkgconfig(openssl)

%description
The Linux %{kbase} kernel from msm8953-mainline's tree for phones with Qualcomm MSM8953, SDM450 and SDM632 SoCs (branch
barni2000/7.3/develop), built with clang like postmarketOS builds it, with postmarketOS's configuration for this SoC plus the
options the Ersa Compute Platform needs.
It installs the uncompressed kernel image, the device trees, the modules and the configuration under
/usr/lib/modules/%{krel}/. It makes no unified kernel image and installs no boot loader: a device image builds its own boot
files from these (an Android boot image, or the files a second-stage boot loader such as lk2nd reads).

%prep
%autosetup -p1 -n linux-%{commit}

%build
export ARCH=arm64 LLVM=1
# postmarketOS's configuration for this SoC (written for 7.1.3: olddefconfig gives new symbols their defaults) + ours
cp %{SOURCE1} .config
scripts/kconfig/merge_config.sh -m .config %{SOURCE2}
make olddefconfig
# `make kernelrelease` only includes CONFIG_LOCALVERSION once `make prepare` has written include/config/kernel.release. (In a git
# checkout it would also append "+"; the exported source of Source0 has no .git, so it does not here.)
make %{?_smp_mflags} prepare
test "$(make -s kernelrelease)" = "%{krel}" || { echo "kernel release is $(make -s kernelrelease), expected %{krel}" >&2; exit 1; }
# Device trees of the boards this tree supports for these SoCs (the .dtsi files are includes, not boards)
DTBS="$(cd arch/arm64/boot/dts/qcom && ls msm8953-*.dts sdm450-*.dts sdm632-*.dts | sed 's/\.dts$/.dtb/; s|^|qcom/|')"
echo "$DTBS" > dtbs.list
make %{?_smp_mflags} Image modules $DTBS

%install
export ARCH=arm64 LLVM=1
KDIR=%{buildroot}/usr/lib/modules/%{krel}
# The kernel's own depmod step runs `depmod -b <INSTALL_MOD_PATH>`, which kmod 34 resolves to <INSTALL_MOD_PATH>/usr/lib/modules and
# fails; depmod is skipped here and run below with the buildroot itself as its base (tested with kmod 34.4).
make modules_install INSTALL_MOD_PATH=%{buildroot}/usr INSTALL_MOD_STRIP=1 DEPMOD=true
depmod -b %{buildroot} -a %{krel}
# No kernel-devel here: the links point into the build directory
rm -f $KDIR/build $KDIR/source
# The uncompressed arm64 image (what a boot loader that does not decompress needs); mkosi looks for `vmlinuz` in this directory
install -Dm0644 arch/arm64/boot/Image $KDIR/vmlinuz
install -Dm0644 .config $KDIR/config
install -Dm0644 System.map $KDIR/System.map
while read -r dtb; do install -Dm0644 arch/arm64/boot/dts/$dtb $KDIR/dtb/$dtb; done < dtbs.list

%files
/usr/lib/modules/%{krel}

%changelog
* Sun Nov 29 2026 Ersa ECPX <packages@ersa.invalid> - 7.3.0-0.6.git9e921a3
- CONFIG_NFT_FIB_INET=m: firewalld could not load its nftables rules (reverse-path filter) and exited
- AW87319: log when the amplifier is switched on or off, and when its profile write fails

* Sun Nov 29 2026 Ersa ECPX <packages@ersa.invalid> - 7.3.0-0.5.git9e921a3
- Rebuild: 0.4 still carried the old amplifier route (the patch edit was made in a copy the build does not read); LINEOUT_OUT is now SPK_OUT

* Sun Nov 29 2026 Ersa ECPX <packages@ersa.invalid> - 7.3.0-0.4.git9e921a3
- Rebuild: the 0.3 package carried the earlier route (LINEOUT_OUT); the speaker amplifier is fed from SPK_OUT

* Sun Nov 29 2026 Ersa ECPX <packages@ersa.invalid> - 7.3.0-0.3.git9e921a3
- CONFIG_FW_LOADER_COMPRESS_XZ=y (ecp.config): the GPU firmware in linux-firmware is xz-compressed
- Add the Awinic AW87319 speaker amplifier driver, its binding and the rosy device tree wiring (patches 0001-0003; CONFIG_SND_SOC_AW87319=m)

* Sun Nov 29 2026 Ersa ECPX <packages@ersa.invalid> - 7.3.0-0.2.git9e921a3
- CONFIG_DM_INIT=y (ecp.config): the kernel creates the dm-verity root from dm-mod.create= for a device with a small first stage

* Sun Nov 29 2026 Ersa ECPX <packages@ersa.invalid> - 7.3.0-0.1.git9e921a3
- Initial spec for msm8953-mainline barni2000/7.3/develop at 9e921a3 (clang; the package itself not built yet)
