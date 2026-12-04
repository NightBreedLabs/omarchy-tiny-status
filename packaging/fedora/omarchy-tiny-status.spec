Name:           omarchy-tiny-status
Version:        0.1.2
Release:        1%{?dist}
Summary:        Minimal Wayland layer-shell status bar for Omarchy Tiny
License:        MIT
URL:            https://github.com/omacom/omarchy-tiny-status
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-protocols)
BuildRequires:  pkgconfig(pixman-1)
BuildRequires:  pkgconfig(freetype2)
BuildRequires:  /usr/bin/wayland-scanner

%description
A minimal Wayland status bar showing workspaces, time, and battery status
using wlr-layer-shell.

%prep
%autosetup

%build
%make_build

%install
%make_install PREFIX=%{_prefix}

%files
%license LICENSE
%doc README.md
%{_bindir}/omarchy-tiny-status
