# Build a Starch Lite ISO

Use an Arch Linux machine with internet access and at least 20 GiB free.
Install Archiso, Arch install scripts, Python and standard Arch build tools.
A regular user build needs subordinate UID and GID mappings.

From the repository root, create `luu-input/` **beside** `starch-linux/`.
Put one Linux Update Utility `.AppImage` and one `.svg` icon there.
These files are supplied separately. The build rejects symlinks.

Run all three checks from the repository root. Fix any errors before building.

```sh
./starch-linux/build.sh --check
./starch-linux/scripts/build/calamares.sh --check
./starch-linux/scripts/build/starch-lite.sh --check
```

Build the installer, Lite packages and ISO together.

```sh
./starch-linux/build.sh --build
```

Find the ISO, checksums and reports in `starch-out/run-*/`. The matching
log is in `starch-linux/build/logs/`. [Test the ISO](testing.md) before
[sharing it](licensing.md).
