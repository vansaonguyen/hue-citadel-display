# Hue Citadel Display

Version **1.020**. See [Google Fonts preparation](GOOGLE_FONTS.md) for submission status.

![HUẾ THƯƠNG in Bold, and NGỌ MÔN in Light, Regular and Bold](images/hue-citadel-display.png)

Display capitals drawn for Huế, its festivals and its large public moments. Stems flare at head and foot like the column bases of the Đại Nội halls. Round letters turn on a lacquer-panel corner, and the circumflex is a roof with upturned eaves.

**[Download the fonts](https://github.com/vansaonguyen/hue-citadel-display/raw/main/fonts/HueCitadelDisplay.zip)** · [See the typeface in use](https://hue-citadel-type.vercel.app)

## What is in the fonts

- Three weights: Light, Regular and Bold, plus a variable font for the web
- 289 glyphs and 434 encoded characters, including Vietnamese letters and tone marks
- Figures, punctuation, & @ % $ € ₫ * and eight arrows for signs
- Capitals only: small letters you type appear as capitals

![Version 1.020 character repertoire in Bold](images/characters.png)

Version 1.020 matches the inner radii of @ and © to ®. The approved crotch and registered-sign refinements are preserved. It retains the footed **1** and long-terminal **4** as defaults. See [release notes](RELEASE_NOTES.md).

![Consistent inner radii in at, copyright and registered signs](images/symbols.png)

![Crotch refinements in Light, Regular and Bold](images/crotches.png)

![Rounded registered-sign notch alongside 8 in Light, Regular and Bold](images/registered.png)

![Default and tabular figures in Light, Regular and Bold, version 1.020](images/figures.png)

## Install

1. [Download the zip](https://github.com/vansaonguyen/hue-citadel-display/raw/main/fonts/HueCitadelDisplay.zip) and open it.
2. Select the three `.otf` files.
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

The [`sources`](sources) folder contains historical **1.012** UFO masters. They do not reproduce the published **1.020** exports. The original generating code for 1.015 is still needed; 1.016 is a documented patch of those exports; see [source status](sources/README.md).

[Recovered SVG outlines](fonts/HueCitadelDisplay-1.020-svg.zip) contain all 289 glyphs at Light, Regular and Bold (867 SVGs), with advance widths and Unicode mappings. These are extracted from the released binaries, not the original development sources. Regenerate them with `python3 tools/export_svg.py`.

## Website

The [`website`](website) directory preserves the existing specimen site, updated to use the 1.020 variable font and character metrics. Deploy this directory as a static site. No build command is required.

## Validation

```sh
python3 -m pip install -r tools/requirements.txt
python3 tools/check_release.py
```

The [Google Fonts QA](.github/workflows/google-fonts-qa.yml) workflow is available under Actions. See [the audit summary](qa/README.md) for current failures and [Google Fonts preparation](GOOGLE_FONTS.md) for the source, TTF and CLA requirements.

## License

The fonts are free to use, in commercial work too, under the [SIL Open Font License 1.1](OFL.txt). You may change them and share them under the same license. You may not sell the fonts on their own.

Design by [Sao Nguyen](https://www.linkedin.com/in/saonguyen/)
