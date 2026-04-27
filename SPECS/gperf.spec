Name:           gperf
Version:        3.3
Release:        1%{?dist}
Summary:        A perfect hash function generator
Summary(ru):    Генератор совершенной хеш-функции
License:        GPL-3.0-or-later
URL:            https://www.gnu.org/software/gperf
Source0:        http://ftp.gnu.org/gnu/gperf/%{name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

%description
gperf is a perfect hash function generator for sets of strings. It produces
static hash tables and lookup functions that provide fast string key searches,
and is often used in projects written in C and C++.

%description -l ru
gperf — это генератор совершенных хеш-функций для наборов строк. Он используется
для создания статических хеш-таблиц, обеспечивающих быстрый поиск строковых
ключей. Программа полезна при разработке на C и C++ и может ускорять программы,
требующие частого поиска по строкам.

%prep
%setup -q -n %{name}-%{version}

%build
%configure \
    --docdir=%{_docdir}/%{name}-%{version}

%make_build

%install
%make_install
install -v -m 0644 doc/gperf.{dvi,ps,pdf} %{buildroot}%{_docdir}/%{name}-%{version}
pushd %{buildroot}%{_datadir}/info
for FILENAME in *; do
  install-info $FILENAME %{name}-%{version} 2>/dev/null
done
popd

%check
make %{?_smp_mflags} check

%files
%defattr(-,root,root)
%{_bindir}/*
%{_mandir}/man1/*
%{_datadir}/info/*
%{_docdir}/%{name}-%{version}/*

%changelog
* Wed Jan 07 2026 NiceOS Team <niceos@ncsgp.ru> - 3.3-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
