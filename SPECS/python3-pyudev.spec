Name:           python3-pyudev
Version:        0.24.3
Release:        1%{?dist}
Summary:        Python binding for libudev
Summary(ru):    Python-привязки для libudev

License:        LGPL-2.1-or-later
URL:            https://pypi.org/project/pyudev
Source0:        https://files.pythonhosted.org/packages/c4/5c/6cc034da13830e3da123ccf9a30910bc868fa16670362f004e4b788d0df1/pyudev-0.24.3.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  python3-setuptools
BuildRequires:  python3-xml
BuildRequires:  systemd-devel

Requires:       python3
Requires:       python3-six
Requires:       systemd

%if 0%{?with_check}
BuildRequires:  curl-devel
BuildRequires:  python3-atomicwrites
BuildRequires:  python3-attrs
BuildRequires:  python3-docutils
BuildRequires:  python3-hypothesis
BuildRequires:  python3-mock
BuildRequires:  python3-more-itertools
BuildRequires:  python3-pluggy
BuildRequires:  python3-py
BuildRequires:  python3-pytest
BuildRequires:  python3-six
%endif

%description
pyudev is a LGPL licensed, pure Python binding for libudev, the device and
hardware management and information library for Linux. It supports most
libudev functionality: device enumeration, querying properties and attributes,
and device monitoring (including asynchronous monitoring with threads or via
event loops of various frameworks).

%description -l ru
pyudev — лицензируемые по LGPL Python-привязки (на чистом Python) для libudev —
библиотеки управления устройствами и получения информации об аппаратном
обеспечении в Linux. Поддерживается большая часть функциональности libudev:
перечисление устройств, запрос свойств и атрибутов, а также мониторинг событий
устройств (в том числе асинхронный).

%prep
%autosetup -p1 -n pyudev-%{version}

%build
%py3_build

%install
%py3_install

%check
%pytest

%files
%license COPYING
%doc README.rst
%{python3_sitelib}/*

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 0.24.3-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
