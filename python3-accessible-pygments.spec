Summary:	A collection of accessible pygments styles
Summary(pl.UTF-8):	Zestaw dostępnych stylów pygments
Name:		python3-accessible-pygments
Version:	0.0.5
Release:	1
License:	BSD
Group:		Libraries/Python
#Source0Download: https://pypi.org/simple/accessible-pygments/
Source0:	https://files.pythonhosted.org/packages/source/a/accessible-pygments/accessible_pygments-%{version}.tar.gz
# Source0-md5:	3b3ce27e8340fad9f60cb3a633265566
URL:		https://pypi.org/project/accessible-pygments/
BuildRequires:	python3-build
BuildRequires:	python3-hatchling
BuildRequires:	python3-installer
BuildRequires:	python3-modules >= 1:3.9
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 2.044
Requires:	python3-modules >= 1:3.9
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
This package includes a collection of accessible themes for pygments
(<https://pygments.org/>) based on multiple open-source syntax
highlighting themes.

%description -l pl.UTF-8
Ten pakiet zawiera zbiór dostępnych motywów dla szkieletu pygments
(<https://pygments.org/>), opartych na różnych motywach podświetlania
składni, mających otwarte źródła.

%prep
%setup -q -n accessible_pygments-%{version}

%build
%py3_build_pyproject

%install
rm -rf $RPM_BUILD_ROOT

%py3_install_pyproject

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc CHANGELOG.md LICENSE README.md
%{py3_sitescriptdir}/a11y_pygments
%{py3_sitescriptdir}/accessible_pygments-%{version}.dist-info
