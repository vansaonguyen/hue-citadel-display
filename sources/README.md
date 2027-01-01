# Source status

The UFO masters and designspace in this directory belong to **version 1.012** (146 glyphs). The published **1.015 / 1.016 / 1.017 / 1.018 / 1.019 / 1.020** exports contain 289 glyphs. These masters do not reproduce the current release.

`build.sh` builds the historical masters into `build/`; its output must not replace the current release.

Version 1.015 was generated with AI. The original generating program and its design inputs are needed for reproducible development and Google Fonts submission. They have not yet been located. An earlier draft generator exists in the designer's local project Git history, but is not the 1.015 generator.

When the current generator is recovered, commit it and its required original inputs, document and pin its dependencies, and provide a Fontmake-compatible UFO/designspace build that reproduces the released design and produces TrueType binaries. See [Google Fonts preparation](../GOOGLE_FONTS.md).

## Version 1.016 patch

The generating code for the 1.016 figure changes is [`tools/update_figures.py`](../tools/update_figures.py). It reads the immutable 1.015 binaries from Git commit `2102002`, verifies the approved outlines recorded in `sources/figures-1.016.json`, then copies the footed tabular 1 and long-terminal tabular 4 into the default figures. Other glyph outlines are preserved. Run it in a full Git clone with FontTools installed. This patch is reproducible, but does not recover the full original 1.015 sources.

## Version 1.017 patch

[`tools/update_registered.py`](../tools/update_registered.py) replaces the registered sign’s inner V notch with rounded shoulders and a short bridge derived from 8’s waist. It reads the immutable 1.016 exports from Git commit `da5330e`, and preserves all other glyphs and the symbol’s outer frame and metrics. This patch does not recover the full-family original development sources.

## Version 1.018 refinement

[`tools/refine_registered.py`](../tools/refine_registered.py) applies the approved 25% shallower registered-sign notch and matching small radii in both inner openings. It reads 1.017 exports from Git commit `8eafdfe` and preserves the outer frame, sharp outer upper-left R corner, metrics and every other glyph.

## Version 1.019 crotches

[`tools/refine_crotches.py`](../tools/refine_crotches.py) adjusts Y/M/W/V crotch depths to the supplied white-letter reference while preserving A. Changes propagate to accented Y/W glyphs and both yen forms; spacing and all unrelated outlines remain unchanged. The patch reads immutable 1.018 binaries from Git commit `7a06b8b`.

## Version 1.020 symbol radii

[`tools/refine_symbol_radii.py`](../tools/refine_symbol_radii.py) matches the inner openings of @ and © to the small radii in ®. It reads 1.019 binaries from Git commit `96d4f6f`, preserving outer contours, opening bounds, metrics and all unrelated glyphs.
