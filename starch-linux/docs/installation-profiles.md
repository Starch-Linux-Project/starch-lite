# Install Starch Lite

**Back up your files. The installer erases the entire disk you select.**
Use an x86_64 PC with UEFI or legacy BIOS. Check the
[supported features](decisions.md) first, especially if you use dual boot
or Secure Boot.

1. Boot the live ISO, connect to the internet and open **Install Starch Lite**.
2. Use a [connected keyboard](virtual-keyboard.md) to enter your account details.
3. Check the disk in Summary before you confirm. Stay online until installation finishes.
4. Remove the installation media when you restart, then sign in to Xfce.

## When the installer downloads packages

With more than 2 GiB of RAM, the installer downloads system packages before
erasing the disk. A failed download or a full cache stops the installation
while the disk is still intact.

**With 2 GiB or less, the installer erases the disk first.** It needs space
on the new filesystem for downloads. A dropped connection can leave the
computer unable to boot. Look for the warning on the Welcome page.

## Additional Software

Leave both fields blank to skip this step. Otherwise, enter pacman package
names and Flathub app IDs in their own fields. Separate entries with spaces,
commas or newlines. AUR packages aren't supported.

The installer checks the base system before installing extras.
**Skip remaining optional installs** lets the current transaction finish.
If an app fails, the installed system stays in place. Select **Continue**
after reviewing the results. Logs are in `/var/log/starch-installer/`.

## After installation

The [installed desktop](starch-lite.md) uses OpenRC and Linux Zen.
Open [Linux Update Utility](linux-update-utility.md) from the Xfce panel.
A newer ISO won't change your existing installation.
