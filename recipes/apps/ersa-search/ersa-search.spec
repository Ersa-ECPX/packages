# Pinned source: the build script exports exactly this commit with `git archive`.
%global commit      07ab63b68ad134f0d091050c62e4c530183d438e
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global debug_package %{nil}
%global extensions  %{_datadir}/gnome-shell/extensions

Name:           ersa-search
Version:        0.1.0
Release:        4.git%{shortcommit}%{?dist}
Summary:        Ersa Search, Ersa Intelligence and the Ersa desktop for GNOME Shell

License:        GPL-3.0-or-later
# x86 only for now.
ExclusiveArch:  x86_64
URL:            https://github.com/Ersa-ECPX/ersa-search
Source0:        %{url}/archive/%{commit}/%{name}-%{commit}.tar.gz

# Crates come from crates.io during the build, at the versions in Cargo.lock.
BuildRequires:  cargo >= 1.85
BuildRequires:  rust >= 1.85
BuildRequires:  gcc
BuildRequires:  pkgconfig(gtk4)
BuildRequires:  pkgconfig(libadwaita-1) >= 1.5
BuildRequires:  pkgconfig(gio-unix-2.0)
# glib-compile-schemas
BuildRequires:  glib2-devel

Requires:       curl
Requires:       gzip
Requires:       gnome-shell
# The "llama" command that runs the local model. The model itself is downloaded at setup.
Requires:       llamacpp
Requires:       python3
# The login screen's settings are compiled where the package is installed.
Requires(post): dconf
# pw-record and pw-play, for voice
Requires:       pipewire-tools
Requires:       speech-dispatcher
Requires:       speech-dispatcher-module-espeak
# Online Accounts task lists and keyboard selection
Requires:       python3-gobject
Requires:       typelib-1_0-ECal-2_0
Requires:       typelib-1_0-EDataServer-1_2
Requires:       typelib-1_0-ICalGLib-4_0

%description
A search bar and launcher, the Ersa bar, dock, panels, widgets and lock screen as
GNOME Shell extensions, and Ersa Intelligence, a D-Bus service that answers with a
model on this computer or, if chosen, with the person's ChatGPT plan. No model is
included: the local one is downloaded when Intelligence is set up.

%prep
%autosetup -n %{name}-%{commit}

%build
cargo build --release --locked

%install
install -Dm755 target/release/ersa-search %{buildroot}%{_bindir}/ersa-search

search=%{buildroot}%{extensions}/search@ersa.dev
install -d $search/icons $search/schemas
install -m644 integrations/gnome/metadata.json integrations/gnome/*.js integrations/gnome/stylesheet.css $search/
install -m644 integrations/gnome/widget-tasks.py $search/
install -m644 integrations/gnome/icons/*.svg $search/icons/
install -m644 integrations/gnome/schemas/*.gschema.xml $search/schemas/
glib-compile-schemas $search/schemas

lock=%{buildroot}%{extensions}/lock@ersa.dev
install -d $lock/icons
install -m644 integrations/gnome-lock/* $lock/
for name in music-note skip-back play pause skip-forward arrow; do
    install -m644 integrations/gnome/widget-tasks.py $search/
install -m644 integrations/gnome/icons/ersa-$name-symbolic.svg $lock/icons/
done

# The login screen. Its dconf profile may already belong to someone else, so
# %%post sees to that instead of the package.
DESTDIR=%{buildroot} sh scripts/install-gdm.sh
rm %{buildroot}%{_sysconfdir}/dconf/profile/gdm
printf "\n[org/gnome/desktop/background]\npicture-uri='file:///usr/share/backgrounds/ersa/ersa-dark.png'\npicture-uri-dark='file:///usr/share/backgrounds/ersa/ersa-dark.png'\n" \
    >> %{buildroot}%{_sysconfdir}/dconf/db/gdm.d/50-ersa

install -d %{buildroot}%{_datadir}/icons
cp -r data/icon-theme/Ersa data/icon-theme/Ersa-Line %{buildroot}%{_datadir}/icons/

share=%{buildroot}%{_datadir}/ersa-search
install -d $share/scripts $share/data/systemd
install -m755 scripts/setup-intelligence.sh scripts/setup-piper.sh $share/scripts/
install -m644 scripts/piper-service.py scripts/ersa-speech.py scripts/setup-accessibility.py $share/scripts/
printf '#!/bin/sh\nexec python3 %{_datadir}/ersa-search/scripts/setup-accessibility.py\n' > %{buildroot}%{_bindir}/ersa-setup-accessibility
chmod 755 %{buildroot}%{_bindir}/ersa-setup-accessibility
install -m644 data/systemd/ersa-piper.* $share/data/systemd/

# Deck shows the settings page, so the standalone settings app gets no launcher.
install -Dm644 data/intelligence.page.json %{buildroot}%{_datadir}/foundation/pages.d/intelligence.json
install -d %{buildroot}%{_datadir}/dbus-1/services %{buildroot}%{_datadir}/applications %{buildroot}%{_sysconfdir}/xdg/autostart
sed 's|^Exec=ersa-search|Exec=%{_bindir}/ersa-search|' data/org.ersa.Intelligence1.service \
    > %{buildroot}%{_datadir}/dbus-1/services/org.ersa.Intelligence1.service
install -m644 data/dev.ersa.search.desktop %{buildroot}%{_datadir}/applications/
sed 's/^Exec=.*/& --background/' data/dev.ersa.search.desktop \
    > %{buildroot}%{_sysconfdir}/xdg/autostart/dev.ersa.search.desktop

