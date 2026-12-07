%global commit 98f2850cc26568705baaa8f27059360e4a3ce2dd
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global krel 6.6.36-ecp-imx8mm
%global cross 1
%global debug_package %{nil}
%global __strip /bin/true
%global _build_id_links none
%global __os_install_post %{nil}

Name:           kernel-nxp-imx8mm-mecha-comet-rev3
Version:        6.6.36
Release:        1.git%{shortcommit}%{?dist}
Summary:        Mecha i.MX8M Mini Linux kernel for Ersa Compute Platform
License:        GPL-2.0-only WITH Linux-syscall-note
URL:            https://github.com/chiragp-mecha/linux-imx
Source0:        %{url}/archive/%{commit}/linux-imx-%{commit}.tar.gz
Source1:        ecp.config
Source2:        platform.config
Source3:        device.config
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
The pinned Mecha/NXP 6.6 kernel, its modules and the i.MX8M Mini Comet Rev3
device tree. The configuration adds the immutable root, persistence, SELinux
and EFI features needed by the Ersa Compute Platform image. Boot firmware is
packaged separately.

%prep
%autosetup -n linux-imx-%{commit}

%build
export ARCH=arm64 LLVM=1
make mecha_v8_defconfig
scripts/kconfig/merge_config.sh -m .config %{SOURCE2} %{SOURCE3} %{SOURCE1}
make olddefconfig
for option in CONFIG_EROFS_FS CONFIG_BLK_DEV_DM CONFIG_DM_INIT CONFIG_DM_VERITY CONFIG_BTRFS_FS CONFIG_OVERLAY_FS CONFIG_SECURITY_SELINUX CONFIG_EFI_STUB; do
  grep -qx "$option=y" .config || { echo "$option was not enabled" >&2; exit 1; }
done
make %{?_smp_mflags} prepare
actual=$(make -s kernelrelease)
test "$actual" = "%{krel}" || { echo "kernel release $actual differs from %{krel}" >&2; exit 1; }
make %{?_smp_mflags} Image modules freescale/imx8mm-mecha-comet-m-gen1-rev3.dtb

%install
export ARCH=arm64 LLVM=1
module_dir=%{buildroot}/usr/lib/modules/%{krel}
make modules_install INSTALL_MOD_PATH=%{buildroot}/usr INSTALL_MOD_STRIP=1 DEPMOD=true
depmod -b %{buildroot} -a %{krel}
rm -f "$module_dir/build" "$module_dir/source"
install -Dm0644 arch/arm64/boot/Image "$module_dir/vmlinuz"
install -Dm0644 .config "$module_dir/config"
install -Dm0644 System.map "$module_dir/System.map"
install -Dm0644 arch/arm64/boot/dts/freescale/imx8mm-mecha-comet-m-gen1-rev3.dtb \
  "$module_dir/dtb/freescale/imx8mm-mecha-comet-m-gen1-rev3.dtb"

%files
/usr/lib/modules/%{krel}
