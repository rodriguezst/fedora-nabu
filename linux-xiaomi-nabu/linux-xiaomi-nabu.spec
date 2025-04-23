Name: linux-xiaomi-nabu
Version: 1.0
Release: 1%{?dist}
Summary: Custom Linux kernel package for Xiaomi Nabu device.

License: GPL
URL: https://example.com/
Source0: %{name}-%{version}.tar.gz

%description
Custom kernel and associated files for the Xiaomi Nabu device.

%prep
%setup -q

%build

%install
# Create destination directory and copy kernel files
mkdir -p %{buildroot}/boot
cp -r boot/* %{buildroot}/boot/

%files
/boot

%changelog
* Thu Apr 23 2025 Package converted to RPM spec for Fedora 42.
