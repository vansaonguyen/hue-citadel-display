# Sources

These sources produce version **1.024**: 289 glyphs, 434 encoded characters.

| File | What it is |
| --- | --- |
| `HueCitadelDisplay-Light.ufo`, `HueCitadelDisplay-Bold.ufo` | The two masters: outlines, spacing, kerning groups, anchors and features. Open them in Fontra, Glyphs, RoboFont or FontForge. |
| `HueCitadelDisplay.designspace` | Joins the masters. Light 300, Regular 400, Medium 500, SemiBold 600 and Bold 700 lie on one weight axis. |
| `build.sh`, `finish.py` | Build all font files. |
| `config.yaml` | The same sources for Google's `gftools builder`. |
| `requirements.txt` | The exact versions of the tools. |
| `generator/` | The original drawings and the code that turns them into the masters. |

## Build

```sh
python3 -m pip install -r sources/requirements.txt
sh sources/build.sh
```

The result is in `build/fonts/`: OTF, TTF, WOFF2 and the variable fonts. With the versions in `requirements.txt`, the same sources give the same files, byte for byte. Without `uharfbuzz` the letters and the kerning are the same, but some files are packed differently.

## Where the letters come from

Hue Citadel Display is designed by Sao Nguyen. It began as Sao's vector drawings of the capitals and the Vietnamese accents, which are in `generator/drawings`. The direction and the choice of every form, weight and spacing principle are Sao's, made by drawing and by reviewing options side by side.

Production was AI-assisted: AI wrote the code in `generator/`, which builds the masters from the drawings, and generated rough versions of the missing letters, the figures, the signs and the additional Latin letters, all reviewed and many revised by Sao. The comments in the code record the design decisions.

```sh
python3 sources/generator/make_masters.py
```

This writes the two UFO masters and the designspace again. It replaces edits made in the UFOs by hand, so make lasting changes in one place: in the generator, or from then on only in the UFOs.

## Publish a new version

1. Change the version in `generator/make_masters.py` (or in both `fontinfo.plist` files) and build.
2. `python3 tools/update_release.py` puts the files in `fonts/`, the download zip and the website, and `python3 tools/update_website.py` renews the letter widths and outlines stored in the website.
3. `python3 tools/export_svg.py --output fonts/HueCitadelDisplay-<version>-svg.zip` and `python3 tools/render_previews.py` renew the SVGs and the images.
4. `python3 tools/check_release.py` checks that everything fits together.

## Earlier versions

Versions 1.016 to 1.020 were published as patches of the font files, with the scripts `update_*.py` and `refine_*.py` in [`tools`](../tools). Their changes are now in the generator: the figures 1 and 4 in `family.py`, the registered sign in `latin.py`, the crotches in `crotch.py`, and the radii of @ and © in `symbols.py` and `signs.py`. The scripts stay as a record.
