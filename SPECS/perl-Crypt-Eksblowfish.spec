Name:           perl-Crypt-Eksblowfish
Version:        0.009
Release:        1%{?dist}
Summary:        Eksblowfish block cipher
Summary(ru):    Блочный шифр Eksblowfish

License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/Crypt-Eksblowfish
Source0:        https://cpan.metacpan.org/authors/id/Z/ZE/ZEFRAM/Crypt-Eksblowfish-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl-devel
BuildRequires:  perl(Class::Mix) >= 0.001
BuildRequires:  perl(ExtUtils::CBuilder) >= 0.15
BuildRequires:  perl(MIME::Base64) >= 2.21
BuildRequires:  perl(Module::Build)
BuildRequires:  perl(Test::More)

Requires:       perl(Class::Mix) >= 0.001
Requires:       perl(MIME::Base64) >= 2.21
Requires:       perl(XSLoader)

%{?perl_default_filter}

%description
An object of this type encapsulates a keyed instance of the Eksblowfish block
cipher, ready to encrypt and decrypt.

%description -l ru
Объект этого модуля инкапсулирует экземпляр блочного шифра Eksblowfish с ключом,
готовый к шифрованию и расшифрованию.

%prep
%autosetup -n Crypt-Eksblowfish-%{version}

%build
%{__perl} Build.PL --installdirs=vendor --optimize="%{optflags}"
./Build

%install
./Build install --destdir=%{buildroot} --create_packlist=0

find %{buildroot} -type f -name .packlist -delete
find %{buildroot} -type f -name '*.bs' -size 0 -delete

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

%check
./Build test

%files -f %{name}.files
%doc Changes README

%changelog
* Tue Jan 20 2026 NiceOS Team <niceos@ncsgp.ru> - 0.009-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
