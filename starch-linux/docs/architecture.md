# How Starch Lite fits together

Both desktops use Xfce on X11 and LightDM. The system underneath changes
when you install.

| | Live ISO | Installed system |
| --- | --- | --- |
| Kernel | Arch `linux` | `linux-zen` |
| Services | systemd | OpenRC |
| Packages | [Live list](../archiso/profile/packages.x86_64) | [Installed list](../manifests/minimal-packages.txt) |

Calamares checks the [Lite package bundle](../packages/starch-lite/) and
resolves packages before erasing the disk. Then `pacstrap` installs a fresh
system using [Artix repositories and Arch extra](../calamares/pacman-lite.conf).

To change the installed desktop, start with the [Xfce defaults](../packages/starch-lite/integration/root/).
For services and login, see [lite.py](../scripts/installer/lite.py).
The [installer sequence](../calamares/settings.conf) shows when each step runs.
