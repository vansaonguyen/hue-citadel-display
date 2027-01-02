# Google Fonts submission preparation

**Status: version 1.021 has complete sources, a reproducible build and TrueType files. The steps under "Before submission" are open.** No submission or acceptance is implied.

## Included

- Public upstream project with issue tracking and contribution instructions.
- SIL Open Font License 1.1, without Reserved Font Names in the copyright header.
- AUTHORS.txt, CONTRIBUTORS.txt and a family description in DESCRIPTION.en_us.html.
- Editable sources and a pinned, reproducible build. See [the source notes](sources/README.md).
- The variable font `fonts/variable/HueCitadelDisplay[wght].ttf`, and Light 300, Regular 400 and Bold 700 in `fonts/ttf/`. OTF and WOFF2 files for other uses.
- `sources/config.yaml` for `gftools builder`.
- Release integrity checks and a repeatable Fontspector `googlefonts` audit workflow.
- A [QA summary](qa/README.md) and detailed machine-readable and Markdown reports.

## How the typeface was made

Designed by Sao Nguyen, from Sao's own drawings, with AI-assisted production. AI wrote the generating code and drafted shapes for review; the direction and the design decisions are Sao's. The drawings and the code are in [`sources/generator`](sources/generator).

## Before submission

1. **Named weights.** For a variable font from 300 to 700, Google's checks also expect the names Medium 500 and SemiBold 600. Both weights already work on the axis; only their names are missing.
2. **Run the checks that need the network**, such as the comparison with the Google Fonts catalog.
3. **The copyright holder must personally confirm rights and complete Google's CLA.** AI assistance does not remove the originality, licensing or authorship requirements. Confirm that all existing and future styles of this family can be wholly OFL-licensed. The repository author list is not evidence that the CLA has been signed.

## Run QA

Install [Fontspector](https://github.com/fonttools/fontspector/blob/main/INSTALLATION.md), then run from the repository root:

```sh
fontspector --profile googlefonts --json report.json --html report.html 'fonts/variable/HueCitadelDisplay[wght].ttf'
```

The **Google Fonts QA** workflow runs this for the variable font, the static TTF files and the OTF files, and uploads the reports. Review warnings and skipped checks, too.

## Submit when ready

Read the [current onboarding requirements](https://googlefonts.github.io/gf-guide/onboarding.html), search [existing requests](https://github.com/google/fonts/issues) for this family, and open the [new OFL font submission template](https://github.com/google/fonts/issues/new?template=1_add-font.md) with a link to this upstream repository. Google Fonts curates submissions and may request additional work or consider an explicitly requested exception.

Family name: **Hue Citadel Display**. Designer: **Sao Nguyen**. Website: https://hue-citadel-type.vercel.app/.

Catalog-specific METADATA.pb should be generated and validated against the final accepted TTFs during onboarding.