%check
cargo test --release --locked

%post
profile=%{_sysconfdir}/dconf/profile/gdm
if [ ! -f $profile ]; then
    mkdir -p %{_sysconfdir}/dconf/profile
    printf '# Written by Ersa\nuser-db:user\nsystem-db:gdm\nfile-db:%{_datadir}/gdm/greeter-dconf-defaults\n' > $profile
elif ! grep -q '^system-db:gdm$' $profile; then
    sed -i '/^user-db:/a system-db:gdm' $profile
fi
dconf update || :

%postun
[ $1 -gt 0 ] || dconf update || :

%files
%doc README.md
%{_bindir}/ersa-search
%{_bindir}/ersa-setup-accessibility
%{extensions}/search@ersa.dev/
%{extensions}/lock@ersa.dev/
%{extensions}/gdm@ersa.dev/
%dir %{_sysconfdir}/dconf/db/gdm.d
%config %{_sysconfdir}/dconf/db/gdm.d/50-ersa
%{_datadir}/icons/Ersa/
%{_datadir}/icons/Ersa-Line/
%{_datadir}/ersa-search/
%dir %{_datadir}/foundation
%dir %{_datadir}/foundation/pages.d
%{_datadir}/foundation/pages.d/intelligence.json
%{_datadir}/dbus-1/services/org.ersa.Intelligence1.service
%{_datadir}/applications/dev.ersa.search.desktop
%{_sysconfdir}/xdg/autostart/dev.ersa.search.desktop

%changelog
* Wed Dec 30 2026 Ersa Compute Platform <ecp@ersa.local> - 0.1.0-4.git07ab63b
- Set up the optional Ersa accessibility voice at first sign-in
* Wed Dec 30 2026 Ersa Compute Platform <ecp@ersa.local> - 0.1.0-3.gite9e98d9
- Add hands-free chat with a live microphone meter
- Provide an optional Piper voice for Speech Dispatcher with ersa-setup-accessibility
* Wed Dec 30 2026 Ersa Compute Platform <ecp@ersa.local> - 0.1.0-2.git47c2c35
- Add live desktop widgets and multilingual TinyASR voice input
- Include the Online Accounts task helper and its runtime dependencies
* Mon Dec 28 2026 Ersa Compute Platform <ecp@ersa.local> - 0.1.0-1.gitf16c690
- Hide Ersa Intelligence features while it is turned off
* Mon Dec 28 2026 Ersa Compute Platform <ecp@ersa.local> - 0.1.0-1.git996f8a7
- Calendar panel stays above the bar
* Mon Dec 28 2026 Ersa Compute Platform <ecp@ersa.local> - 0.1.0-1.git9018bc3
- The month itself in the widget gallery
* Mon Dec 28 2026 Ersa Compute Platform <ecp@ersa.local> - 0.1.0-1.git5b9ada1
- Whole-card notification stacks, the month beside them, and the model chosen at setup
* Sun Dec 27 2026 Ersa Compute Platform <ecp@ersa.local> - 0.1.0-1.git5cf4c58
- Initial RPM
