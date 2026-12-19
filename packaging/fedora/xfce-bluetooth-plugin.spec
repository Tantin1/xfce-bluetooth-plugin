# Paquete de Fedora (y derivadas con dnf).
#
# Sirve igual para armarlo a mano desde una versión publicada y para el
# flujo de GitHub, que deja en SOURCES un comprimido con el mismo nombre del
# código de ese envío y cambia la línea Version. Ver DESARROLLO.md.

Name:           xfce-bluetooth-plugin
Version:        0.1.0
Release:        1%{?dist}
Summary:        Bluetooth manager plugin for the Xfce panel

License:        GPL-2.0-or-later
URL:            https://github.com/Tantin1/xfce-bluetooth-plugin
Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz

BuildRequires:  gcc
BuildRequires:  meson
BuildRequires:  ninja-build
BuildRequires:  gettext
BuildRequires:  pkgconfig(gtk+-3.0) >= 3.24
BuildRequires:  pkgconfig(gio-2.0) >= 2.56
BuildRequires:  pkgconfig(libxfce4panel-2.0) >= 4.18
BuildRequires:  pkgconfig(libnotify) >= 0.7

Requires:       xfce4-panel
Requires:       bluez
# El servicio de transferencia de archivos: recomendado, nunca obligatorio.
Recommends:     bluez-obexd

%description
Manage Bluetooth from the Xfce panel: turn adapters on and off, pair,
connect and disconnect devices, rename them, mark them as trusted or
blocked, and send and receive files.

File transfer needs the bluez-obexd package, which is recommended but
not required. Works on X11 and Wayland.

%prep
%autosetup -n %{name}-%{version}

%build
# La carpeta de complementos del panel en Fedora es la de 64 bits
# (/usr/lib64/...). Se indica a mano: la detección de meson.build mira si
# la carpeta existe en la máquina que compila.
%meson -Dplugin_dir=%{_libdir}/xfce4/panel/plugins
%meson_build

%install
%meson_install
%find_lang %{name}

%files -f %{name}.lang
%license LICENSE
%doc README.md README.es.md
%{_libdir}/xfce4/panel/plugins/libxfce-bluetooth-plugin.so
%{_datadir}/xfce4/panel/plugins/xfce-bluetooth-plugin.desktop

%changelog
* Sat Dec 19 2026 Tantin1 <juanperez33840@gmail.com> - 0.1.0-1
- Primer paquete para Fedora.
