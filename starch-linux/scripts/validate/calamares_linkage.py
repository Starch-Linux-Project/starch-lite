"""Check the live image's KPMcore ABI without loading installer binaries."""
import os
import re
import subprocess


def check_kpmcore(root, partition):
    lib = root / 'usr/lib'
    for binary in (lib / 'libcalamares.so', partition):
        dynamic = subprocess.check_output(
            ['readelf', '-dW', binary], text=True, env={**os.environ, 'LC_ALL': 'C'})
        needed = re.findall(r'\(NEEDED\).*?\[(libkpmcore\.so\.\d+)\]', dynamic)
        if not needed:
            raise RuntimeError(f'Cannot determine KPMcore dependency of {binary.name}')
        for name in needed:
            path = lib / name
            if not path.is_file() or not path.resolve().is_relative_to(lib.resolve()):
                raise RuntimeError(
                    f'{binary.name} requires {name}, missing from the live image. '
                    'Run scripts/build/calamares.sh --build and rebuild the ISO.')
