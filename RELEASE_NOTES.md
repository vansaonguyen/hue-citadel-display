# Version 1.016

- The footed 1 previously available through tabular figures (`tnum`) is now the default 1 as well.
- The long-terminal 4 from the HCD fonts embedded in Equal width figures.html is used in both default and tabular figures, with identical outline and positioning at each weight.
- Tabular digits retain equal advance widths. Other glyph outlines remain unchanged.
- Updated all three OTFs, static webfonts, variable webfont, download archive, SVG recovery archive, website character metrics and README specimens.

This release is a reproducible patch of the supplied 1.015 exports. The patch code is in [`tools/update_figures.py`](tools/update_figures.py); the full original generating sources are still missing. See [Google Fonts preparation](GOOGLE_FONTS.md).

Validation compared every unchanged glyph against 1.015, checked default/alternate equality for 1 and 4, checked equal tabular advances, and sampled the variable font at 300, 350, 400, 500, 600 and 700. Static webfont outlines also match their OTF counterparts.

When installing, replace the previous font files. If a design app continues to show old figures, close the app, replace or remove the older installed version, then reopen it. Font family and style names are preserved; the internal version is now 1.016.
