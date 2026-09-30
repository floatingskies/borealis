# Template for biglinux/bigbashview (Bash+HTML desktop webview).
#
# Verified against the installed BigLinux package (bigbashview
# 3.8.1_2026_02_02_01_05-3) and its repo DB entry. Real deps:
#   pyside6 python-six webkit2gtk-4.1 qt6-webengine ttf-lato
#   python-setproctitle bbv-webpy bbv-framework
# bbv-webpy/bbv-framework are packaged separately here (see those specs).
# Real files: /usr/bin/{bbv,bigbashview,bigbashview-orca}, /usr/lib/bbv/,
# /usr/share/bigbashview/ (bcc css + locale), .desktop + icons.
Name:           bigbashview
Version:        0.0.0
Release:        1%{?dist}
Summary:        Run Bash+HTML in a desktop webview (BigLinux UI engine)

License:        GPL-3.0-or-later
URL:            https://github.com/biglinux/bigbashview
# The release tarball has the layout upstream ships in-repo; %setup strips it.
Source0:        %{url}/archive/refs/heads/main.tar.gz
BuildArch:      noarch

Requires:       python3-six
Requires:       python3-setproctitle
Requires:       qt6-qtwebengine
Requires:       python3-pyside6
Requires:       webkit2gtk4.1
Requires:       google-lato-fonts
Requires:       bbv-webpy
Requires:       bbv-framework
Requires:       hicolor-icon-theme

%description
BigBashView renders the output of Bash scripts as HTML in a desktop WebView
(Qt6 WebEngine or WebKitGtk backend), turning shell scripts into GUI
applications. It is the interface engine used by most BigLinux tools such as
the Big Store, the Big Control Center panels and the driver manager.

%prep
%setup -q -c

%install
# Repo layout is already FHS-shaped; copy it into the buildroot.
cp -a %{_builddir}/*/bigbashview/usr/. %{buildroot}%{_prefix}/

%files
%{_bindir}/bbv
%{_bindir}/bigbashview
%{_bindir}/bigbashview-orca
%{_prefix}/lib/bbv/
%{_datadir}/bigbashview/
%{_datadir}/applications/*.desktop
%{_datadir}/icons/hicolor/*/apps/*.svg
