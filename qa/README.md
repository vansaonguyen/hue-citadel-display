# Version 1.021 QA

Fontbakery 1.1.0, `googlefonts` profile, run on the files in `fonts/`. Checks that need a network connection were off.

| Files | FAIL | WARN | PASS |
| --- | --- | --- | --- |
| Variable TTF | 1 | 7 | 127 |
| Static TTF, three weights | 0 | 27 | 298 |
| Static OTF, three weights | 0 | 20 | 274 |

[All failures and warnings](fontbakery-1.021.json) are listed in JSON. Skipped checks are not.

## Open failure

`googlefonts/fvar_instances`: Google Fonts expects a variable font from 300 to 700 to also name Medium (500) and SemiBold (600). The font names Light, Regular and Bold. All weights between 300 and 700 already work, so only the two names are missing. This is an open design decision.

## Failures reported for 1.020

Versions 1.015 to 1.020 were checked with Fontspector 1.9.3, which reported five failures:

- `opentype/family/underline_thickness`: fixed. All weights use 63 units.
- `opentype/hmtx_cff_num_glyphs`, in three files: fixed. The width table now has an entry for each of the 289 glyphs. `tools/check_release.py` tests this.
- `googlefonts/repo/dirname_matches_nameid_1`: no change needed. It expects the folder layout of the Google Fonts catalog, not of this repository.

Fontspector has not been run on 1.021 yet. The [Google Fonts QA](../.github/workflows/google-fonts-qa.yml) workflow runs it. The reports for 1.015 to 1.020 stay here as a record.

These checks do not replace a review by Google Fonts. See [what is left before submission](../GOOGLE_FONTS.md).
