# Tamarack for Rex

Four themes generated from the palette at the root of this repo:

| File | Season | Mode |
| --- | --- | --- |
| `tamarack-spring.conf` | Spring | light |
| `tamarack-summer.conf` | Summer | light |
| `tamarack-fall.conf` | Fall | dark |
| `tamarack-winter.conf` | Winter | dark |

Winter and Spring are the showcase pair — the default dark and the default light.
Fall is the warmer dark, Summer the warmer light.

Rex has no theme file format of its own. Its importer reads a Ghostty theme or an
iTerm color file and copies the colors into Rex's own custom-theme store, so these
files are Ghostty config syntax: the sixteen ANSI slots plus the six chrome colors
a Rex theme keeps. Once imported, Rex no longer reads the file — re-import after a
rebuild to pick up changes.

## Install

Import each file from **Settings → Theme → Import**, or with the CLI:

```bash
for season in spring summer fall winter; do
  rex do client.theme.import path="$PWD/tamarack-$season.conf"
done
```

The `rex do client.*` route needs **Remote Control** turned on under
**Settings → General**. Importing a theme also selects it, for whichever
appearance it belongs to.

Rex keeps one theme for light appearance and one for dark, and switches between
them with the system when **Color Scheme** is set to Auto. Pick Spring for light
and Winter for dark under **Settings → Theme**, or:

```bash
rex do client.setting.themes.light.palette value='<Spring theme name>'
rex do client.setting.themes.dark.palette value='<Winter theme name>'
rex do client.setting.interface.appearance.scheme value=auto
```

Use the names the imported themes show in the theme picker. Swap in Summer or Fall
on either side of that pair for the warmer run of the year.

### Claude Code

Claude Code draws its UI in its own truecolor theme, not the terminal palette, and
defaults to `dark` when no theme is set. Under a light season that renders some text,
such as the question prompts, pure white on the light background. Set its theme to
**Auto (match terminal)** with `/theme`, or `"theme": "auto"` in `~/.claude.json`, so
it follows Rex when the light/dark pair switches.

## What each file sets

The sixteen `palette` entries come straight from the `ansiColors` block in
`palette.json` — the same mapping the root `README.md` documents.

| Key | Token |
| --- | --- |
| `background` | `base` |
| `foreground` | `text` |
| `cursor-color` | the season's hero accent |
| `cursor-text` | `base` |
| `selection-background` | `creek` at 30% over `base` |
| `selection-foreground` | `text` |

These are the Ghostty port's assignments, key for key. The two it adds —
`split-divider-color` and `unfocused-split-fill` — are left out: a Rex theme has no
slot for them. Rex draws its tabs, pane borders and window surfaces from the theme
itself when **Tint with Theme** is on, so the chrome follows `base` without being
told to.

The cursor is the one key that is not a fixed token. Each season declares a `hero`
in `palette.json` — the accent it leads with — and the cursor takes it, so Winter
gets a juniper cursor, Spring a fern one, and Summer and Fall an ember one.

The selection takes no alpha, so the translucent `creek` wash the other ports use
is pre-composited against `base` at build time. It is mixed at 30% rather than the
25% used elsewhere because a terminal selection has to read across a whole block of
text at a glance.

Colors 16–255 are not written. Rex either keeps xterm's standard cube or, with
**Use Extended Theme Palette** on, generates them from these sixteen.

## Rebuilding

`build.py` reads `../palette.json` and rewrites all four files, one per season, in
`order`. Colors live in the palette; the chrome assignments live in `build.py`.

```bash
python3 build.py
```

No dependencies beyond the Python standard library. To change a color, edit the
season definitions in the root `gen.py`, run `python3 gen.py` to regenerate
`palette.json`, then run `python3 build.py` here.
