# Google Fonts submission preparation

**Status: version 1.024 has five named weights, complete sources, a reproducible build and TrueType files. The steps under "Before submission" are open.** No submission or acceptance is implied.

## Included

- Public upstream project with issue tracking and contribution instructions.
- SIL Open Font License 1.1, without Reserved Font Names in the copyright header.
- AUTHORS.txt, CONTRIBUTORS.txt and a family description in DESCRIPTION.en_us.html.
- Editable sources and a pinned, reproducible build. See [the source notes](sources/README.md).
- The variable font `fonts/variable/HueCitadelDisplay[wght].ttf`, and Light 300, Regular 400, Medium 500, SemiBold 600 and Bold 700 in `fonts/ttf/`. OTF and WOFF2 files for other uses.
- `sources/config.yaml` for `gftools builder`.
- Release integrity checks and a repeatable Fontspector `googlefonts` audit workflow.
- A [QA summary](qa/README.md) and detailed machine-readable and Markdown reports.

## How the typeface was made

Designed by Sao Nguyen, with AI-assisted production. Sao sketched the idea and drew the first letters and the marks in Figma. AI generated rough versions of the missing letters, figures and signs, all reviewed and many revised by Sao, and wrote the code that builds the fonts. The direction and the design decisions are Sao's. The drawings and the code are in [`sources/generator`](sources/generator).

[How the typeface was made](PROCESS.md) shows the pencil sketches, the vector drawings and the revisions, letter by letter.

## Before submission

1. **Run the checks that need the network**, such as the comparison with the Google Fonts catalog.
2. **The copyright holder must personally confirm rights and complete Google's CLA.** AI assistance does not remove the originality, licensing or authorship requirements. Confirm that all existing and future styles of this family can be wholly OFL-licensed. The repository author list is not evidence that the CLA has been signed.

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
