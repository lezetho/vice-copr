%if 0%{?fedora} < 43 || 0%{?fedora} > 45
%{error:python-pywebview is only supported on Fedora 43, 44 and 45}
%endif

%global pypi_name pywebview

Name:           python3-pywebview
Version:        6.2.1
Release:        1%{?dist}
Summary:        Lightweight cross-platform webview library for Python
License:        BSD-3-Clause
URL:            https://pywebview.flowrl.com/
Source0:        https://files.pythonhosted.org/packages/59/4a/05307135dafba67778669d194bd1a3822a7685ec9ee8a6d7e70856c1a551/pywebview-%{version}.tar.gz#/%{pypi_name}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  python3-devel

Requires:       python3-bottle
Requires:       python3-proxy-tools
Requires:       python3-typing-extensions
Requires:       python3-QtPy
Requires:       python3-pyqt6
Requires:       python3-pyqt6-webengine
Requires:       python3-gobject
Requires:       webkit2gtk4.1

%description
pywebview wraps a native WebKit or QtWebEngine window so Python applications
can display HTML content with a JavaScript bridge. This build carries both the
GTK and Qt backends used by Vice.

%prep
%autosetup -n %{pypi_name}-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files webview

%files -f %{pyproject_files}
%license LICENSE
%doc README.md

%changelog
* Wed Dec 02 2026 Lezetho <hello@lezetho.xyz> - 6.2.1-1
- Initial Fedora 43/44/45 package for Vice
