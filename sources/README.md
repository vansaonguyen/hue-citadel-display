# Source status

The UFO masters and designspace in this directory belong to **version 1.012** (146 glyphs). The published **1.015 / 1.016** exports contain 289 glyphs. These masters do not reproduce the current release.

`build.sh` builds the historical masters into `build/`; its output must not replace the current release.

Version 1.015 was generated with AI. The original generating program and its design inputs are needed for reproducible development and Google Fonts submission. They have not yet been located. An earlier draft generator exists in the designer's local project Git history, but is not the 1.015 generator.

When the current generator is recovered, commit it and its required original inputs, document and pin its dependencies, and provide a Fontmake-compatible UFO/designspace build that reproduces the released design and produces TrueType binaries. See [Google Fonts preparation](../GOOGLE_FONTS.md).

## Version 1.016 patch

The generating code for the 1.016 figure changes is [`tools/update_figures.py`](../tools/update_figures.py). It reads the immutable 1.015 binaries from Git commit `2102002`, verifies the approved outlines recorded in `sources/figures-1.016.json`, then copies the footed tabular 1 and long-terminal tabular 4 into the default figures. Other glyph outlines are preserved. Run it in a full Git clone with FontTools installed. This patch is reproducible, but does not recover the full original 1.015 sources.
