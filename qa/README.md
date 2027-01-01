# Version 1.020 QA

Fontspector 1.9.3, `googlefonts` profile, run on the three supplied OTFs and the supplied variable WOFF2. Network checks were disabled. Binaries were not hotfixed.

Results: SKIP: 251, PASS: 278, INFO: 22, WARN: 39, FAIL: 5.

## Failures

- `opentype/family/underline_thickness` — `fonts/otf`
- `opentype/hmtx_cff_num_glyphs` — `fonts/otf/HueCitadelDisplay-Bold.otf`
- `opentype/hmtx_cff_num_glyphs` — `fonts/otf/HueCitadelDisplay-Light.otf`
- `googlefonts/repo/dirname_matches_nameid_1` — `fonts/otf/HueCitadelDisplay-Regular.otf`
- `opentype/hmtx_cff_num_glyphs` — `fonts/otf/HueCitadelDisplay-Regular.otf`

The directory-name check assumes the downstream Google Fonts catalog layout. The CFF/hmtx reports and underline consistency need investigation in the current generating sources. A successful parse of the fonts does not resolve those findings.

Some checks are skipped because the current exports are CFF/CFF2 and not final Google Fonts TTF deliverables. This is an initial audit, not a certification. Review [the full report](fontspector-1.020.md), [JSON results](fontspector-1.020.json), and [submission blockers](../GOOGLE_FONTS.md).

The 1.016 audit has the same result counts and failure IDs as 1.015; no new QA failures were introduced by the figure changes. The 1.015 reports are retained as a historical baseline.

The 1.017 audit has the same result counts and failure IDs as 1.016; no new QA failures were introduced by the registered-sign change. Historical reports are retained.

The 1.018 audit retains the same result counts and failure IDs as 1.017; the approved refinement introduced no new QA failures.

The 1.019 audit retains the same result counts and failure IDs as 1.018; crotch refinements introduced no new QA failures.

The 1.020 audit retains the same result counts and failure IDs as 1.019; matching the symbol radii introduced no new QA failures.
