# Tamarack

A warm, nature-derived color palette in four seasons.

Named for the tamarack — the North American larch, a conifer that turns brilliant
gold-orange every autumn before dropping its needles. A green tree that becomes the
hero color and then goes bare, which is a palette that changes with the season in
one word.

No pink, no electric blue. Nine bright accents named for things that actually
have these colors, over a twelve-step role-named neutral ramp, in two light seasons
and two dark ones.

![The four seasons](assets/tamarack-hero.svg)

## Seasons

| Season | Mode | Base | Text | Leads with | Character |
| --- | --- | --- | --- | --- | --- |
| **Spring** 🌱 | light | `#EAFAEC` | `#243527` | `fern` | Mint white, 150° |
| **Summer** 🌻 | light | `#FCF7EC` | `#343025` | `ember` | Sunbleached white, 88° |
| **Fall** 🍂 | dark | `#26150D` | `#E4DAD5` | `ember` | Warm bark, 45° |
| **Winter** 🌲 | dark | `#001B21` | `#CFDCDF` | `juniper` | Blue-spruce night, 215° |

Spring and Summer are the light pair, Fall and Winter the dark one. Within a pair
the split is temperature: Spring and Winter lead green, Summer and Fall lead orange.
So the two axes are mode and warmth, and every combination exists.

## What a season is allowed to change

A season turns exactly one dial on the accents: **chroma**. Two things are held
fixed, and holding them is what keeps four palettes from becoming four unrelated
themes.

- **Hue is locked.** A given token sits at one OKLCH hue angle in all four seasons:
  `juniper` is 170° in every one of them. The angles are listed in the
  accent table below, and nothing in the derivation is allowed to move them.
- **Contrast is locked.** After chroma moves, lightness is solved until the color
  just reaches its mode's target against its own season's `base`: 4.5:1 in the light
  seasons and 7.6:1 in the dark ones. Every accent hits the same contrast, so no
  season is the one where the strings got hard to read.

Accents in a season's family are pushed to 1.35× their reference chroma and everything
else is pulled to 0.75×. That is the whole mechanism. Winter reads green
because its greens are vivid and its warms are muted, not because anything was
recolored or reassigned.

| Season | Pushed forward | Pulled back |
| --- | --- | --- |
| Spring | `fern`, `moss`, `juniper` | `ember`, `amber`, `creek`, `slate`, `clay`, `elderberry` |
| Summer | `ember`, `amber`, `moss` | `fern`, `juniper`, `creek`, `slate`, `clay`, `elderberry` |
| Fall | `ember`, `amber`, `clay` | `moss`, `fern`, `juniper`, `creek`, `slate`, `elderberry` |
| Winter | `juniper`, `fern`, `moss`, `creek` | `ember`, `amber`, `slate`, `clay`, `elderberry` |

Each season also tints its own neutral ramp with an OKLCH hue and chroma: mint for
Spring, a sunbleached white for Summer, warm bark for Fall and a blue-spruce night for
Winter. The lightness steps are shared within a mode, so the ramps stay
interchangeable.

## Accents

Hue is the OKLCH angle and C is the reference chroma. Every accent is solved to
4.5:1 on the light seasons' `base` and 7.6:1 on the dark ones'. The measured
values are in `palette.json` as `contrastOnBase`.

| Token | Hue | C | Spring | Summer | Fall | Winter |
| --- | --- | --- | --- | --- | --- | --- |
| `ember` | 55° | 0.155 | `#AE5B0E` | `#B25A00` | `#FF8D2B` | `#E49861` |
| `amber` | 78° | 0.155 | `#976800` | `#986900` | `#E19E00` | `#D3A14E` |
| `moss` | 112° | 0.155 | `#727600` | `#737600` | `#ABB155` | `#ABB100` |
| `fern` | 138° | 0.155 | `#338100` | `#43802B` | `#82B96F` | `#57C021` |
| `juniper` | 170° | 0.155 | `#008064` | `#008164` | `#4ABE9B` | `#00C096` |
| `creek` | 205° | 0.155 | `#007D88` | `#007E89` | `#2ABCCA` | `#00BBCA` |
| `slate` | 240° | 0.1 | `#3C769D` | `#3D779E` | `#7EB1D5` | `#7DB0D4` |
| `clay` | 32° | 0.155 | `#B65341` | `#B75441` | `#FF8A73` | `#EE917E` |
| `elderberry` | 295° | 0.13 | `#7965AF` | `#7A66B0` | `#B1A1E4` | `#B0A0E3` |

## Neutrals

Role-named rather than color-named, deliberately: `surface0` means the same thing in
every season, whereas a color name would have to be the text in one and the background
in another. The accents carry the identity; the neutrals carry the structure.

