%if 0%{?fedora} < 43 || 0%{?fedora} > 45
%{error:vice-clipper is only supported on Fedora 43, 44 and 45}
%endif

Name:           vice-clipper
Version:        2.21.2
Release:        1%{?dist}
Summary:        Instant replay game clip recorder for Linux
License:        GPL-3.0-or-later
URL:            https://github.com/splitshotz/Vice
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  desktop-file-utils
BuildRequires:  python3-devel

Requires:       ffmpeg
Requires:       gpu-screen-recorder
Requires:       python3-aiohttp
Requires:       python3-click
Requires:       python3-evdev
Requires:       python3-psutil
Requires:       python3-pywebview
Requires:       python3-QtPy
Requires:       python3-pyqt6
Requires:       python3-pyqt6-webengine
Requires:       python3-gobject
Requires:       webkit2gtk4.1
Requires:       gstreamer1-plugins-base
Requires:       gstreamer1-plugins-good
Requires:       wl-clipboard
Requires:       xclip
Requires:       xdotool
Requires:       xprop
Requires:       wmctrl
Requires:       xdg-utils

Recommends:     wf-recorder
Recommends:     gtk-layer-shell

%description
Vice is a Medal.tv-style game clip recorder for Wayland and X11. It keeps a
rolling instant replay buffer, saves clips with a hotkey, and shares them as
links that play in Discord.

%prep
%autosetup -n Vice-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files vice
install -Dpm 0644 vice.desktop %{buildroot}%{_datadir}/applications/vice.desktop
install -Dpm 0644 assets/vice.svg %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/vice.svg
install -Dpm 0644 packaging/vice.rules %{buildroot}%{_prefix}/lib/udev/rules.d/70-vice-input.rules
install -Dpm 0644 packaging/vice.service %{buildroot}%{_prefix}/lib/systemd/user/vice.service

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/vice.desktop

%post
cat <<'EOF'
========
To start Vice (and enable it by default), run:

systemctl --user enable --now vice.service
EOF

%files -f %{pyproject_files}
%license LICENSE
%license vice/fonts/LICENSE.txt
%doc README.md
%{_bindir}/vice
%{_bindir}/vice-app
%{_datadir}/applications/vice.desktop
%{_datadir}/icons/hicolor/scalable/apps/vice.svg
%{_prefix}/lib/udev/rules.d/70-vice-input.rules
%{_prefix}/lib/systemd/user/vice.service

%changelog
* Mon Dec 14 2026 Lezetho <hello@lezetho.xyz> - 2.21.2-1
- Update to 2.21.2

* Mon Dec 14 2026 Lezetho <hello@lezetho.xyz> - 2.21.1-1
- Update to 2.21.1

* Sun Dec 13 2026 Lezetho <hello@lezetho.xyz> - 2.20.0-1
- Update to 2.20.0

* Sat Dec 05 2026 Lezetho <hello@lezetho.xyz> - 2.19.1-1
- Update to 2.19.1

* Wed Dec 02 2026 Lezetho <hello@lezetho.xyz> - 2.19.0-1
- Initial Fedora 43/44/45 package
