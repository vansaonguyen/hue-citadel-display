# Version 1.022 QA

Fontbakery 1.1.0, `googlefonts` profile, run on the files in `fonts/`. Checks that need a network connection were off.

| Files | FAIL | WARN | PASS |
| --- | --- | --- | --- |
| Variable TTF | 0 | 8 | 127 |
| Static TTF, five weights | 0 | 44 | 489 |
| Static OTF, five weights | 0 | 35 | 447 |

[All warnings](fontbakery-1.022.json) are listed in JSON. Skipped checks are not.

## Failures reported before

Version 1.021 had one failure, `googlefonts/fvar_instances`: the variable font did not name Medium (500) and SemiBold (600). Fixed in 1.022.

Versions 1.015 to 1.020 were checked with Fontspector 1.9.3, which reported five failures:

- `opentype/family/underline_thickness`: fixed. All weights use 63 units.
- `opentype/hmtx_cff_num_glyphs`, in three files: fixed. The width table now has an entry for each of the 289 glyphs. `tools/check_release.py` tests this.
- `googlefonts/repo/dirname_matches_nameid_1`: no change needed. It expects the folder layout of the Google Fonts catalog, not of this repository.

Fontspector has not been run on 1.021 or 1.022 yet. The [Google Fonts QA](../.github/workflows/google-fonts-qa.yml) workflow runs it. The earlier reports stay here as a record.

These checks do not replace a review by Google Fonts. See [what is left before submission](../GOOGLE_FONTS.md).