| Token | Spring | Summer | Fall | Winter |
| --- | --- | --- | --- | --- |
| `text` | `#243527` | `#343025` | `#E4DAD5` | `#CFDCDF` |
| `subtext1` | `#3B4D3E` | `#4C473C` | `#CAC0BC` | `#B5C2C5` |
| `subtext0` | `#516354` | `#625D51` | `#B4AAA6` | `#A0ACAF` |
| `overlay2` | `#6D8070` | `#7F7A6D` | `#877872` | `#6A7D82` |
| `overlay1` | `#7F9282` | `#918C7F` | `#72645E` | `#56686D` |
| `overlay0` | `#91A594` | `#A39E91` | `#5E514B` | `#435559` |
| `surface2` | `#AFC4B3` | `#C3BDB0` | `#4C382F` | `#233F46` |
| `surface1` | `#BED3C1` | `#D1CCBE` | `#402D24` | `#18343A` |
| `surface0` | `#CBE0CE` | `#DED9CB` | `#342119` | `#0C282F` |
| `base` | `#EAFAEC` | `#FCF7EC` | `#26150D` | `#001B21` |
| `mantle` | `#DDEDDF` | `#EFEADF` | `#1E0E07` | `#001419` |
| `crust` | `#D1E1D4` | `#E3DFD4` | `#170703` | `#000D11` |

## Roles

A palette without an assignment is just a list of colors. These maps are written
against token names, so they hold for any season.

### Syntax

Identical in all four seasons. The same file has the same shape everywhere; the
season shows up in the colors themselves, not in which token does which job.

| Token | Applies to |
| --- | --- |
| `ember` | Functions, methods |
| `amber` | Numbers |
| `moss` | Tags, attributes, markup structure |
| `fern` | Strings |
| `juniper` | Types, classes, interfaces |
| `creek` | Operators, builtins, escape sequences |
| `slate` | Properties, parameters, fields, JSON keys |
| `clay` | Keywords, storage |
| `elderberry` | Constants, enum members, decorators, annotations |
| `overlay1` | Comments, doc blocks |
| `subtext0` | Punctuation, delimiters |
| `text` | Identifiers, everything unclaimed |

### Interface

| Token | Applies to |
| --- | --- |
| `hero` | Primary buttons, links, cursor, focus ring, active tab |
| `fern` | Success, added lines in a diff, passing tests |
| `amber` | Warnings, modified lines, pending state |
| `clay` | Errors, deleted lines, destructive actions |
| `creek` | Selection fill, search highlight, info state |
| `slate` | Secondary links, metadata, breadcrumbs |
| `elderberry` | Constants and enum members in UI chrome |
| `base` | Editor and page background |
| `mantle` | Sidebar, gutter, status bar |
| `crust` | Window chrome, deepest recess |
| `surface0` | Panels, inline code, hover fill |
| `surface2` | Borders, dividers, inactive tab |
| `overlay0` | Disabled text, placeholder |

`hero` is the one entry that is an alias rather than a token. It resolves to
`fern` in Spring, `ember` in Summer, `ember` in Fall
and `juniper` in Winter, which is how chrome follows the
season without every consumer needing a per-season branch.

## Previews

Every preview below is an SVG generated from `palette.json` by
`assets/build.py` — nothing here is a screenshot, so the images cannot drift
from the palette they document.

### Swatches

Each accent carries its measured contrast against its own season's `base`.

![Spring swatches](assets/tamarack-spring-palette.svg)

![Summer swatches](assets/tamarack-summer-palette.svg)

![Fall swatches](assets/tamarack-fall-palette.svg)

![Winter swatches](assets/tamarack-winter-palette.svg)

### Syntax

The same file in all four seasons, colored strictly by the role table above.

![Spring syntax preview](assets/tamarack-spring-syntax.svg)

![Summer syntax preview](assets/tamarack-summer-syntax.svg)

![Fall syntax preview](assets/tamarack-fall-syntax.svg)

![Winter syntax preview](assets/tamarack-winter-syntax.svg)

## ANSI 16

All sixteen slots map to real palette tokens. `elderberry` exists because ANSI
demands a magenta, and the original eight accents had no honest answer for it. It
is a blue-violet rather than a pink.

