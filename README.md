# Hue Citadel Display

Version **1.024**. See [Google Fonts preparation](GOOGLE_FONTS.md) for submission status.

![HUẾ THƯƠNG in Bold, and NGỌ MÔN in all five weights](documentation/hue-citadel-display.png)

Display capitals drawn for Huế, its festivals and its large public moments. Stems flare at head and foot like the column bases of the Đại Nội halls. Round letters turn on a lacquer-panel corner, and the circumflex is a roof with upturned eaves.

**[Download the fonts](https://github.com/vansaonguyen/hue-citadel-display/raw/main/fonts/HueCitadelDisplay.zip)** · [See the typeface in use](https://hue-citadel-type.vercel.app)

## What is in the fonts

- Five weights: Light, Regular, Medium, SemiBold and Bold, plus a variable font for the web
- 289 glyphs and 434 encoded characters, including Vietnamese letters and tone marks
- Figures, punctuation, & @ % $ € ₫ * and eight arrows for signs
- Capitals only: small letters you type appear as capitals

![Version 1.024 character repertoire in Bold](documentation/characters.png)

Version 1.024 centres the capitals in their line: 300 units above and 300 below. The letters are those of 1.023. See [release notes](RELEASE_NOTES.md) and [how the typeface was made](PROCESS.md).

![Outlines of H, M, R and Ữ in five weights, nested from Light to Bold](documentation/weights.png)

![Consistent inner radii in at, copyright and registered signs](documentation/symbols.png)

![Crotch refinements in Light, Regular and Bold](documentation/crotches.png)

![Rounded registered-sign notch alongside 8 in Light, Regular and Bold](documentation/registered.png)

![Default and tabular figures in Light, Regular and Bold, version 1.024](documentation/figures.png)

## Install

1. [Download the zip](https://github.com/vansaonguyen/hue-citadel-display/raw/main/fonts/HueCitadelDisplay.zip) and open it.
2. Select the five `.otf` files.
3. On macOS, open them and choose Install in Font Book. On Windows, right-click them and choose Install.

## Use on the web

Copy [`HueCitadelDisplay[wght].woff2`](fonts/variable/HueCitadelDisplay%5Bwght%5D.woff2) to your site. It holds every weight from 300 to 700.

```css
@font-face {
  font-family: "Hue Citadel Display";
  src: url("HueCitadelDisplay[wght].woff2") format("woff2");
  font-weight: 300 700;
  font-display: swap;
}

h1 {
  font-family: "Hue Citadel Display", sans-serif;
  font-weight: 700;
}
```

## Requests and feedback

Missing a character, or found something to improve? [Open an issue](https://github.com/vansaonguyen/hue-citadel-display/issues) and say where you use the typeface. A screenshot helps.

## Build from source

The [`sources`](sources) folder holds the editable UFO masters, Light and Bold, and the designspace that joins them. They produce every published font file:

```sh
python3 -m pip install -r requirements.txt
sh sources/build.sh
```

The fonts appear in `build/fonts/`. See [the source notes](sources/README.md) for how the masters are made and how to publish a new version.

[SVG outlines](fonts/HueCitadelDisplay-1.024-svg.zip) hold all 289 glyphs in all five weights (1,445 SVGs) with advance widths and Unicode mappings, for use in drawing apps. Export them again with `python3 tools/export_svg.py`.

## Website

The [`website`](website) directory holds the specimen site. It uses the 1.024 variable font. Deploy this directory as a static site. No build command is required.

## Validation

```sh
python3 -m pip install -r tools/requirements.txt
python3 tools/check_release.py
```

The [Google Fonts QA](.github/workflows/google-fonts-qa.yml) workflow is available under Actions. See [the audit summary](qa/README.md) for the results and [Google Fonts preparation](GOOGLE_FONTS.md) for what is left before submission.

## License

The fonts are free to use, in commercial work too, under the [SIL Open Font License 1.1](OFL.txt). You may change them and share them under the same license. You may not sell the fonts on their own.

Design by [Sao Nguyen](https://www.linkedin.com/in/saonguyen/)
