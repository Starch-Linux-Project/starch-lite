"""Check the initial desktop files before the first graphical login."""
from xml.etree import ElementTree


def validate_desktop_defaults(root, home):
    theme = 'Colloid-Dark-Everforest'
    for relative in ('gtk-3.0/gtk.css', 'gtk-4.0/gtk.css', 'xfwm4/themerc'):
        path = root / 'usr/share/themes' / theme / relative
        if not path.is_file():
            raise RuntimeError(f'Missing desktop theme asset: {path}')
    for name in ('elementary', 'hicolor'):
        if not (root / 'usr/share/icons' / name / 'index.theme').is_file():
            raise RuntimeError(f'Missing icon theme: {name}')
    channels = '.config/xfce4/xfconf/xfce-perchannel-xml'
    for channel, values in {
        'xfce4-keyboard-shortcuts': {'commands/custom/override': 'true',
                                    'commands/custom/Super_L': 'xfce4-popup-whiskermenu'},
        'xsettings': {'Net/ThemeName': theme, 'Net/IconThemeName': 'elementary',
                      'Gtk/FontName': 'Noto Sans Mono 10', 'Xfce/SyncThemes': 'true'},
        'xfwm4': {'general/theme': theme, 'general/title_font': 'Noto Sans Mono Bold 10'},
    }.items():
        for directory in (root / 'etc/skel', home):
            xml = ElementTree.parse(directory / channels / f'{channel}.xml')
            for key, value in values.items():
                query = '/'.join(f"property[@name='{part}']" for part in key.split('/'))
                prop = xml.find(query)
                if prop is None or prop.get('value') != value:
                    raise RuntimeError(f'Incorrect {channel}/{key} in {directory}')