| Slot | Code | Spring | Summer | Fall | Winter | From |
| --- | --- | --- | --- | --- | --- | --- |
| black | 0 | `#3B4D3E` | `#4C473C` | `#402D24` | `#18343A` | subtext1 (light) / surface1 (dark) |
| red | 1 | `#B65341` | `#B75441` | `#FF8A73` | `#EE917E` | clay |
| green | 2 | `#338100` | `#43802B` | `#82B96F` | `#57C021` | fern |
| yellow | 3 | `#976800` | `#986900` | `#E19E00` | `#D3A14E` | amber |
| blue | 4 | `#3C769D` | `#3D779E` | `#7EB1D5` | `#7DB0D4` | slate |
| magenta | 5 | `#7965AF` | `#7A66B0` | `#B1A1E4` | `#B0A0E3` | elderberry |
| cyan | 6 | `#007D88` | `#007E89` | `#2ABCCA` | `#00BBCA` | creek |
| white | 7 | `#7F9282` | `#918C7F` | `#CAC0BC` | `#B5C2C5` | overlay1 (light) / subtext1 (dark) |
| bright black | 8 | `#516354` | `#625D51` | `#4C382F` | `#233F46` | — |
| bright red | 9 | `#C36656` | `#C36856` | `#FFA694` | `#F2AA9B` | — |
| bright green | 10 | `#40A200` | `#509933` | `#95C485` | `#65DA28` | — |
| bright yellow | 11 | `#B87F00` | `#B98000` | `#FFB403` | `#DAAF69` | — |
| bright blue | 12 | `#4588B5` | `#4689B6` | `#97C0DD` | `#96BFDC` | — |
| bright magenta | 13 | `#8C7BBA` | `#8D7CBB` | `#C6BBEB` | `#C5BAEB` | — |
| bright cyan | 14 | `#009BA9` | `#009CAA` | `#3ECAD7` | `#00DAEB` | — |
| bright white | 15 | `#6D8070` | `#7F7A6D` | `#E4DAD5` | `#CFDCDF` | — |

Bright is the normal color lifted in lightness, except at the neutral ends, where
black and white step to the adjacent rung of the ramp so they stay on the same
ladder the rest of the UI is built from.

## Usage

### CSS

`tamarack.css` defines every color as a custom property, plus a paired `-rgb`
triplet for alpha composition. It resolves across all three theme states: the bare
`:root` carries Spring, `prefers-color-scheme` swaps to Winter unless a light
season is explicitly stamped, and an explicit `[data-theme]` stamp wins in either
direction.

```css
@import "tamarack.css";

.button {
  background: var(--tm-hero);
  color: var(--tm-base);
}

.selection {
  background: rgb(var(--tm-creek-rgb) / 0.25);
}
```

Writing chrome against `--tm-hero` rather than a named accent is what makes it
re-point on its own: the same button is fern in Spring and juniper in Winter.

Force a season with `<html data-theme="winter">`, and so on for each of
`spring`, `summer`, `fall`, `winter`. `data-theme="dark"` and `data-theme="light"` are
accepted as aliases for Winter and Spring.

### Sass

```scss
@use "tamarack" as *;

.button {
  background: tm("winter", "hero");
}

@each $season in $tamarack-seasons {
  [data-theme="#{$season}"] .button { background: tm($season, "hero"); }
}
```

`$tamarack-seasons`, `$tamarack-light` and `$tamarack-dark` are exported so you can
loop over the seasons without hardcoding their names.

### JSON

The season definitions at the top of `gen.py` are the source of truth.
`palette.json` is generated from them, and is what every port reads — so it is
the stable contract for anything outside this repo. Every color carries `hex`,
`rgb`, `hsl`, `accent`, and `contrastOnBase`; each season also carries `hero`,
`family`, `character`, and a full `ansiColors` block with normal and bright
variants and their codes.

```json
{
  "winter": {
    "dark": true,
    "hero": "juniper",
    "family": ["juniper", "fern", "moss", "creek"],
    "colors": {
      "juniper": {
        "hex": "#00C096",
        "rgb": { "r": 0, "g": 192, "b": 150 },
        "accent": true,
        "contrastOnBase": 7.62
      }
    }
  }
}
```

## Regenerating

`palette.json`, `tamarack.css`, `tamarack.scss` and this README are all generated.
Edit the season definitions at the top of `gen.py`, then:

```bash
python3 gen.py
python3 assets/build.py
python3 sublime-text/build.py
python3 ghostty/build.py
python3 slack/build.py
python3 rex/build.py
```

`gen.py` runs first because the previews and every port build read the
`palette.json` it writes.

No dependencies beyond the Python standard library.

## Notes on the design

- **No hex is chosen by eye.** Each accent is a hue and a chroma, and each season
  is a ramp hue, a ramp chroma and a family. Every hex value is derived from those,
  so a retune changes one number rather than thirty-six colors, and the hue lock
  cannot quietly break.
- **Contrast is measured, not assumed.** Every accent carries its ratio against its
  own season's `base`, and lands on 4.5:1 in light and 7.6:1 in dark. Light is
  lower because dark ink on a light ground reads flatter than the same hue glowing
  on a dark one, so it needs less margin to read as clearly.
- **Chroma, not reassignment, carries the season.** It would have been easier to
  make Winter green by pointing the string color at `juniper`. That breaks muscle
  memory across seasons for no gain, so the role tables are identical everywhere and
  the palette itself does the work.
- **JSON keys map to `slate`, not `moss`.** `moss` and `fern` sit 26° apart, which is
  fine in prose and not fine in JSON, where keys and string values alternate on every
  line. Fixed by role assignment rather than by moving hues.
- **`amber` does numbers and warnings only.** Constants moved to `elderberry` when it
  joined, so no token carries three unrelated meanings.

## License

MIT. See [LICENSE](LICENSE).
