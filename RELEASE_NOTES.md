# Version 1.024

Centres the capitals in their line.

- The line height is now 1000 above and 300 below the baseline (before 1080 and 260). Capitals are 700 high, so the space above and below them is the same, 300. The automatic line height is 130% of the type size (before 134%).
- Words in capitals sit in the middle of buttons, signs and banners without correction.
- All outlines, widths, spacing and kerning are those of 1.023.
- Ẳ is 1054 high and reaches above the line. It shows in full in normal text. In a box that fits the line and hides what sticks out, its hook loses its top. Some space above the text prevents this.

On web pages with a set line height, text moves up by 6% of its size. Lines with automatic line height come closer together. Check existing layouts.

Replace older installed font files and restart design apps to use 1.024.

# Version 1.023

Refines letters with diagonals, after a new drawing of A and M in Light.

- A, V, Y, X and Æ: in Light the arms got thicker toward the joint. They are now even or a little thinner there, with a higher opening in A and Æ and deeper ones in V, Y and X. The change is strongest in Light and fades out toward Bold, which did not have this.
- M and N: the stem ends where a diagonal begins now flare like the other ends, by 7 units in Light and 10 in Bold.
- The accented letters and ¥ follow. 41 glyphs change, 6 of them in Bold.
- All outer shapes except the ends of M and N, and all widths, spacing and kerning, are those of 1.022, so text keeps its line breaks.

Replace older installed font files and restart design apps to use 1.023.

# Version 1.022

- Adds Medium (500) and SemiBold (600), as font files and as named weights of the variable font.
- Spaces the five weights evenly. The stems are 72, 88, 104, 120 and 136 units thick.
- Light is lighter (72 units, before 80) and Regular is lighter (88 units, before 104). Bold is unchanged.
- Medium is the Regular of 1.021, moved by 1 unit at most. To keep the look of text set in the old Regular, use Medium.

Text in the new Regular is about 2 to 3% narrower, and in the new Light about 1 to 2%. Check line breaks in existing layouts. In CSS with the variable font, weights between 300 and 700 look lighter than before.

# Version 1.021

The letters are those of 1.020. This release makes the typeface buildable and ready for the next step with Google Fonts.

- The complete sources are in [`sources`](sources): Light and Bold UFO masters with all 289 glyphs, the designspace, a build script, and the original drawings with the code that turns them into the masters. The changes of 1.016 to 1.020 are part of them, so the separate patches in `tools` are no longer needed.
- Adds TrueType files: `fonts/ttf` and a variable TTF in `fonts/variable`.
- Underlines and strikethroughs have the same thickness in all three weights (63 units; before 50, 63 and 80).
- The width table of the OTF files is complete, as OpenType asks for fonts with CFF outlines.
- Kerning is stored as plain groups and pairs in the sources. Its values are unchanged.
- The preview images now show the kerning of the fonts.

Compared with 1.020: the variable font is the same at 300, 350, 400, 500, 600 and 700, in every outline, width and kerning pair. Static Light is the same in every point. In static Bold, 25 glyphs differ by 1 unit, and in static Regular points move by up to 1.4 units (of 1000), because both now follow the variable font exactly. Six pairs in Regular, such as Ể!, are up to 8 units wider. TrueType outlines stay within 1 unit of the new sources.

Replace older installed font files and restart design apps to use 1.021.

# Version 1.020

- Matches the inner counter radii of @ and © to ®: 6, 8 and 10 units in Light, Regular and Bold, with matching variable interpolation.
- Preserves the outer @ silhouette, copyright frame and outer C contour, diagonal C mouth, inner-opening bounds, advance widths and bearings.
- Preserves every other glyph and the refinements from earlier releases.
- Updates all font exports, download/SVG archives, website font and repository previews.

The reproducible patch is [`tools/refine_symbol_radii.py`](tools/refine_symbol_radii.py), based on 1.019 exports in Git commit `96d4f6f`. Validation compares all glyphs and metrics in static exports and variable weights 300, 350, 400, 500, 600 and 700, and verifies that all three symbols have matching inner radii. Replace older installed font files and restart design apps to use 1.020.

# Version 1.019

- Refines Y, M, W and V crotches using the supplied white-letter reference. A remains unchanged as the alignment reference.
- In Bold, the inner Y cut reaches y=464, M’s central notch reaches y=416, and the W/V inner cuts reach y=252, matching A’s inner counter floor.
- Lighter-weight corrections scale with actual Y stem thickness, retaining each weight’s proportions. The variable font interpolates the revised masters.
- Propagates changes to accented Y/W letters and proportional/tabular yen: 17 glyphs total. Accent outlines, advance widths, bearings and every unrelated glyph remain unchanged.
- Updates all font exports, archives, website font and preview images. The 1.018 registered-sign refinements are preserved.

The reproducible patch is [`tools/refine_crotches.py`](tools/refine_crotches.py), based on 1.018 exports in Git commit `7a06b8b`. Validation compares all glyphs and metrics at static weights and variable weights 300, 350, 400, 500, 600 and 700: exactly two vertical coordinates change in each of the 17 intended glyphs. Replace older installed fonts and restart design apps to use 1.019.

# Version 1.018

- Makes the registered sign’s R notch 25% shallower, with slightly flatter shoulders, following the approved review proof.
- Uses the same small radius in the upper counter and the top two corners of the lower opening (6, 8 and 10 font units in Light, Regular and Bold).
- Keeps the R’s outer upper-left corner sharp. Preserves the symbol’s frame, spacing and every other glyph.
- Updates all seven font exports, download and SVG archives, website font and repository previews.

The reproducible patch is [`tools/refine_registered.py`](tools/refine_registered.py), based on the 1.017 exports in Git commit `8eafdfe`. Validation compares all other glyphs, the outer frame and metrics, and samples variable weights 300, 350, 400, 500, 600 and 700. Replace older installed fonts and restart design apps to use version 1.018.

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
