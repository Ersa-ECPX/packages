# openSUSE Tumbleweed's gnome-initial-setup spec (MIT, Copyright (c) SUSE LLC and contributors), building Ersa's
# fork instead. It keeps the package name, so its higher release replaces openSUSE's in the image.
# Pinned source: the build script exports exactly this commit with `git archive`.
%global commit      f6a04c560bbecc16d1952fd1af1fa26ecdd6477b
%global shortcommit %(c=%{commit}; echo ${c:0:7})

Name:           gnome-initial-setup
Version:        51.1
Release:        103.git%{shortcommit}%{?dist}
Summary:        GNOME Initial Setup Assistant
License:        GPL-2.0-or-later
Group:          System/GUI/GNOME
URL:            https://github.com/Ersa-ECPX/ersa-initial-setup
Source0:        %{url}/archive/%{commit}/ersa-initial-setup-%{commit}.tar.gz

BuildRequires:  krb5-devel
BuildRequires:  meson >= 0.60.0
BuildRequires:  pkgconfig
BuildRequires:  sysuser-tools
BuildRequires:  vala
BuildRequires:  pkgconfig(webkitgtk-6.0)
BuildRequires:  pkgconfig(accountsservice) >= 26.12.8
BuildRequires:  pkgconfig(fontconfig)
BuildRequires:  pkgconfig(gdm) >= 3.8.3
BuildRequires:  pkgconfig(geocode-glib-2.0) >= 2.6.0
BuildRequires:  pkgconfig(gio-unix-2.0) >= 2.53.0
BuildRequires:  pkgconfig(gnome-desktop-4)
BuildRequires:  pkgconfig(goa-1.0)
BuildRequires:  pkgconfig(goa-backend-1.0)
BuildRequires:  pkgconfig(gobject-introspection-1.0)
BuildRequires:  pkgconfig(gsettings-desktop-schemas) >= 3.37.1
BuildRequires:  pkgconfig(gstreamer-1.0)
BuildRequires:  pkgconfig(gtk4) >= 4.17
BuildRequires:  pkgconfig(gweather4)
BuildRequires:  pkgconfig(ibus-1.0) >= 1.4.99
BuildRequires:  pkgconfig(iso-codes)
BuildRequires:  pkgconfig(json-glib-1.0)
BuildRequires:  pkgconfig(libadwaita-1) >= 1.2.alpha
BuildRequires:  pkgconfig(libgeoclue-2.0) >= 2.3.1
BuildRequires:  pkgconfig(libnm) >= 1.2
BuildRequires:  pkgconfig(libnma-gtk4) >= 1.0
BuildRequires:  pkgconfig(libqrencode)
BuildRequires:  pkgconfig(libsecret-1) >= 0.18.8
BuildRequires:  pkgconfig(pango) >= 1.32.5
BuildRequires:  pkgconfig(polkit-gobject-1) >= 0.103
BuildRequires:  pkgconfig(pwquality)
BuildRequires:  pkgconfig(rest-1.0)
BuildRequires:  pkgconfig(systemd) >= 242
# Remove the yelp document dependency on both sle and leap, keeping tw consistent with upstream
%if !0%{?sle_version}
Requires:       gnome-getting-started-docs
%endif
%{?sysusers_requires}
# Ersa ID signs in with "foundation identity login" and fetches the account picture with curl.
Requires:       curl
Requires:       foundation
Requires:       orca

%description
Initial assistant, helping you to get the system up and running.

# openSUSE's %%lang_package, written out because the build script also reads this spec on other systems.
%package lang
Summary:        Translations for %{name}
Group:          System/Localization
Requires:       %{name} = %{version}
Provides:       %{name}-lang-all = %{version}
Supplements:    %{name}
BuildArch:      noarch

%description lang
Translations of the GNOME Initial Setup Assistant.

%prep
%autosetup -n ersa-initial-setup-%{commit}

%build
%sysusers_generate_pre data/%{name}.conf %{name} %{name}.conf
%meson \
	-D parental_controls=disabled \
%if 0%{?sle_version} && 0%{?sle_version} < 160000
	-D systemd=false \
%endif
	%{nil}
%meson_build

%install
%meson_install
%find_lang %{name} %{?no_lang_C}

%pre -f %{name}.pre

%files
%license COPYING
%doc README.md
%{_datadir}/applications/gnome-initial-setup.desktop
%dir %{_datadir}/gnome-session
%dir %{_datadir}/gnome-session/sessions
%{_datadir}/gnome-session/sessions/gnome-initial-setup.session
%dir %{_datadir}/gnome-shell
%dir %{_datadir}/gnome-shell/modes
%{_datadir}/gnome-shell/modes/initial-setup.json
%{_datadir}/polkit-1/rules.d/20-gnome-initial-setup.rules
%{_libexecdir}/gnome-initial-setup
%{_libexecdir}/gnome-initial-setup-copy-worker
%dir %{_datadir}/dconf
%dir %{_datadir}/dconf/profile
%{_datadir}/dconf/profile/gnome-initial-setup
%dir %{_datadir}/gnome-initial-setup
%{_datadir}/gnome-initial-setup/initial-setup-dconf-defaults
%if !0%{?sle_version} || 0%{?sle_version} >= 160000
%{_userunitdir}/gnome-initial-setup-copy-worker.service
%{_userunitdir}/gnome-initial-setup-first-login.service
%{_userunitdir}/gnome-session.target.wants/gnome-initial-setup-first-login.service
%{_sysusersdir}/gnome-initial-setup.conf
%endif
%{_userunitdir}/gnome-initial-setup.service
%dir %{_userunitdir}/gnome-session@gnome-initial-setup.target.d
%{_userunitdir}/gnome-session@gnome-initial-setup.target.d/gnome-initial-setup.conf
%dir %{_userunitdir}/graphical-session-pre.target.wants
%{_userunitdir}/graphical-session-pre.target.wants/gnome-initial-setup-copy-worker.service

%files lang -f %{name}.lang

%changelog
* Mon Dec 28 2026 Ersa Compute Platform <ecp@ersa.local> - 51.1-102.gita9b52b9
- Fits narrow and low screens; built for every architecture
* Mon Dec 28 2026 Ersa Compute Platform <ecp@ersa.local> - 51.1-101.gitdda3d06
- Buttons stay in place; only the page between them scrolls
* Mon Dec 28 2026 Ersa Compute Platform <ecp@ersa.local> - 51.1-100.git244001d
- Ersa ID and Intelligence pages, and the Ersa look
