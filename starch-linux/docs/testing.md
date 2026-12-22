# Test Starch Lite

Run the unit tests from the source directory.

```sh
cd starch-linux
python3 -m unittest discover -s tests/unit -v
```

## Try the ISO in a virtual machine

1. In the [build output](building.md) directory, run `sha256sum -c SHA256SUMS`.
2. Give the VM 4 GiB of RAM, networking and a blank virtual disk.
   **Keep host disks disconnected. The installer erases the selected disk.**
3. Boot the ISO, open **Install Starch Lite** and complete the installation.
4. Eject the ISO and reboot. Sign in through LightDM. Run `uname -r` to
   check for Zen and `rc-status` to check OpenRC services.
5. Try networking, audio and the volume controls. Sign out and back in,
   then check audio again.

Use a fresh disk for each boot mode, UEFI and legacy BIOS. To test
[low-memory mode](installation-profiles.md), repeat with 2 GiB of RAM.
