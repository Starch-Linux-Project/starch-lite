"""Select Lite repository mirrors and prepare isolated signing trust."""
from concurrent.futures import ThreadPoolExecutor
import subprocess
import time

from runtime import LOG, command


RANKED_CONFIG = 'pacman-lite-ranked.conf'


def probe_mirror(server):
    """Measure a bounded transfer, including connection setup."""
    url = server.replace('$repo', 'system').replace('$arch', 'x86_64') + '/system.db'
    start = time.monotonic()
    result = subprocess.run(
        ['curl', '--disable', '--silent', '--fail', '--location', '--proto', '=https',
         '--proto-redir', '=https', '--connect-timeout', '3', '--max-time', '8',
         '--range', '0-131071', '--max-filesize', '4194304', url],
        stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, check=False)
    elapsed = time.monotonic() - start
    # Some mirrors ignore Range. Accept a complete database too, but reject
    # HTML success pages and empty responses. Pacman handles package trust.
    if result.returncode or not result.stdout.startswith((b'\x1f\x8b', b'\x28\xb5\x2f\xfd', b'\xfd7zXZ\x00')):
        return 0
    return len(result.stdout) / elapsed


def rank_lite_mirrors(template, destination):
    lines = template.read_text().splitlines(keepends=True)
    groups = {name: [] for name in ('system', 'world', 'galaxy')}
    section = None
    for index, line in enumerate(lines):
        value = line.strip()
        if value.startswith('[') and value.endswith(']'):
            section = value[1:-1]
        elif section in groups and value.startswith('Server = '):
            groups[section].append((index, value.removeprefix('Server = ')))

    servers = list(dict.fromkeys(server for entries in groups.values() for _, server in entries))
    with ThreadPoolExecutor(max_workers=3) as pool:
        speeds = dict(zip(servers, pool.map(probe_mirror, servers)))
    with LOG.open('a') as log:
        for server, speed in speeds.items():
            result = f'{speed / 1024:.0f} KiB/s' if speed else 'probe unavailable'
            log.write(f'Artix mirror {server}: {result}\n')
    for entries in groups.values():
        # Stable sort retains configured fallback order for unavailable mirrors.
        ranked = sorted((server for _, server in entries), key=speeds.get, reverse=True)
        for (index, _), server in zip(entries, ranked):
            lines[index] = f'Server = {server}\n'
    destination.write_text(''.join(lines))


def prepare_lite_keyring(archives, state):
    # Bundle identity and checksums must already have been verified. The Artix
    # bootstrap keyring is pinned in the source tree when building the bundle.
    archive = next(p for p in archives if p.name.startswith('artix-keyring-'))
    extracted = state / 'lite-keyring-source'
    extracted.mkdir(parents=True, exist_ok=True)
    names = [f'usr/share/pacman/keyrings/artix{suffix}'
             for suffix in ('.gpg', '-trusted', '-revoked')]
    command(['bsdtar', '-xf', archive, '-C', extracted, '--', *names])
    keyring = state / 'lite-gnupg'
    keyring.mkdir(mode=0o700, exist_ok=True)
    command(['pacman-key', '--gpgdir', keyring, '--init'])
    command(['pacman-key', '--gpgdir', keyring, '--populate', 'archlinux'])
    command(['pacman-key', '--gpgdir', keyring, '--populate-from',
             extracted / 'usr/share/pacman/keyrings', '--populate', 'artix'])
    return keyring
