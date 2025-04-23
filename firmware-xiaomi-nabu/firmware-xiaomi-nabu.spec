Name: firmware-xiaomi-nabu
Version: 1.0
Release: 1%{?dist}
Summary: Custom firmware package for Xiaomi Nabu device.

License: GPL
URL: https://example.com/
Source0: %{name}-%{version}.tar.gz

%description
Custom firmware for the Xiaomi Nabu device.

%prep
%setup -q

%build

%install
# Create destination directory and copy firmware files
mkdir -p %{buildroot}/usr/lib/firmware
cp -r usr/lib/firmware/* %{buildroot}/usr/lib/firmware/

%files
/usr/lib/firmware

%changelog
* Thu Apr 23 2025 Package converted to RPM spec for Fedora 42.
