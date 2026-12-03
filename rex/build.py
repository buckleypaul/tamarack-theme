import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
PALETTE = os.path.join(HERE, os.pardir, 'palette.json')

# ANSI slot -> code, in the palette order Rex reads
SLOTS = ['black', 'red', 'green', 'yellow', 'blue', 'magenta', 'cyan', 'white']

# ---------- chrome ----------
# base=background · text=foreground · @hero=cursor · creek=selection
#
# Rex has no theme format of its own to write. Its importer (Settings > Theme >
# Import, or the client.theme.import action) reads a Ghostty theme or an iTerm
# color file, and a custom theme keeps exactly six colors beyond the sixteen ANSI
# slots: background, foreground, cursor, cursor text, selection background and
# selection foreground. These files are Ghostty syntax restricted to those keys.
# Rex draws its tabs, borders and pane chrome from the theme itself ("Tint with
# Theme"), so the split keys the Ghostty port sets have nowhere to land and are
# left out rather than handed to an importer that would drop them.
#
# '@hero' is not a palette token: it stands for whichever accent the season leads
# with — fern for Spring, ember for Summer and Fall, juniper for Winter — so the
# cursor always carries the season's own color rather than a fixed one.
#
# The selection matches the Ghostty port exactly: no alpha on the selection
# background, so the creek wash is pre-composited over base at 0.30 — a terminal
# selection has to read across a whole block at a glance. Everything else is a
# flat token.
CHROME = [
    ('background',           'base'),
    ('foreground',           'text'),
    ('cursor-color',         '@hero'),
    ('cursor-text',          'base'),
    ('selection-background', ('creek', 'base', 0.30)),
    ('selection-foreground', 'text'),
]


def blend(fg, bg, alpha):
    """Composite fg over bg at the given alpha, both #rrggbb."""
    def parts(h):
        h = h.lstrip('#')
        return [int(h[i:i + 2], 16) for i in (0, 2, 4)]
    f, b = parts(fg), parts(bg)
    return '#' + ''.join(f'{round(x * alpha + y * (1 - alpha)):02X}' for x, y in zip(f, b))


def resolve(value, hexes):
    if isinstance(value, tuple):
        fg, bg, alpha = value
        return blend(hexes[fg], hexes[bg], alpha)
    return hexes[value]


def build(flavor):
    hexes = {n: c['hex'] for n, c in flavor['colors'].items()}
    hexes['@hero'] = hexes[flavor['hero']]
    ansi = flavor['ansiColors']
    mode = 'dark' if flavor.get('dark') else 'light'

    lines = [
        f"# Tamarack {flavor['name']} — {mode}",
        f"# {flavor['emoji']} https://github.com/buckleypaul/tamarack-theme",
        '',
    ]
    # Values are written as bare rrggbb, without the '#'. Rex's importer treats
    # '#' as the start of a comment anywhere on a line, so '#rrggbb' reads as an
    # empty value and the import fails on every color. Ghostty accepts both forms.
    bare = lambda h: h.lstrip('#').lower()
    codes = {}
    for slot in SLOTS:
        for variant in ('normal', 'bright'):
            entry = ansi[slot][variant]
            codes[entry['code']] = bare(entry['hex'])
    for code in range(16):
        lines.append(f'palette = {code}={codes[code]}')
    lines.append('')
    for key, value in CHROME:
        lines.append(f'{key} = {bare(resolve(value, hexes))}')
    return '\n'.join(lines) + '\n'


def main():
    with open(PALETTE) as fh:
        palette = json.load(fh)

    for key, flavor in sorted(palette.items(), key=lambda kv: kv[1]['order']):
        path = os.path.join(HERE, f'tamarack-{key}.conf')
        with open(path, 'w') as fh:
            fh.write(build(flavor))
        print(f'wrote {os.path.basename(path)}')


if __name__ == '__main__':
    main()
