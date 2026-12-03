%if 0%{?fedora} < 43 || 0%{?fedora} > 45
%{error:python-proxy-tools is only supported on Fedora 43, 44 and 45}
%endif

%global pypi_name proxy_tools

Name:           python3-proxy-tools
Version:        0.1.0
Release:        1%{?dist}
Summary:        Proxy object implementation extracted from Werkzeug
License:        MIT AND BSD-3-Clause
URL:            https://github.com/jtushman/proxy_tools
Source0:        https://files.pythonhosted.org/packages/f2/cf/77d3e19b7fabd03895caca7857ef51e4c409e0ca6b37ee6e9f7daa50b642/%{pypi_name}-%{version}.tar.gz#/%{pypi_name}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  python3-devel

%description
A small proxy object implementation used by pywebview for its deprecated
module-level dialog aliases.

%prep
%autosetup -n %{pypi_name}-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files proxy_tools

%files -f %{pyproject_files}
%doc README.rst

%changelog
* Wed Dec 02 2026 Lezetho <hello@lezetho.xyz> - 0.1.0-1
- Initial Fedora 43/44/45 package for pywebview
