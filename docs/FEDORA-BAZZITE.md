# omarchy-tiny-status on Fedora and Bazzite

- **Fedora RPM**: Install `gcc`, `make`, `wayland-devel`, `wayland-protocols-devel`, `pixman-devel`, `freetype-devel`, `rpm-build`, then build with `rpmbuild -bb packaging/fedora/omarchy-tiny-status.spec`.
- **Bazzite User-Local**: Build inside your Fedora Distrobox (`make`) and install to `~/.local/bin/omarchy-tiny-status` (`make install DESTDIR="" PREFIX="$HOME/.local"`).
