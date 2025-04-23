Name: alsa-xiaomi-nabu
Version: 1.0
Release: 1%{?dist}
Summary: Custom ALSA package for Xiaomi Nabu device.

License: GPL
URL: https://example.com/
Source0: %{name}-%{version}.tar.gz

%description
Custom ALSA configuration for the Xiaomi Nabu device.

%prep
%setup -q

%build

%install
install -D -m 644 usr/share/alsa/ucm2/Xiaomi/nabu/HiFi.conf %{buildroot}/usr/share/alsa/ucm2/Xiaomi/nabu/HiFi.conf

%files
/usr/share/alsa/ucm2/Xiaomi/nabu/HiFi.conf

%changelog
* Thu Apr 23 2025 Package converted to RPM spec for Fedora 42.
