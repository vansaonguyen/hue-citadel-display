# Google Fonts submission preparation

**Status: repository preparation is in place; version 1.017 is not yet submission-ready.** No submission or acceptance is implied.

## Included

- Public upstream project with issue tracking and contribution instructions.
- SIL Open Font License 1.1, without Reserved Font Names in the copyright header.
- AUTHORS.txt, CONTRIBUTORS.txt and a family description in DESCRIPTION.en_us.html.
- Light 300, Regular 400 and Bold 700 exports, plus `HueCitadelDisplay[wght].woff2`.
- Release integrity checks and a repeatable Fontspector `googlefonts` audit workflow.
- An initial [QA summary](qa/README.md) and detailed machine-readable and Markdown reports.

## Required before submission

1. **Recover the true 1.015 sources.** The font was AI-generated; the generating program and its original design inputs are the relevant sources. The existing UFO masters are version 1.012 and cannot reproduce 1.015. See [source status](sources/README.md).
2. **Provide a documented, reproducible build.** Pin the generator's dependencies and produce Fontmake-compatible UFO/designspace sources as part of the build. Preserve the original development sources as well. Do not present decompiled binaries as original development sources.
3. **Build TrueType binaries from those sources.** Google Fonts requires TTF files. The supplied OTF files use CFF outlines; the supplied variable WOFF2 uses CFF2. Renaming these to `.ttf`, or merely decompressing the WOFF2, does not produce a TrueType font. Place release TTFs in `fonts/ttf/` when available.
4. **Run the complete Google Fonts QA profile and address failures.** The included offline audit found inconsistent underline thickness, three CFF/hmtx consistency failures, and a Google Fonts catalog-directory naming failure. Some checks were skipped; review the full report and rerun with networking enabled. The upstream `fonts/otf/` layout is not the final `google/fonts/ofl/huecitadeldisplay/` catalog layout.
5. **Verify GF Latin Core coverage and outlines with the final TTFs.** The current exports encode 434 characters in 289 glyphs; lowercase codepoints share capital forms. Counts alone do not establish required glyph coverage or design suitability.
6. **The copyright holder must personally confirm rights and complete Google's CLA.** AI assistance does not remove the originality, licensing or authorship requirements. Confirm that all existing and future styles of this family can be wholly OFL-licensed. The repository author list is not evidence that the CLA has been signed.

## Run QA

Install [Fontspector](https://github.com/fonttools/fontspector/blob/main/INSTALLATION.md), then run from the repository root:

```sh
fontspector --profile googlefonts --json report.json --html report.html fonts/ttf/*.ttf
```

For an audit of the currently supplied exports:

```sh
fontspector --profile googlefonts --json report.json --html report.html fonts/otf/*.otf 'fonts/variable/HueCitadelDisplay[wght].woff2'
```

The **Google Fonts QA** workflow also runs this audit and uploads reports. It deliberately reports a failure while required TTF deliverables are absent or QA fails. Review warnings and skipped checks, too.

## Submit when ready

Read the [current onboarding requirements](https://googlefonts.github.io/gf-guide/onboarding.html), search [existing requests](https://github.com/google/fonts/issues) for this family, and open the [new OFL font submission template](https://github.com/google/fonts/issues/new?template=1_add-font.md) with a link to this upstream repository. Google Fonts curates submissions and may request additional work or consider an explicitly requested exception.

Family name: **Hue Citadel Display**. Designer: **Sao Nguyen**. Website: https://hue-citadel-type.vercel.app/.

Catalog-specific METADATA.pb should be generated and validated against the final accepted TTFs during onboarding; it is not fabricated here for the current CFF-only exports.

Version 1.016 is a reproducible binary patch of 1.015; see [release notes](RELEASE_NOTES.md) and [source status](sources/README.md). The original-source and TTF requirements above remain unresolved.
