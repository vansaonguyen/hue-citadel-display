# Version 1.017

- Replaces the sharp V cut in the registered sign’s inner R with two rounded shoulders and a short waist bridge based on the 8 notch.
- Preserves the registered sign’s outer frame, counter, advance width and bearings.
- Preserves every other glyph, including the approved default 1 and 4 from 1.016.
- Updates OTFs, static and variable webfonts, the download, recovered SVGs, repository specimens and the website.

The reproducible patch is [`tools/update_registered.py`](tools/update_registered.py), based on the immutable 1.016 exports in Git commit `da5330e`. Validation checks all static weights and variable weights 300, 350, 400, 500, 600 and 700; only the registered sign’s inner notch changes. Replace older installed font files and restart design apps to use version 1.017.

# Version 1.016

- The footed 1 previously available through tabular figures (`tnum`) is now the default 1 as well.
- The long-terminal 4 from the HCD fonts embedded in Equal width figures.html is used in both default and tabular figures, with identical outline and positioning at each weight.
- Tabular digits retain equal advance widths. Other glyph outlines remain unchanged.
- Updated all three OTFs, static webfonts, variable webfont, download archive, SVG recovery archive, website character metrics and README specimens.

This release is a reproducible patch of the supplied 1.015 exports. The patch code is in [`tools/update_figures.py`](tools/update_figures.py); the full original generating sources are still missing. See [Google Fonts preparation](GOOGLE_FONTS.md).

Validation compared every unchanged glyph against 1.015, checked default/alternate equality for 1 and 4, checked equal tabular advances, and sampled the variable font at 300, 350, 400, 500, 600 and 700. Static webfont outlines also match their OTF counterparts.

When installing, replace the previous font files. If a design app continues to show old figures, close the app, replace or remove the older installed version, then reopen it. Font family and style names are preserved; the internal version is now 1.016.
