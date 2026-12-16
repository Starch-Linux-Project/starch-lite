# Starch Lite

The dedicated installer installs Starch Lite directly. The installed system uses Xfce on X11, LightDM, Linux Zen, OpenRC, and elogind.

Packages come from Artix `system`, `world`, and `galaxy`, then Arch `extra`;
Arch `core` is disabled. Update with `sudo pacman -Syu`.

Lite retains Limine, ext4, NetworkManager, PipeWire/WirePlumber, nftables,
and zram. Its integration package supplies the boot banner, zram service,
low-memory settings and Xfce defaults. Thunar is the file manager; compositing and session
restoration are off by default. Standard user folders are created at login.
A recovery text login is available with **Ctrl+Alt+F2**.

The live ISO uses Xfce and LightDM with systemd and the Arch `linux` kernel.
It enables compressed swap in RAM using zram. Swap capacity is half of
usable RAM, up to 4 GiB. Memory is allocated as pages are swapped out.
Starch's Lite configuration package is bundled with the ISO and has no
dedicated binary update repository.

## Audio and sessions

Artix owns audio supervision through `pipewire-openrc`, `pipewire-pulse-openrc`,
`wireplumber-openrc` and `dbus-openrc`. User D-Bus starts in the OpenRC user
`boot` runlevel; PipeWire, PipeWire-Pulse and WirePlumber start in `default`.
The installer seeds these runlevels in `/etc/skel` before creating the account.
They are user services, not system PipeWire daemons.

Upstream Artix PAM (`pambase`, LightDM and OpenRC) supplies `pam_elogind` and
`pam_openrc`: elogind provides session/runtime setup and OpenRC manages user
services across logins. Starch does not rewrite PAM or maintain an audio
supervisor. Audio service updates arrive through normal Artix package updates.

New images require `starch-lite 0.2.2-21` and bundle format 3. Old ISO images
and installed systems do not change when source is rebuilt. See
[existing-installation migration, rollback and VM checks](starch-lite-audio-migration.md).
Fresh-VM login, recovery and logout checks remain required before release.

### Removable storage on installed systems

LightDM runs `/etc/lightdm/starch-xsession` after PAM opens the login.
It starts `dbus-run-session` around Artix's Xsession and the native
`startxfce4` command. The Artix 80-dbus hook keeps the supplied address.
This puts D-Bus activation of the GVfs UDisks2 monitor inside the graphical
login even when a TTY login already started the OpenRC user bus.

On a fresh VM, use Thunar first without restarting any processes. Test a
known-good writable USB volume and the virtual installer disc separately.
Open files, write and reopen a test file on the USB volume, unmount and
eject or safely remove each device where supported. Repeat after logout
and login with the same user's TTY left open. Check playback, microphone,
Bluetooth audio and desktop volume controls across both logins.

For authorization failures, compare the monitor and Thunar PIDs with
`loginctl session-status` for the active local X11 session. In an Xfce
terminal, use the following for each PID, replacing PID with its number.
Both should resolve to the same elogind session.

```sh
gdbus call --system --dest org.freedesktop.login1 \
  --object-path /org/freedesktop/login1 \
  --method org.freedesktop.login1.Manager.GetSessionByPID PID
```

For a filesystem error, record `lsblk -f`, `udisksctl info -b /dev/sr0`
and `findmnt -S /dev/sr0`. With the same disc inserted, compare
`gio mount -d /dev/sr0` and `udisksctl mount -b /dev/sr0` as the desktop
user. Unmount after each success and verify no mount remains before each
attempt. Record successful filesystem types and options with
`findmnt -S /dev/sr0 -o TARGET,FSTYPE,OPTIONS`. Capture the full error,
kernel messages and UDisks logs from syslog-ng immediately after failure.
Check for media read errors, rejected options or a named missing module
before changing filesystem support. A successful direct mount alone
does not verify the graphical path.

## Desktop defaults

On the live desktop and in new accounts, the left Super (Windows) key opens
Whisker Menu. Super+E opens Thunar and Super+P opens display settings.
The defaults leave App Finder, Orca, xkill and mail shortcuts unassigned.
Existing accounts keep their keyboard settings.

New Lite accounts use Noto Sans Mono, Elementary icons, and the Colloid Dark
Everforest theme for GTK and Xfwm4. Xfce Appearance also selects matching window
decorations when changing themes. Fastfetch reports Pacman packages and the
combined system and user Flatpak application count.

During installation, preflight compares HTTPS download speeds from three Artix
mirrors using a sample of the system repository database. The installer records
the measurements in `/var/log/starch-installer.log` and writes the resulting
mirror order to the installed system's `/etc/pacman.conf`. Unresponsive mirrors
remain available as fallbacks. If all probes fail, pacman uses the shipped order.
