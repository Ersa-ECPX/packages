# Squeekboard, the on-screen keyboard Phosh uses (World/Phosh/squeekboard), rebuilt against Tumbleweed's current libraries: the community
# build in home:alefnode:sdm845 needs libgnome-desktop-3.so.20, Tumbleweed ships .21, so its package cannot be installed (2026-12-02).
# scripts/build-rpms refuses Source0 unless its SHA-512 is the one below. Upstream ships no systemd user unit, so one is here (Source1).
# The Rust crates are downloaded by cargo during the build (needs network, and is not reproducible without the vendored copy that the
# community package keeps out of git: 33 MB). Not run on hardware yet.
%global sha512 34bf9ab4bf22371e2f7aa7111ba0b2047a4cb00f823deeeb43fc64e5b0d7f94fd288fa70f7931488f808bf22c53a404c8ca4325fc478799ed139bb99553ca25b

Name:           squeekboard
Version:        1.43.1
Release:        1
Summary:        On-screen keyboard for Wayland phones
License:        GPL-3.0-or-later
URL:            https://gitlab.gnome.org/World/Phosh/squeekboard
Source0:        %{url}/-/archive/v%{version}/squeekboard-v%{version}.tar.gz
Source1:        mobi.phosh.OSK.service
# Current Rust refuses its own declaration of libc's close() (u32 instead of i32 -> i32): a hard error, "invalid_runtime_symbol_definitions"
Patch0:         0001-close-matches-libc.patch

BuildRequires:  cargo
BuildRequires:  desktop-file-utils
BuildRequires:  feedbackd-devel
BuildRequires:  gcc
BuildRequires:  meson
BuildRequires:  rust
BuildRequires:  systemd-rpm-macros
BuildRequires:  pkgconfig(gio-2.0) >= 2.26
BuildRequires:  pkgconfig(gio-unix-2.0)
BuildRequires:  pkgconfig(gnome-desktop-3.0)
BuildRequires:  pkgconfig(gtk+-3.0)
BuildRequires:  pkgconfig(libbsd)
BuildRequires:  pkgconfig(wayland-client) >= 1.14
BuildRequires:  pkgconfig(wayland-protocols) >= 1.12
BuildRequires:  pkgconfig(xkbcommon)
Requires:       noto-coloremoji-fonts
ExclusiveArch:  aarch64

%description
Squeekboard is a virtual keyboard for Wayland, written for touch screens. Phosh starts it as its on-screen keyboard.

%prep
%autosetup -p1 -n squeekboard-v%{version}

%build
export CARGO_HOME=%{_builddir}/cargo-home
%meson
%meson_build

%install
export CARGO_HOME=%{_builddir}/cargo-home
%meson_install
install -Dm644 %{SOURCE1} %{buildroot}%{_userunitdir}/mobi.phosh.OSK.service
%find_lang %{name}

%files -f %{name}.lang
%{_bindir}/*
%{_datadir}/applications/sm.puri.Squeekboard.desktop
%{_datadir}/glib-2.0/schemas/sm.puri.Squeekboard.gschema.xml
%{_userunitdir}/mobi.phosh.OSK.service
%doc README.md
%license COPYING

%changelog
