## FontSpector report

fontspector version: 1.9.3






## Check results




<details><summary>[12] fonts/otf/HueCitadelDisplay-Bold.otf</summary>
<div>


<details>
    <summary>🔥 <b>FAIL</b> Does the number of glyphs in the hmtx table match the maxp and cff table? (opentype/hmtx_cff_num_glyphs)</summary>
    <div>


> OpenType fonts that include CFF data must set numberOfHMetrics equal to the number of glyphs in the font and therefore cannot use the “repeat last width” optimization normally available within the 'hmtx' table.




Original proposal: [https://github.com/Monotype/fontspector/issues/15, https://learn.microsoft.com/en-us/typography/opentype/spec/recom#hmtx-table]





- 🔥 **FAIL** Mismatch in number of glyphs between the "hmtx" table and the "cff" table. [code: mismatch-number-of-glyphs-hmtx-cff]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Check that OS/2 fsSelection WWS bit is set correctly. (opentype/fsselection_wws)</summary>
    <div>


> According to the OpenType specification, OS/2.fsSelection bit 8 (WWS) should be set if the font has name table strings consistent with a weight/width/slope family without requiring use of name IDs 21 and 22.
> 
> Conversely, if name IDs 21 and 22 are present (indicating the font names are not WWS-conformant), the WWS bit should not be set.




Original proposal: [https://github.com/fonttools/fontspector/issues/577]





- ⚠️ **WARN** OS/2 fsSelection WWS bit is not set, and the font does not have name IDs 21/22 (WWS Family/Subfamily). If the font's naming is WWS-conformant, the WWS bit should be set. [code: no-wws-without-wws-names]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Check math signs have the same width. (math_signs_width)</summary>
    <div>


> #,         It is a common practice to have math signs sharing the same width         (preferably the same width as tabular figures accross the entire font family).
> 
> This probably comes from the will to avoid additional tabular math signs knowing that their design can easily share the same width.




Original proposal: [https://github.com/fonttools/fontbakery/issues/3832]





- ⚠️ **WARN** The most common width is 440 among a set of 7  math glyphs.
The following math glyphs have a different width, though:
width=414: less, greater [code: width-outliers]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Ensure indic fonts have the Indian Rupee Sign glyph. (rupee)</summary>
    <div>


> Per Bureau of Indian Standards every font supporting one of the official Indian languages needs to include Unicode Character “₹” (U+20B9) Indian Rupee Sign.




Original proposal: [https://github.com/fonttools/fontbakery/issues/2967]





- ⚠️ **WARN** Font is missing the Indian Rupee Sign glyph. Please add a glyph for Indian Rupee Sign (₹) at codepoint U+20B9. [code: missing-rupee]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Shapes languages in all GF glyphsets. (googlefonts/glyphsets/shape_languages)</summary>
    <div>


> This check uses a heuristic to determine which GF glyphsets a font supports. Then it checks the font for correct shaping behaviour for all languages in those glyphsets.




Original proposal: [https://github.com/googlefonts/fontbakery/issues/4147]





- ⚠️ **WARN** Warning language shaping:

| Message                                                           | Languages                    |
|-------------------------------------------------------------------|------------------------------|
| Auxiliary orthography codepoints:                                 | * da_Latn (Danish)           |
|   The following auxiliary characters are missing from the font: Ǿ |                              |
|   The following auxiliary characters are missing from the font: ǿ |                              |
| Auxiliary orthography codepoints:                                 | * en_Latn (English)          |
|   The following auxiliary characters are missing from the font: Ĕ |                              |
|   The following auxiliary characters are missing from the font: Ĭ |                              |
|   The following auxiliary characters are missing from the font: Ŏ |                              |
|   The following auxiliary characters are missing from the font: Ŭ |                              |
|   The following auxiliary characters are missing from the font: ĕ |                              |
|   The following auxiliary characters are missing from the font: ĭ |                              |
|   The following auxiliary characters are missing from the font: ŏ |                              |
|   The following auxiliary characters are missing from the font: ŭ |                              |
|   The following auxiliary characters are missing from the font: ʻ |                              |
| Auxiliary orthography codepoints:                                 | * nb_Latn (Norwegian Bokmål) |
|   The following auxiliary characters are missing from the font: Ǎ |                              |
|   The following auxiliary characters are missing from the font: Ŋ |                              |
|   The following auxiliary characters are missing from the font: Ŧ |                              |
|   The following auxiliary characters are missing from the font: ǎ |                              |
|   The following auxiliary characters are missing from the font: ŋ |                              |
|   The following auxiliary characters are missing from the font: ŧ |                              |
| Auxiliary orthography codepoints:                                 | * ca_Latn (Catalan)          |
|   The following auxiliary characters are missing from the font: Ĕ |                              |
|   The following auxiliary characters are missing from the font: Ĭ |                              |
|   The following auxiliary characters are missing from the font: Ŀ |                              |
|   The following auxiliary characters are missing from the font: Ŏ |                              |
|   The following auxiliary characters are missing from the font: Ŭ |                              |
|   The following auxiliary characters are missing from the font: ĕ |                              |
|   The following auxiliary characters are missing from the font: ĭ |                              |
|   The following auxiliary characters are missing from the font: ŀ |                              |
|   The following auxiliary characters are missing from the font: ŏ |                              |
|   The following auxiliary characters are missing from the font: ŭ |                              |
| Auxiliary orthography codepoints:                                 | * fi_Latn (Finnish)          |
|   The following auxiliary characters are missing from the font: Ǧ |                              |
|   The following auxiliary characters are missing from the font: Ǥ |                              |
|   The following auxiliary characters are missing from the font: Ȟ |                              |
|   The following auxiliary characters are missing from the font: Ǩ |                              |
|   The following auxiliary characters are missing from the font: Ŋ |                              |
|   The following auxiliary characters are missing from the font: Ŝ |                              |
|   The following auxiliary characters are missing from the font: Ŧ |                              |
|   The following auxiliary characters are missing from the font: Ʒ |                              |
|   The following auxiliary characters are missing from the font: Ǯ |                              |
|   The following auxiliary characters are missing from the font: ǧ |                              |
|   The following auxiliary characters are missing from the font: ǥ |                              |
|   The following auxiliary characters are missing from the font: ȟ |                              |
|   The following auxiliary characters are missing from the font: ǩ |                              |
|   The following auxiliary characters are missing from the font: ŋ |                              |
|   The following auxiliary characters are missing from the font: ŝ |                              |
|   The following auxiliary characters are missing from the font: ŧ |                              |
|   The following auxiliary characters are missing from the font: ʒ |                              |
|   The following auxiliary characters are missing from the font: ǯ |                              |
| Auxiliary orthography codepoints:                                 | * lt_Latn (Lithuanian)       |
|   Shaper didn't attach gid28 to gid176 when shaping the text 'Ą́'  |                              |
|   Shaper didn't attach gid31 to gid176 when shaping the text 'Ą̃'  |                              |
|   Shaper didn't attach gid28 to gid183 when shaping the text 'Ę́'  |                              |
|   Shaper didn't attach gid31 to gid183 when shaping the text 'Ę̃'  |                              |
|   Shaper didn't attach gid28 to gid182 when shaping the text 'Ė́'  |                              |
|   Shaper didn't attach gid31 to gid182 when shaping the text 'Ė̃'  |                              |
|   Shaper didn't attach gid28 to gid190 when shaping the text 'İ́'  |                              |
|   Shaper didn't attach gid28 to gid190 when shaping the text 'İ́'  |                              |
|   Shaper didn't attach gid29 to gid190 when shaping the text 'İ̀'  |                              |
|   Shaper didn't attach gid29 to gid190 when shaping the text 'İ̀'  |                              |
|   Shaper didn't attach gid31 to gid190 when shaping the text 'İ̃'  |                              |
|   Shaper didn't attach gid31 to gid190 when shaping the text 'İ̃'  |                              |
|   Shaper didn't attach gid28 to gid189 when shaping the text 'Į́'  |                              |
|   Shaper didn't attach gid265 to gid189 when shaping the text 'Į̇́' |                              |
|   Shaper didn't attach gid28 to gid265 when shaping the text 'Į̇́'  |                              |
|   Shaper didn't attach gid31 to gid189 when shaping the text 'Į̃'  |                              |
|   Shaper didn't attach gid265 to gid189 when shaping the text 'Į̇̃' |                              |
|   Shaper didn't attach gid31 to gid265 when shaping the text 'Į̇̃'  |                              |
|   Shaper didn't attach gid28 to gid208 when shaping the text 'Ų́'  |                              |
|   Shaper didn't attach gid31 to gid208 when shaping the text 'Ų̃'  |                              |
|   Shaper didn't attach gid28 to gid205 when shaping the text 'Ū́'  |                              |
|   Shaper didn't attach gid31 to gid205 when shaping the text 'Ū̃'  |                              |
|   Shaper didn't attach gid28 to gid176 when shaping the text 'ą́'  |                              |
|   Shaper didn't attach gid31 to gid176 when shaping the text 'ą̃'  |                              |
|   Shaper didn't attach gid28 to gid183 when shaping the text 'ę́'  |                              |
|   Shaper didn't attach gid31 to gid183 when shaping the text 'ę̃'  |                              |
|   Shaper didn't attach gid28 to gid182 when shaping the text 'ė́'  |                              |
|   Shaper didn't attach gid31 to gid182 when shaping the text 'ė̃'  |                              |
|   Shaper didn't attach gid28 to gid190 when shaping the text 'i̇́'  |                              |
|   Shaper didn't attach gid29 to gid190 when shaping the text 'i̇̀'  |                              |
|   Shaper didn't attach gid31 to gid190 when shaping the text 'i̇̃'  |                              |
|   Shaper didn't attach gid28 to gid189 when shaping the text 'į́'  |                              |
|   Shaper didn't attach gid265 to gid189 when shaping the text 'į̇́' |                              |
|   Shaper didn't attach gid28 to gid265 when shaping the text 'į̇́'  |                              |
|   Shaper didn't attach gid31 to gid189 when shaping the text 'į̃'  |                              |
|   Shaper didn't attach gid265 to gid189 when shaping the text 'į̇̃' |                              |
|   Shaper didn't attach gid31 to gid265 when shaping the text 'į̇̃'  |                              |
|   Shaper didn't attach gid28 to gid208 when shaping the text 'ų́'  |                              |
|   Shaper didn't attach gid31 to gid208 when shaping the text 'ų̃'  |                              |
|   Shaper didn't attach gid28 to gid205 when shaping the text 'ū́'  |                              |
|   Shaper didn't attach gid31 to gid205 when shaping the text 'ū̃'  |                              |
| Auxiliary orthography codepoints:                                 | * cs_Latn (Czech)            |
|   The following auxiliary characters are missing from the font: Ĕ | * cy_Latn (Welsh)            |
|   The following auxiliary characters are missing from the font: Ĭ | * es_Latn (Spanish)          |
|   The following auxiliary characters are missing from the font: Ŏ | * hu_Latn (Hungarian)        |
|   The following auxiliary characters are missing from the font: Ŭ | * pt_Latn (Portuguese)       |
|   The following auxiliary characters are missing from the font: ĕ | * sk_Latn (Slovak)           |
|   The following auxiliary characters are missing from the font: ĭ | * tr_Latn (Turkish)          |
|   The following auxiliary characters are missing from the font: ŏ |                              |
|   The following auxiliary characters are missing from the font: ŭ |                              |
| Auxiliary orthography codepoints:                                 | * nl_Latn (Dutch)            |
|   The following auxiliary characters are missing from the font: Ĳ |                              |
|   The following auxiliary characters are missing from the font: ĳ |                              |
| Auxiliary orthography codepoints:                                 | * fr_Latn (French)           |
|   The following auxiliary characters are missing from the font: Ǔ |                              |
|   The following auxiliary characters are missing from the font: ſ |                              |
|   The following auxiliary characters are missing from the font: ǔ |                              |
| Auxiliary orthography codepoints:                                 | * de_Latn (German)           |
|   The following auxiliary characters are missing from the font: Ĕ |                              |
|   The following auxiliary characters are missing from the font: Ĭ |                              |
|   The following auxiliary characters are missing from the font: Ŏ |                              |
|   The following auxiliary characters are missing from the font: Ŭ |                              |
|   The following auxiliary characters are missing from the font: ĕ |                              |
|   The following auxiliary characters are missing from the font: ĭ |                              |
|   The following auxiliary characters are missing from the font: ŏ |                              |
|   The following auxiliary characters are missing from the font: ſ |                              |
|   The following auxiliary characters are missing from the font: ŭ |                              | [code: warning-language-shaping]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Font has correct separator glyphs? (googlefonts/separator_glyphs)</summary>
    <div>


> U+2028 and U+2029 should be present; otherwise tofu is displayed. (whitespace_ink will check that they are empty)




Original proposal: [https://github.com/fonttools/fontspector/issues/93]





- ⚠️ **WARN** Missing separator glyph U+2028 [code: missing-separator-glyphs]
  
  


- ⚠️ **WARN** Missing separator glyph U+2029 [code: missing-separator-glyphs]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Ensure dotted circle glyph is present and can attach marks. (dotted_circle)</summary>
    <div>


> The dotted circle character (U+25CC) is inserted by shaping engines before mark glyphs which do not have an associated base, especially in the context of broken syllabic clusters.
> 
> For fonts containing combining marks, it is recommended that the dotted circle character be included so that these isolated marks can be displayed properly; for fonts supporting complex scripts, this should be considered mandatory.
> 
> Additionally, when a dotted circle glyph is present, it should be able to display all marks correctly, meaning that it should contain anchors for all attaching marks.
> 
> A fontmake filter can be used to automatically add a dotted_circle to a font:
> 
> fontmake --filter 'DottedCircleFilter(pre=True)' --filter '...'




Original proposal: [https://github.com/fonttools/fontbakery/issues/3600]





- ⚠️ **WARN** No dotted circle glyph present [code: missing-dotted-circle]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Are there any misaligned on-curve points? (outline_alignment_miss)</summary>
    <div>


> This check heuristically looks for on-curve points which are close to, but do not sit on, significant boundary coordinates. For example, a point which has a Y-coordinate of 1 or -1 might be a misplaced baseline point. As well as the baseline, here we also check for points near the x-height (but only for lowercase Latin letters), cap-height, ascender and descender Y coordinates.
> 
> Not all such misaligned curve points are a mistake, and sometimes the design may call for points in locations near the boundaries. As this check is liable to generate significant numbers of false positives, it will pass if there are more than 100 reported misalignments.




Original proposal: [https://github.com/fonttools/fontbakery/pull/3088]





- ⚠️ **WARN** The following glyphs have on-curve points which have potentially incorrect y coordinates:

* - U (U+0055): X=116,Y=-2 (should be at baseline 0?)
* - U (U+0055): X=342,Y=-2 (should be at baseline 0?)
* - Uhorn (U+01AF): X=116,Y=-2 (should be at baseline 0?)
* - Uhorn (U+01AF): X=342,Y=-2 (should be at baseline 0?)
* - Uhorn (U+01AF): X=445,Y=702 (should be at cap-height 700?)
* - comma (U+002C): X=172,Y=-2 (should be at baseline 0?)
* - semicolon (U+003B): X=174,Y=-2 (should be at baseline 0?)
* - uni00DA (U+00DA): X=116,Y=-2 (should be at baseline 0?)
* - uni00DA (U+00DA): X=342,Y=-2 (should be at baseline 0?)
... and 40 others [code: found-misalignments]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Do any segments have colinear vectors? (outline_colinear_vectors)</summary>
    <div>


> This check looks for consecutive line segments which have the same angle. This normally happens if an outline point has been added by accident.
> 
> This check is not run for variable fonts, as they may legitimately have colinear vectors.




Original proposal: [https://github.com/fonttools/fontbakery/pull/3088]





- ⚠️ **WARN** The following glyphs have colinear vectors:

* section (U+00A7): from (372.0, 20.0) to (372.0, 350.0) is colinear with segment from (372.0, 350.0) to (372.0, 471.0) [code: found-colinear-vectors]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Are any segments inordinately short? (outline_short_segments)</summary>
    <div>


> This check looks for outline segments which seem particularly short (less than 0.6% of the overall path length).
> 
> This check is not run for variable fonts, as they may legitimately have short segments. As this check is liable to generate significant numbers of false positives, it will pass if there are more than 100 reported short segments.




Original proposal: [https://github.com/fonttools/fontbakery/pull/3088]





- ⚠️ **WARN** The following glyphs have short segments:

* N (U+006E) contains a short segment Line(Line { p0: (196.0, 275.0), p1: (214.0, 275.0) }) (length: 18.00, total outline: 3223.18)
* N (U+006E) contains a short segment Line(Line { p0: (292.0, 425.0), p1: (274.0, 425.0) }) (length: 18.00, total outline: 3223.18)
* R (U+0072) contains a short segment Line(Line { p0: (343.0, 229.0), p1: (343.0, 244.0) }) (length: 15.00, total outline: 2545.30)
* Ohorn (U+01A1) contains a short segment Cubic(CubicBez { p0: (372.0, 682.0), p1: (372.0, 679.0), p2: (370.0, 677.0), p3: (367.0, 677.0) }) (length: 7.96, total outline: 2372.49)
* Uhorn (U+01B0) contains a short segment Line(Line { p0: (379.0, 725.0), p1: (379.0, 705.0) }) (length: 20.00, total outline: 3568.96)
* Uhorn (U+01B0) contains a short segment Cubic(CubicBez { p0: (379.0, 705.0), p1: (379.0, 702.0), p2: (377.0, 700.0), p3: (374.0, 700.0) }) (length: 7.96, total outline: 3568.96)
* uni1EDA (U+1EDB) contains a short segment Cubic(CubicBez { p0: (372.0, 682.0), p1: (372.0, 679.0), p2: (370.0, 677.0), p3: (367.0, 677.0) }) (length: 7.96, total outline: 2372.49)
* uni1EDC (U+1EDD) contains a short segment Cubic(CubicBez { p0: (372.0, 682.0), p1: (372.0, 679.0), p2: (370.0, 677.0), p3: (367.0, 677.0) }) (length: 7.96, total outline: 2372.49)
* uni1EDE (U+1EDF) contains a short segment Cubic(CubicBez { p0: (372.0, 682.0), p1: (372.0, 679.0), p2: (370.0, 677.0), p3: (367.0, 677.0) }) (length: 7.96, total outline: 2372.49)
... and 25 others [code: found-short-segments]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Ensure fonts have ScriptLangTags declared on the 'meta' table. (googlefonts/meta/script_lang_tags)</summary>
    <div>


> The OpenType 'meta' table originated at Apple. Microsoft added it to OT with just two DataMap records:
> 
> - dlng: comma-separated ScriptLangTags that indicate which scripts,   or languages and scripts, with possible variants, the font is designed for.
> 
> - slng: comma-separated ScriptLangTags that indicate which scripts,   or languages and scripts, with possible variants, the font supports.
> 
> The slng structure is intended to describe which languages and scripts the font overall supports. For example, a Traditional Chinese font that also contains Latin characters, can indicate Hant,Latn, showing that it supports Hant, the Traditional Chinese variant of the Hani script, and it also supports the Latn script.
> 
> The dlng structure is far more interesting. A font may contain various glyphs, but only a particular subset of the glyphs may be truly "leading" in the design, while other glyphs may have been included for technical reasons. Such a Traditional Chinese font could only list Hant there, showing that it’s designed for Traditional Chinese, but the font would omit Latn, because the developers don’t think the font is really recommended for purely Latin-script use.
> 
> The tags used in the structures can comprise just script, or also language and script. For example, if a font has Bulgarian Cyrillic alternates in the locl feature for the cyrl BGR OT languagesystem, it could also indicate in dlng explicitly that it supports bul-Cyrl. (Note that the scripts and languages in meta use the ISO language and script codes, not the OpenType ones).
> 
> This check ensures that the font has the meta table containing the slng and dlng structures.
> 
> All families in the Google Fonts collection should contain the 'meta' table. Windows 10 already uses it when deciding on which fonts to fall back to. The Google Fonts API and also other environments could use the data for smarter filtering. Most importantly, those entries should be added to the Noto fonts.
> 
> In the font making process, some environments store this data in external files already. But the meta table provides a convenient way to store this inside the font file, so some tools may add the data, and unrelated tools may read this data. This makes the solution much more portable and universal.




Original proposal: [https://github.com/fonttools/fontbakery/issues/3349]





- ⚠️ **WARN** This font file does not have a 'meta' table. [code: lacks-meta-table]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Checking OS/2 achVendID. (googlefonts/vendor_id)</summary>
    <div>


> Microsoft keeps a list of font vendors and their respective contact info. This list is updated regularly and is indexed by a 4-char "Vendor ID" which is stored in the achVendID field of the OS/2 table.
> 
> Registering your ID is not mandatory, but it is a good practice since some applications may display the type designer / type foundry contact info on some dialog and also because that info will be visible on Microsoft's website:
> 
> https://docs.microsoft.com/en-us/typography/vendors/
> 
> This check verifies whether or not a given font's vendor ID is registered in that list or if it has some of the default values used by the most common font editors.
> 
> Each new FontBakery release includes a cached copy of that list of vendor IDs. If you registered recently, you're safe to ignore warnings emitted by this check, since your ID will soon be included in one of our upcoming releases.




Original proposal: [https://github.com/fonttools/fontbakery/issues/3943, https://github.com/fonttools/fontbakery/issues/4829]





- ⚠️ **WARN** OS/2 VendorID value 'NONE' is not yet recognized.
If you registered it recently, then it's safe to ignore this warning message. Otherwise, you should set it to your own unique 4 character code, and register it with Microsoft at https://www.microsoft.com/typography/links/vendorlist.aspx
 [code: unknown]
  
  

</div>
</details>


</div>
</details>


<details><summary>[13] fonts/otf/HueCitadelDisplay-Regular.otf</summary>
<div>


<details>
    <summary>🔥 <b>FAIL</b> Does the number of glyphs in the hmtx table match the maxp and cff table? (opentype/hmtx_cff_num_glyphs)</summary>
    <div>


> OpenType fonts that include CFF data must set numberOfHMetrics equal to the number of glyphs in the font and therefore cannot use the “repeat last width” optimization normally available within the 'hmtx' table.




Original proposal: [https://github.com/Monotype/fontspector/issues/15, https://learn.microsoft.com/en-us/typography/opentype/spec/recom#hmtx-table]





- 🔥 **FAIL** Mismatch in number of glyphs between the "hmtx" table and the "cff" table. [code: mismatch-number-of-glyphs-hmtx-cff]
  
  

</div>
</details>





<details>
    <summary>🔥 <b>FAIL</b> Directory name in GFonts repo structure must
    match NameID 1 of the regular. (googlefonts/repo/dirname_matches_nameid_1)</summary>
    <div>


> For static fonts, we expect to name the directory in google/fonts according to the NameID 1 of the regular font, all lower case with no hyphens or spaces. This check verifies that the directory name matches our expectations.




Original proposal: [https://github.com/fonttools/fontbakery/issues/2302]





- 🔥 **FAIL** Family name on the name table ('Hue Citadel Display') does not match directory name in the repo structure ('otf'). Expected 'huecitadeldisplay'. [code: mismatch]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Check that OS/2 fsSelection WWS bit is set correctly. (opentype/fsselection_wws)</summary>
    <div>


> According to the OpenType specification, OS/2.fsSelection bit 8 (WWS) should be set if the font has name table strings consistent with a weight/width/slope family without requiring use of name IDs 21 and 22.
> 
> Conversely, if name IDs 21 and 22 are present (indicating the font names are not WWS-conformant), the WWS bit should not be set.




Original proposal: [https://github.com/fonttools/fontspector/issues/577]





- ⚠️ **WARN** OS/2 fsSelection WWS bit is not set, and the font does not have name IDs 21/22 (WWS Family/Subfamily). If the font's naming is WWS-conformant, the WWS bit should be set. [code: no-wws-without-wws-names]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Check math signs have the same width. (math_signs_width)</summary>
    <div>


> #,         It is a common practice to have math signs sharing the same width         (preferably the same width as tabular figures accross the entire font family).
> 
> This probably comes from the will to avoid additional tabular math signs knowing that their design can easily share the same width.




Original proposal: [https://github.com/fonttools/fontbakery/issues/3832]





- ⚠️ **WARN** The most common width is 421 among a set of 7  math glyphs.
The following math glyphs have a different width, though:
width=390: less, greater [code: width-outliers]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Ensure indic fonts have the Indian Rupee Sign glyph. (rupee)</summary>
    <div>


> Per Bureau of Indian Standards every font supporting one of the official Indian languages needs to include Unicode Character “₹” (U+20B9) Indian Rupee Sign.




Original proposal: [https://github.com/fonttools/fontbakery/issues/2967]





- ⚠️ **WARN** Font is missing the Indian Rupee Sign glyph. Please add a glyph for Indian Rupee Sign (₹) at codepoint U+20B9. [code: missing-rupee]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Shapes languages in all GF glyphsets. (googlefonts/glyphsets/shape_languages)</summary>
    <div>


> This check uses a heuristic to determine which GF glyphsets a font supports. Then it checks the font for correct shaping behaviour for all languages in those glyphsets.




Original proposal: [https://github.com/googlefonts/fontbakery/issues/4147]





- ⚠️ **WARN** Warning language shaping:

| Message                                                           | Languages                    |
|-------------------------------------------------------------------|------------------------------|
| Auxiliary orthography codepoints:                                 | * cs_Latn (Czech)            |
|   The following auxiliary characters are missing from the font: Ĕ | * cy_Latn (Welsh)            |
|   The following auxiliary characters are missing from the font: Ĭ | * es_Latn (Spanish)          |
|   The following auxiliary characters are missing from the font: Ŏ | * hu_Latn (Hungarian)        |
|   The following auxiliary characters are missing from the font: Ŭ | * pt_Latn (Portuguese)       |
|   The following auxiliary characters are missing from the font: ĕ | * sk_Latn (Slovak)           |
|   The following auxiliary characters are missing from the font: ĭ | * tr_Latn (Turkish)          |
|   The following auxiliary characters are missing from the font: ŏ |                              |
|   The following auxiliary characters are missing from the font: ŭ |                              |
| Auxiliary orthography codepoints:                                 | * fr_Latn (French)           |
|   The following auxiliary characters are missing from the font: Ǔ |                              |
|   The following auxiliary characters are missing from the font: ſ |                              |
|   The following auxiliary characters are missing from the font: ǔ |                              |
| Auxiliary orthography codepoints:                                 | * nb_Latn (Norwegian Bokmål) |
|   The following auxiliary characters are missing from the font: Ǎ |                              |
|   The following auxiliary characters are missing from the font: Ŋ |                              |
|   The following auxiliary characters are missing from the font: Ŧ |                              |
|   The following auxiliary characters are missing from the font: ǎ |                              |
|   The following auxiliary characters are missing from the font: ŋ |                              |
|   The following auxiliary characters are missing from the font: ŧ |                              |
| Auxiliary orthography codepoints:                                 | * en_Latn (English)          |
|   The following auxiliary characters are missing from the font: Ĕ |                              |
|   The following auxiliary characters are missing from the font: Ĭ |                              |
|   The following auxiliary characters are missing from the font: Ŏ |                              |
|   The following auxiliary characters are missing from the font: Ŭ |                              |
|   The following auxiliary characters are missing from the font: ĕ |                              |
|   The following auxiliary characters are missing from the font: ĭ |                              |
|   The following auxiliary characters are missing from the font: ŏ |                              |
|   The following auxiliary characters are missing from the font: ŭ |                              |
|   The following auxiliary characters are missing from the font: ʻ |                              |
| Auxiliary orthography codepoints:                                 | * fi_Latn (Finnish)          |
|   The following auxiliary characters are missing from the font: Ǧ |                              |
|   The following auxiliary characters are missing from the font: Ǥ |                              |
|   The following auxiliary characters are missing from the font: Ȟ |                              |
|   The following auxiliary characters are missing from the font: Ǩ |                              |
|   The following auxiliary characters are missing from the font: Ŋ |                              |
|   The following auxiliary characters are missing from the font: Ŝ |                              |
|   The following auxiliary characters are missing from the font: Ŧ |                              |
|   The following auxiliary characters are missing from the font: Ʒ |                              |
|   The following auxiliary characters are missing from the font: Ǯ |                              |
|   The following auxiliary characters are missing from the font: ǧ |                              |
|   The following auxiliary characters are missing from the font: ǥ |                              |
|   The following auxiliary characters are missing from the font: ȟ |                              |
|   The following auxiliary characters are missing from the font: ǩ |                              |
|   The following auxiliary characters are missing from the font: ŋ |                              |
|   The following auxiliary characters are missing from the font: ŝ |                              |
|   The following auxiliary characters are missing from the font: ŧ |                              |
|   The following auxiliary characters are missing from the font: ʒ |                              |
|   The following auxiliary characters are missing from the font: ǯ |                              |
| Auxiliary orthography codepoints:                                 | * lt_Latn (Lithuanian)       |
|   Shaper didn't attach gid28 to gid176 when shaping the text 'Ą́'  |                              |
|   Shaper didn't attach gid31 to gid176 when shaping the text 'Ą̃'  |                              |
|   Shaper didn't attach gid28 to gid183 when shaping the text 'Ę́'  |                              |
|   Shaper didn't attach gid31 to gid183 when shaping the text 'Ę̃'  |                              |
|   Shaper didn't attach gid28 to gid182 when shaping the text 'Ė́'  |                              |
|   Shaper didn't attach gid31 to gid182 when shaping the text 'Ė̃'  |                              |
|   Shaper didn't attach gid28 to gid190 when shaping the text 'İ́'  |                              |
|   Shaper didn't attach gid28 to gid190 when shaping the text 'İ́'  |                              |
|   Shaper didn't attach gid29 to gid190 when shaping the text 'İ̀'  |                              |
|   Shaper didn't attach gid29 to gid190 when shaping the text 'İ̀'  |                              |
|   Shaper didn't attach gid31 to gid190 when shaping the text 'İ̃'  |                              |
|   Shaper didn't attach gid31 to gid190 when shaping the text 'İ̃'  |                              |
|   Shaper didn't attach gid28 to gid189 when shaping the text 'Į́'  |                              |
|   Shaper didn't attach gid265 to gid189 when shaping the text 'Į̇́' |                              |
|   Shaper didn't attach gid28 to gid265 when shaping the text 'Į̇́'  |                              |
|   Shaper didn't attach gid31 to gid189 when shaping the text 'Į̃'  |                              |
|   Shaper didn't attach gid265 to gid189 when shaping the text 'Į̇̃' |                              |
|   Shaper didn't attach gid31 to gid265 when shaping the text 'Į̇̃'  |                              |
|   Shaper didn't attach gid28 to gid208 when shaping the text 'Ų́'  |                              |
|   Shaper didn't attach gid31 to gid208 when shaping the text 'Ų̃'  |                              |
|   Shaper didn't attach gid28 to gid205 when shaping the text 'Ū́'  |                              |
|   Shaper didn't attach gid31 to gid205 when shaping the text 'Ū̃'  |                              |
|   Shaper didn't attach gid28 to gid176 when shaping the text 'ą́'  |                              |
|   Shaper didn't attach gid31 to gid176 when shaping the text 'ą̃'  |                              |
|   Shaper didn't attach gid28 to gid183 when shaping the text 'ę́'  |                              |
|   Shaper didn't attach gid31 to gid183 when shaping the text 'ę̃'  |                              |
|   Shaper didn't attach gid28 to gid182 when shaping the text 'ė́'  |                              |
|   Shaper didn't attach gid31 to gid182 when shaping the text 'ė̃'  |                              |
|   Shaper didn't attach gid28 to gid190 when shaping the text 'i̇́'  |                              |
|   Shaper didn't attach gid29 to gid190 when shaping the text 'i̇̀'  |                              |
|   Shaper didn't attach gid31 to gid190 when shaping the text 'i̇̃'  |                              |
|   Shaper didn't attach gid28 to gid189 when shaping the text 'į́'  |                              |
|   Shaper didn't attach gid265 to gid189 when shaping the text 'į̇́' |                              |
|   Shaper didn't attach gid28 to gid265 when shaping the text 'į̇́'  |                              |
|   Shaper didn't attach gid31 to gid189 when shaping the text 'į̃'  |                              |
|   Shaper didn't attach gid265 to gid189 when shaping the text 'į̇̃' |                              |
|   Shaper didn't attach gid31 to gid265 when shaping the text 'į̇̃'  |                              |
|   Shaper didn't attach gid28 to gid208 when shaping the text 'ų́'  |                              |
|   Shaper didn't attach gid31 to gid208 when shaping the text 'ų̃'  |                              |
|   Shaper didn't attach gid28 to gid205 when shaping the text 'ū́'  |                              |
|   Shaper didn't attach gid31 to gid205 when shaping the text 'ū̃'  |                              |
| Auxiliary orthography codepoints:                                 | * da_Latn (Danish)           |
|   The following auxiliary characters are missing from the font: Ǿ |                              |
|   The following auxiliary characters are missing from the font: ǿ |                              |
| Auxiliary orthography codepoints:                                 | * de_Latn (German)           |
|   The following auxiliary characters are missing from the font: Ĕ |                              |
|   The following auxiliary characters are missing from the font: Ĭ |                              |
|   The following auxiliary characters are missing from the font: Ŏ |                              |
|   The following auxiliary characters are missing from the font: Ŭ |                              |
|   The following auxiliary characters are missing from the font: ĕ |                              |
|   The following auxiliary characters are missing from the font: ĭ |                              |
|   The following auxiliary characters are missing from the font: ŏ |                              |
|   The following auxiliary characters are missing from the font: ſ |                              |
|   The following auxiliary characters are missing from the font: ŭ |                              |
| Auxiliary orthography codepoints:                                 | * nl_Latn (Dutch)            |
|   The following auxiliary characters are missing from the font: Ĳ |                              |
|   The following auxiliary characters are missing from the font: ĳ |                              |
| Auxiliary orthography codepoints:                                 | * ca_Latn (Catalan)          |
|   The following auxiliary characters are missing from the font: Ĕ |                              |
|   The following auxiliary characters are missing from the font: Ĭ |                              |
|   The following auxiliary characters are missing from the font: Ŀ |                              |
|   The following auxiliary characters are missing from the font: Ŏ |                              |
|   The following auxiliary characters are missing from the font: Ŭ |                              |
|   The following auxiliary characters are missing from the font: ĕ |                              |
|   The following auxiliary characters are missing from the font: ĭ |                              |
|   The following auxiliary characters are missing from the font: ŀ |                              |
|   The following auxiliary characters are missing from the font: ŏ |                              |
|   The following auxiliary characters are missing from the font: ŭ |                              | [code: warning-language-shaping]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Font has correct separator glyphs? (googlefonts/separator_glyphs)</summary>
    <div>


> U+2028 and U+2029 should be present; otherwise tofu is displayed. (whitespace_ink will check that they are empty)




Original proposal: [https://github.com/fonttools/fontspector/issues/93]





- ⚠️ **WARN** Missing separator glyph U+2028 [code: missing-separator-glyphs]
  
  


- ⚠️ **WARN** Missing separator glyph U+2029 [code: missing-separator-glyphs]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Ensure dotted circle glyph is present and can attach marks. (dotted_circle)</summary>
    <div>


> The dotted circle character (U+25CC) is inserted by shaping engines before mark glyphs which do not have an associated base, especially in the context of broken syllabic clusters.
> 
> For fonts containing combining marks, it is recommended that the dotted circle character be included so that these isolated marks can be displayed properly; for fonts supporting complex scripts, this should be considered mandatory.
> 
> Additionally, when a dotted circle glyph is present, it should be able to display all marks correctly, meaning that it should contain anchors for all attaching marks.
> 
> A fontmake filter can be used to automatically add a dotted_circle to a font:
> 
> fontmake --filter 'DottedCircleFilter(pre=True)' --filter '...'




Original proposal: [https://github.com/fonttools/fontbakery/issues/3600]





- ⚠️ **WARN** No dotted circle glyph present [code: missing-dotted-circle]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Are there any misaligned on-curve points? (outline_alignment_miss)</summary>
    <div>


> This check heuristically looks for on-curve points which are close to, but do not sit on, significant boundary coordinates. For example, a point which has a Y-coordinate of 1 or -1 might be a misplaced baseline point. As well as the baseline, here we also check for points near the x-height (but only for lowercase Latin letters), cap-height, ascender and descender Y coordinates.
> 
> Not all such misaligned curve points are a mistake, and sometimes the design may call for points in locations near the boundaries. As this check is liable to generate significant numbers of false positives, it will pass if there are more than 100 reported misalignments.




Original proposal: [https://github.com/fonttools/fontbakery/pull/3088]





- ⚠️ **WARN** The following glyphs have on-curve points which have potentially incorrect y coordinates:

* - Uhorn (U+01AF): X=423,Y=699 (should be at cap-height 700?)
* - comma (U+002C): X=146,Y=-2 (should be at baseline 0?)
* - semicolon (U+003B): X=147,Y=-2 (should be at baseline 0?)
* - uni1EE8 (U+1EE8): X=423,Y=699 (should be at cap-height 700?)
* - uni1EEA (U+1EEA): X=423,Y=699 (should be at cap-height 700?)
* - uni1EEC (U+1EEC): X=423,Y=699 (should be at cap-height 700?)
* - uni1EEE (U+1EEE): X=423,Y=699 (should be at cap-height 700?)
* - uni1EF0 (U+1EF0): X=423,Y=699 (should be at cap-height 700?)
* - quotesinglbase (U+201A): X=143,Y=-2 (should be at baseline 0?)
... and 2 others [code: found-misalignments]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Do any segments have colinear vectors? (outline_colinear_vectors)</summary>
    <div>


> This check looks for consecutive line segments which have the same angle. This normally happens if an outline point has been added by accident.
> 
> This check is not run for variable fonts, as they may legitimately have colinear vectors.




Original proposal: [https://github.com/fonttools/fontbakery/pull/3088]





- ⚠️ **WARN** The following glyphs have colinear vectors:

* X (U+0078): from (396.0, 0.0) to (376.0, 46.0) is colinear with segment from (376.0, 46.0) to (277.0, 350.0)
* X (U+0078): from (277.0, 350.0) to (376.0, 654.0) is colinear with segment from (376.0, 654.0) to (396.0, 700.0)
* X (U+0078): from (19.0, 700.0) to (39.0, 654.0) is colinear with segment from (39.0, 654.0) to (138.0, 350.0)
* X (U+0078): from (138.0, 350.0) to (39.0, 46.0) is colinear with segment from (39.0, 46.0) to (19.0, 0.0)
* K (U+006B): from (408.0, 0.0) to (388.0, 46.0) is colinear with segment from (388.0, 46.0) to (260.0, 350.0)
* K (U+006B): from (260.0, 350.0) to (388.0, 654.0) is colinear with segment from (388.0, 654.0) to (408.0, 700.0)
* uni0136 (U+0137): from (408.0, 0.0) to (388.0, 46.0) is colinear with segment from (388.0, 46.0) to (260.0, 350.0)
* uni0136 (U+0137): from (260.0, 350.0) to (388.0, 654.0) is colinear with segment from (388.0, 654.0) to (408.0, 700.0)
* section (U+00A7): from (340.0, 15.0) to (340.0, 350.0) is colinear with segment from (340.0, 350.0) to (340.0, 476.0) [code: found-colinear-vectors]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Are any segments inordinately short? (outline_short_segments)</summary>
    <div>


> This check looks for outline segments which seem particularly short (less than 0.6% of the overall path length).
> 
> This check is not run for variable fonts, as they may legitimately have short segments. As this check is liable to generate significant numbers of false positives, it will pass if there are more than 100 reported short segments.




Original proposal: [https://github.com/fonttools/fontbakery/pull/3088]





- ⚠️ **WARN** The following glyphs have short segments:

* M (U+006D) contains a short segment Line(Line { p0: (155.0, 318.0), p1: (172.0, 318.0) }) (length: 17.00, total outline: 4296.94)
* M (U+006D) contains a short segment Line(Line { p0: (391.0, 318.0), p1: (408.0, 318.0) }) (length: 17.00, total outline: 4296.94)
* M (U+006D) contains a short segment Line(Line { p0: (292.0, 263.0), p1: (271.0, 263.0) }) (length: 21.00, total outline: 4296.94)
* N (U+006E) contains a short segment Line(Line { p0: (165.0, 355.0), p1: (179.0, 355.0) }) (length: 14.00, total outline: 3412.01)
* N (U+006E) contains a short segment Line(Line { p0: (299.0, 345.0), p1: (286.0, 345.0) }) (length: 13.00, total outline: 3412.01)
* Ohorn (U+01A1) contains a short segment Cubic(CubicBez { p0: (351.0, 683.0), p1: (351.0, 680.0), p2: (349.0, 678.0), p3: (346.0, 678.0) }) (length: 7.96, total outline: 2303.23)
* Uhorn (U+01B0) contains a short segment Line(Line { p0: (358.0, 724.0), p1: (358.0, 705.0) }) (length: 19.00, total outline: 3548.47)
* Uhorn (U+01B0) contains a short segment Cubic(CubicBez { p0: (358.0, 705.0), p1: (358.0, 702.0), p2: (356.0, 700.0), p3: (353.0, 700.0) }) (length: 7.96, total outline: 3548.47)
* W (U+0077) contains a short segment Line(Line { p0: (306.0, 339.0), p1: (328.0, 339.0) }) (length: 22.00, total outline: 4374.90)
... and 44 others [code: found-short-segments]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Ensure fonts have ScriptLangTags declared on the 'meta' table. (googlefonts/meta/script_lang_tags)</summary>
    <div>


> The OpenType 'meta' table originated at Apple. Microsoft added it to OT with just two DataMap records:
> 
> - dlng: comma-separated ScriptLangTags that indicate which scripts,   or languages and scripts, with possible variants, the font is designed for.
> 
> - slng: comma-separated ScriptLangTags that indicate which scripts,   or languages and scripts, with possible variants, the font supports.
> 
> The slng structure is intended to describe which languages and scripts the font overall supports. For example, a Traditional Chinese font that also contains Latin characters, can indicate Hant,Latn, showing that it supports Hant, the Traditional Chinese variant of the Hani script, and it also supports the Latn script.
> 
> The dlng structure is far more interesting. A font may contain various glyphs, but only a particular subset of the glyphs may be truly "leading" in the design, while other glyphs may have been included for technical reasons. Such a Traditional Chinese font could only list Hant there, showing that it’s designed for Traditional Chinese, but the font would omit Latn, because the developers don’t think the font is really recommended for purely Latin-script use.
> 
> The tags used in the structures can comprise just script, or also language and script. For example, if a font has Bulgarian Cyrillic alternates in the locl feature for the cyrl BGR OT languagesystem, it could also indicate in dlng explicitly that it supports bul-Cyrl. (Note that the scripts and languages in meta use the ISO language and script codes, not the OpenType ones).
> 
> This check ensures that the font has the meta table containing the slng and dlng structures.
> 
> All families in the Google Fonts collection should contain the 'meta' table. Windows 10 already uses it when deciding on which fonts to fall back to. The Google Fonts API and also other environments could use the data for smarter filtering. Most importantly, those entries should be added to the Noto fonts.
> 
> In the font making process, some environments store this data in external files already. But the meta table provides a convenient way to store this inside the font file, so some tools may add the data, and unrelated tools may read this data. This makes the solution much more portable and universal.




Original proposal: [https://github.com/fonttools/fontbakery/issues/3349]





- ⚠️ **WARN** This font file does not have a 'meta' table. [code: lacks-meta-table]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Checking OS/2 achVendID. (googlefonts/vendor_id)</summary>
    <div>


> Microsoft keeps a list of font vendors and their respective contact info. This list is updated regularly and is indexed by a 4-char "Vendor ID" which is stored in the achVendID field of the OS/2 table.
> 
> Registering your ID is not mandatory, but it is a good practice since some applications may display the type designer / type foundry contact info on some dialog and also because that info will be visible on Microsoft's website:
> 
> https://docs.microsoft.com/en-us/typography/vendors/
> 
> This check verifies whether or not a given font's vendor ID is registered in that list or if it has some of the default values used by the most common font editors.
> 
> Each new FontBakery release includes a cached copy of that list of vendor IDs. If you registered recently, you're safe to ignore warnings emitted by this check, since your ID will soon be included in one of our upcoming releases.




Original proposal: [https://github.com/fonttools/fontbakery/issues/3943, https://github.com/fonttools/fontbakery/issues/4829]





- ⚠️ **WARN** OS/2 VendorID value 'NONE' is not yet recognized.
If you registered it recently, then it's safe to ignore this warning message. Otherwise, you should set it to your own unique 4 character code, and register it with Microsoft at https://www.microsoft.com/typography/links/vendorlist.aspx
 [code: unknown]
  
  

</div>
</details>


</div>
</details>


<details><summary>[11] fonts/otf/HueCitadelDisplay-Light.otf</summary>
<div>


<details>
    <summary>🔥 <b>FAIL</b> Does the number of glyphs in the hmtx table match the maxp and cff table? (opentype/hmtx_cff_num_glyphs)</summary>
    <div>


> OpenType fonts that include CFF data must set numberOfHMetrics equal to the number of glyphs in the font and therefore cannot use the “repeat last width” optimization normally available within the 'hmtx' table.




Original proposal: [https://github.com/Monotype/fontspector/issues/15, https://learn.microsoft.com/en-us/typography/opentype/spec/recom#hmtx-table]





- 🔥 **FAIL** Mismatch in number of glyphs between the "hmtx" table and the "cff" table. [code: mismatch-number-of-glyphs-hmtx-cff]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Check that OS/2 fsSelection WWS bit is set correctly. (opentype/fsselection_wws)</summary>
    <div>


> According to the OpenType specification, OS/2.fsSelection bit 8 (WWS) should be set if the font has name table strings consistent with a weight/width/slope family without requiring use of name IDs 21 and 22.
> 
> Conversely, if name IDs 21 and 22 are present (indicating the font names are not WWS-conformant), the WWS bit should not be set.




Original proposal: [https://github.com/fonttools/fontspector/issues/577]





- ⚠️ **WARN** OS/2 fsSelection WWS bit is not set, and the font does not have name IDs 21/22 (WWS Family/Subfamily). If the font's naming is WWS-conformant, the WWS bit should be set. [code: no-wws-without-wws-names]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Check math signs have the same width. (math_signs_width)</summary>
    <div>


> #,         It is a common practice to have math signs sharing the same width         (preferably the same width as tabular figures accross the entire font family).
> 
> This probably comes from the will to avoid additional tabular math signs knowing that their design can easily share the same width.




Original proposal: [https://github.com/fonttools/fontbakery/issues/3832]





- ⚠️ **WARN** The most common width is 406 among a set of 7  math glyphs.
The following math glyphs have a different width, though:
width=372: greater, less [code: width-outliers]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Ensure indic fonts have the Indian Rupee Sign glyph. (rupee)</summary>
    <div>


> Per Bureau of Indian Standards every font supporting one of the official Indian languages needs to include Unicode Character “₹” (U+20B9) Indian Rupee Sign.




Original proposal: [https://github.com/fonttools/fontbakery/issues/2967]





- ⚠️ **WARN** Font is missing the Indian Rupee Sign glyph. Please add a glyph for Indian Rupee Sign (₹) at codepoint U+20B9. [code: missing-rupee]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Shapes languages in all GF glyphsets. (googlefonts/glyphsets/shape_languages)</summary>
    <div>


> This check uses a heuristic to determine which GF glyphsets a font supports. Then it checks the font for correct shaping behaviour for all languages in those glyphsets.




Original proposal: [https://github.com/googlefonts/fontbakery/issues/4147]





- ⚠️ **WARN** Warning language shaping:

| Message                                                           | Languages                    |
|-------------------------------------------------------------------|------------------------------|
| Auxiliary orthography codepoints:                                 | * fr_Latn (French)           |
|   The following auxiliary characters are missing from the font: Ǔ |                              |
|   The following auxiliary characters are missing from the font: ſ |                              |
|   The following auxiliary characters are missing from the font: ǔ |                              |
| Auxiliary orthography codepoints:                                 | * de_Latn (German)           |
|   The following auxiliary characters are missing from the font: Ĕ |                              |
|   The following auxiliary characters are missing from the font: Ĭ |                              |
|   The following auxiliary characters are missing from the font: Ŏ |                              |
|   The following auxiliary characters are missing from the font: Ŭ |                              |
|   The following auxiliary characters are missing from the font: ĕ |                              |
|   The following auxiliary characters are missing from the font: ĭ |                              |
|   The following auxiliary characters are missing from the font: ŏ |                              |
|   The following auxiliary characters are missing from the font: ſ |                              |
|   The following auxiliary characters are missing from the font: ŭ |                              |
| Auxiliary orthography codepoints:                                 | * lt_Latn (Lithuanian)       |
|   Shaper didn't attach gid28 to gid176 when shaping the text 'Ą́'  |                              |
|   Shaper didn't attach gid31 to gid176 when shaping the text 'Ą̃'  |                              |
|   Shaper didn't attach gid28 to gid183 when shaping the text 'Ę́'  |                              |
|   Shaper didn't attach gid31 to gid183 when shaping the text 'Ę̃'  |                              |
|   Shaper didn't attach gid28 to gid182 when shaping the text 'Ė́'  |                              |
|   Shaper didn't attach gid31 to gid182 when shaping the text 'Ė̃'  |                              |
|   Shaper didn't attach gid28 to gid190 when shaping the text 'İ́'  |                              |
|   Shaper didn't attach gid28 to gid190 when shaping the text 'İ́'  |                              |
|   Shaper didn't attach gid29 to gid190 when shaping the text 'İ̀'  |                              |
|   Shaper didn't attach gid29 to gid190 when shaping the text 'İ̀'  |                              |
|   Shaper didn't attach gid31 to gid190 when shaping the text 'İ̃'  |                              |
|   Shaper didn't attach gid31 to gid190 when shaping the text 'İ̃'  |                              |
|   Shaper didn't attach gid28 to gid189 when shaping the text 'Į́'  |                              |
|   Shaper didn't attach gid265 to gid189 when shaping the text 'Į̇́' |                              |
|   Shaper didn't attach gid28 to gid265 when shaping the text 'Į̇́'  |                              |
|   Shaper didn't attach gid31 to gid189 when shaping the text 'Į̃'  |                              |
|   Shaper didn't attach gid265 to gid189 when shaping the text 'Į̇̃' |                              |
|   Shaper didn't attach gid31 to gid265 when shaping the text 'Į̇̃'  |                              |
|   Shaper didn't attach gid28 to gid208 when shaping the text 'Ų́'  |                              |
|   Shaper didn't attach gid31 to gid208 when shaping the text 'Ų̃'  |                              |
|   Shaper didn't attach gid28 to gid205 when shaping the text 'Ū́'  |                              |
|   Shaper didn't attach gid31 to gid205 when shaping the text 'Ū̃'  |                              |
|   Shaper didn't attach gid28 to gid176 when shaping the text 'ą́'  |                              |
|   Shaper didn't attach gid31 to gid176 when shaping the text 'ą̃'  |                              |
|   Shaper didn't attach gid28 to gid183 when shaping the text 'ę́'  |                              |
|   Shaper didn't attach gid31 to gid183 when shaping the text 'ę̃'  |                              |
|   Shaper didn't attach gid28 to gid182 when shaping the text 'ė́'  |                              |
|   Shaper didn't attach gid31 to gid182 when shaping the text 'ė̃'  |                              |
|   Shaper didn't attach gid28 to gid190 when shaping the text 'i̇́'  |                              |
|   Shaper didn't attach gid29 to gid190 when shaping the text 'i̇̀'  |                              |
|   Shaper didn't attach gid31 to gid190 when shaping the text 'i̇̃'  |                              |
|   Shaper didn't attach gid28 to gid189 when shaping the text 'į́'  |                              |
|   Shaper didn't attach gid265 to gid189 when shaping the text 'į̇́' |                              |
|   Shaper didn't attach gid28 to gid265 when shaping the text 'į̇́'  |                              |
|   Shaper didn't attach gid31 to gid189 when shaping the text 'į̃'  |                              |
|   Shaper didn't attach gid265 to gid189 when shaping the text 'į̇̃' |                              |
|   Shaper didn't attach gid31 to gid265 when shaping the text 'į̇̃'  |                              |
|   Shaper didn't attach gid28 to gid208 when shaping the text 'ų́'  |                              |
|   Shaper didn't attach gid31 to gid208 when shaping the text 'ų̃'  |                              |
|   Shaper didn't attach gid28 to gid205 when shaping the text 'ū́'  |                              |
|   Shaper didn't attach gid31 to gid205 when shaping the text 'ū̃'  |                              |
| Auxiliary orthography codepoints:                                 | * en_Latn (English)          |
|   The following auxiliary characters are missing from the font: Ĕ |                              |
|   The following auxiliary characters are missing from the font: Ĭ |                              |
|   The following auxiliary characters are missing from the font: Ŏ |                              |
|   The following auxiliary characters are missing from the font: Ŭ |                              |
|   The following auxiliary characters are missing from the font: ĕ |                              |
|   The following auxiliary characters are missing from the font: ĭ |                              |
|   The following auxiliary characters are missing from the font: ŏ |                              |
|   The following auxiliary characters are missing from the font: ŭ |                              |
|   The following auxiliary characters are missing from the font: ʻ |                              |
| Auxiliary orthography codepoints:                                 | * nb_Latn (Norwegian Bokmål) |
|   The following auxiliary characters are missing from the font: Ǎ |                              |
|   The following auxiliary characters are missing from the font: Ŋ |                              |
|   The following auxiliary characters are missing from the font: Ŧ |                              |
|   The following auxiliary characters are missing from the font: ǎ |                              |
|   The following auxiliary characters are missing from the font: ŋ |                              |
|   The following auxiliary characters are missing from the font: ŧ |                              |
| Auxiliary orthography codepoints:                                 | * ca_Latn (Catalan)          |
|   The following auxiliary characters are missing from the font: Ĕ |                              |
|   The following auxiliary characters are missing from the font: Ĭ |                              |
|   The following auxiliary characters are missing from the font: Ŀ |                              |
|   The following auxiliary characters are missing from the font: Ŏ |                              |
|   The following auxiliary characters are missing from the font: Ŭ |                              |
|   The following auxiliary characters are missing from the font: ĕ |                              |
|   The following auxiliary characters are missing from the font: ĭ |                              |
|   The following auxiliary characters are missing from the font: ŀ |                              |
|   The following auxiliary characters are missing from the font: ŏ |                              |
|   The following auxiliary characters are missing from the font: ŭ |                              |
| Auxiliary orthography codepoints:                                 | * da_Latn (Danish)           |
|   The following auxiliary characters are missing from the font: Ǿ |                              |
|   The following auxiliary characters are missing from the font: ǿ |                              |
| Auxiliary orthography codepoints:                                 | * fi_Latn (Finnish)          |
|   The following auxiliary characters are missing from the font: Ǧ |                              |
|   The following auxiliary characters are missing from the font: Ǥ |                              |
|   The following auxiliary characters are missing from the font: Ȟ |                              |
|   The following auxiliary characters are missing from the font: Ǩ |                              |
|   The following auxiliary characters are missing from the font: Ŋ |                              |
|   The following auxiliary characters are missing from the font: Ŝ |                              |
|   The following auxiliary characters are missing from the font: Ŧ |                              |
|   The following auxiliary characters are missing from the font: Ʒ |                              |
|   The following auxiliary characters are missing from the font: Ǯ |                              |
|   The following auxiliary characters are missing from the font: ǧ |                              |
|   The following auxiliary characters are missing from the font: ǥ |                              |
|   The following auxiliary characters are missing from the font: ȟ |                              |
|   The following auxiliary characters are missing from the font: ǩ |                              |
|   The following auxiliary characters are missing from the font: ŋ |                              |
|   The following auxiliary characters are missing from the font: ŝ |                              |
|   The following auxiliary characters are missing from the font: ŧ |                              |
|   The following auxiliary characters are missing from the font: ʒ |                              |
|   The following auxiliary characters are missing from the font: ǯ |                              |
| Auxiliary orthography codepoints:                                 | * nl_Latn (Dutch)            |
|   The following auxiliary characters are missing from the font: Ĳ |                              |
|   The following auxiliary characters are missing from the font: ĳ |                              |
| Auxiliary orthography codepoints:                                 | * cs_Latn (Czech)            |
|   The following auxiliary characters are missing from the font: Ĕ | * cy_Latn (Welsh)            |
|   The following auxiliary characters are missing from the font: Ĭ | * es_Latn (Spanish)          |
|   The following auxiliary characters are missing from the font: Ŏ | * hu_Latn (Hungarian)        |
|   The following auxiliary characters are missing from the font: Ŭ | * pt_Latn (Portuguese)       |
|   The following auxiliary characters are missing from the font: ĕ | * sk_Latn (Slovak)           |
|   The following auxiliary characters are missing from the font: ĭ | * tr_Latn (Turkish)          |
|   The following auxiliary characters are missing from the font: ŏ |                              |
|   The following auxiliary characters are missing from the font: ŭ |                              | [code: warning-language-shaping]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Font has correct separator glyphs? (googlefonts/separator_glyphs)</summary>
    <div>


> U+2028 and U+2029 should be present; otherwise tofu is displayed. (whitespace_ink will check that they are empty)




Original proposal: [https://github.com/fonttools/fontspector/issues/93]





- ⚠️ **WARN** Missing separator glyph U+2028 [code: missing-separator-glyphs]
  
  


- ⚠️ **WARN** Missing separator glyph U+2029 [code: missing-separator-glyphs]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Ensure dotted circle glyph is present and can attach marks. (dotted_circle)</summary>
    <div>


> The dotted circle character (U+25CC) is inserted by shaping engines before mark glyphs which do not have an associated base, especially in the context of broken syllabic clusters.
> 
> For fonts containing combining marks, it is recommended that the dotted circle character be included so that these isolated marks can be displayed properly; for fonts supporting complex scripts, this should be considered mandatory.
> 
> Additionally, when a dotted circle glyph is present, it should be able to display all marks correctly, meaning that it should contain anchors for all attaching marks.
> 
> A fontmake filter can be used to automatically add a dotted_circle to a font:
> 
> fontmake --filter 'DottedCircleFilter(pre=True)' --filter '...'




Original proposal: [https://github.com/fonttools/fontbakery/issues/3600]





- ⚠️ **WARN** No dotted circle glyph present [code: missing-dotted-circle]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Are there any misaligned on-curve points? (outline_alignment_miss)</summary>
    <div>


> This check heuristically looks for on-curve points which are close to, but do not sit on, significant boundary coordinates. For example, a point which has a Y-coordinate of 1 or -1 might be a misplaced baseline point. As well as the baseline, here we also check for points near the x-height (but only for lowercase Latin letters), cap-height, ascender and descender Y coordinates.
> 
> Not all such misaligned curve points are a mistake, and sometimes the design may call for points in locations near the boundaries. As this check is liable to generate significant numbers of false positives, it will pass if there are more than 100 reported misalignments.




Original proposal: [https://github.com/fonttools/fontbakery/pull/3088]





- ⚠️ **WARN** The following glyphs have on-curve points which have potentially incorrect y coordinates:

* - comma (U+002C): X=126,Y=-2 (should be at baseline 0?)
* - semicolon (U+003B): X=127,Y=-2 (should be at baseline 0?)
* - quotesinglbase (U+201A): X=122,Y=-2 (should be at baseline 0?)
* - quotedblbase (U+201E): X=252,Y=-2 (should be at baseline 0?)
* - quotedblbase (U+201E): X=122,Y=-2 (should be at baseline 0?) [code: found-misalignments]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Do any segments have colinear vectors? (outline_colinear_vectors)</summary>
    <div>


> This check looks for consecutive line segments which have the same angle. This normally happens if an outline point has been added by accident.
> 
> This check is not run for variable fonts, as they may legitimately have colinear vectors.




Original proposal: [https://github.com/fonttools/fontbakery/pull/3088]





- ⚠️ **WARN** The following glyphs have colinear vectors:

* R (U+0072): from (395.0, 0.0) to (377.0, 46.0) is colinear with segment from (377.0, 46.0) to (313.0, 232.0)
* X (U+0078): from (378.0, 0.0) to (361.0, 46.0) is colinear with segment from (361.0, 46.0) to (247.0, 350.0)
* X (U+0078): from (247.0, 350.0) to (361.0, 654.0) is colinear with segment from (361.0, 654.0) to (378.0, 700.0)
* X (U+0078): from (18.0, 700.0) to (35.0, 654.0) is colinear with segment from (35.0, 654.0) to (149.0, 350.0)
* X (U+0078): from (149.0, 350.0) to (35.0, 46.0) is colinear with segment from (35.0, 46.0) to (18.0, 0.0)
* Y (U+0079): from (241.0, 270.0) to (367.0, 654.0) is colinear with segment from (367.0, 654.0) to (384.0, 700.0)
* Y (U+0079): from (16.0, 700.0) to (33.0, 654.0) is colinear with segment from (33.0, 654.0) to (159.0, 270.0)
* uni00DD (U+00FD): from (241.0, 270.0) to (367.0, 654.0) is colinear with segment from (367.0, 654.0) to (384.0, 700.0)
* uni00DD (U+00FD): from (16.0, 700.0) to (33.0, 654.0) is colinear with segment from (33.0, 654.0) to (159.0, 270.0)
... and 21 others [code: found-colinear-vectors]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Ensure fonts have ScriptLangTags declared on the 'meta' table. (googlefonts/meta/script_lang_tags)</summary>
    <div>


> The OpenType 'meta' table originated at Apple. Microsoft added it to OT with just two DataMap records:
> 
> - dlng: comma-separated ScriptLangTags that indicate which scripts,   or languages and scripts, with possible variants, the font is designed for.
> 
> - slng: comma-separated ScriptLangTags that indicate which scripts,   or languages and scripts, with possible variants, the font supports.
> 
> The slng structure is intended to describe which languages and scripts the font overall supports. For example, a Traditional Chinese font that also contains Latin characters, can indicate Hant,Latn, showing that it supports Hant, the Traditional Chinese variant of the Hani script, and it also supports the Latn script.
> 
> The dlng structure is far more interesting. A font may contain various glyphs, but only a particular subset of the glyphs may be truly "leading" in the design, while other glyphs may have been included for technical reasons. Such a Traditional Chinese font could only list Hant there, showing that it’s designed for Traditional Chinese, but the font would omit Latn, because the developers don’t think the font is really recommended for purely Latin-script use.
> 
> The tags used in the structures can comprise just script, or also language and script. For example, if a font has Bulgarian Cyrillic alternates in the locl feature for the cyrl BGR OT languagesystem, it could also indicate in dlng explicitly that it supports bul-Cyrl. (Note that the scripts and languages in meta use the ISO language and script codes, not the OpenType ones).
> 
> This check ensures that the font has the meta table containing the slng and dlng structures.
> 
> All families in the Google Fonts collection should contain the 'meta' table. Windows 10 already uses it when deciding on which fonts to fall back to. The Google Fonts API and also other environments could use the data for smarter filtering. Most importantly, those entries should be added to the Noto fonts.
> 
> In the font making process, some environments store this data in external files already. But the meta table provides a convenient way to store this inside the font file, so some tools may add the data, and unrelated tools may read this data. This makes the solution much more portable and universal.




Original proposal: [https://github.com/fonttools/fontbakery/issues/3349]





- ⚠️ **WARN** This font file does not have a 'meta' table. [code: lacks-meta-table]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Checking OS/2 achVendID. (googlefonts/vendor_id)</summary>
    <div>


> Microsoft keeps a list of font vendors and their respective contact info. This list is updated regularly and is indexed by a 4-char "Vendor ID" which is stored in the achVendID field of the OS/2 table.
> 
> Registering your ID is not mandatory, but it is a good practice since some applications may display the type designer / type foundry contact info on some dialog and also because that info will be visible on Microsoft's website:
> 
> https://docs.microsoft.com/en-us/typography/vendors/
> 
> This check verifies whether or not a given font's vendor ID is registered in that list or if it has some of the default values used by the most common font editors.
> 
> Each new FontBakery release includes a cached copy of that list of vendor IDs. If you registered recently, you're safe to ignore warnings emitted by this check, since your ID will soon be included in one of our upcoming releases.




Original proposal: [https://github.com/fonttools/fontbakery/issues/3943, https://github.com/fonttools/fontbakery/issues/4829]





- ⚠️ **WARN** OS/2 VendorID value 'NONE' is not yet recognized.
If you registered it recently, then it's safe to ignore this warning message. Otherwise, you should set it to your own unique 4 character code, and register it with Microsoft at https://www.microsoft.com/typography/links/vendorlist.aspx
 [code: unknown]
  
  

</div>
</details>


</div>
</details>


<details><summary>[3] fonts/otf</summary>
<div>


<details>
    <summary>🔥 <b>FAIL</b> Fonts have consistent underline thickness? (opentype/family/underline_thickness)</summary>
    <div>


> Dave C Lemon (Adobe Type Team) recommends setting the underline thickness to be consistent across the family.
> 
> If thicknesses are not family consistent, words set on the same line which have different styles look strange.




Original proposal: [https://github.com/fonttools/fontbakery/issues/4829]





- 🔥 **FAIL** Underline thickness is inconsistent. Detected underline thickness values are:

* fonts/otf/HueCitadelDisplay-Bold.otf: 80
* fonts/otf/HueCitadelDisplay-Light.otf: 50
* fonts/otf/HueCitadelDisplay-Regular.otf: 63
 [code: inconsistent-underline-thickness]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Ensure Fonts have 'ital' STAT axis. (opentype/STAT/ital_axis)</summary>
    <div>


> Check that related Upright and Italic have an 'ital' axis in the STAT table.
> 
> Since the STAT table can be used to create new instances, it is important to ensure that such an 'ital' axis be the last one declared in the STAT table so that the eventual naming of new instances follows the subfamily traditional scheme (RIBBI / WWS) where "Italic" is always last.
> 
> The 'ital' axis should also be strictly boolean, only accepting values of 0 (for Uprights) or 1 (for Italics). This usually works as a mechanism for selecting between two linked variable font files.
> 
> Also, the axis value name for uprights must be set as elidable.




Original proposal: [https://github.com/fonttools/fontbakery/issues/2934, https://github.com/fonttools/fontbakery/issues/3668, https://github.com/fonttools/fontbakery/issues/3669]





- ⚠️ **WARN** Static font is missing the 'STAT' table. [code: no-stat-table]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Check for codepoints not covered by METADATA subsets. (googlefonts/metadata/unreachable_subsetting)</summary>
    <div>


> This check ensures that all encoded glyphs in the font are covered by a subset declared in the METADATA.pb. Google Fonts splits the font into a set of subset fonts based on the contents of the `subsets` field and the subset definitions in the `glyphsets` repository.
> 
> Any encoded glyphs which are not by any of these subset definitions will not be served in the subsetted fonts, and so will be unreachable to the end user.




Original proposal: [https://github.com/fonttools/fontbakery/issues/4097 and https://github.com/fonttools/fontbakery/pull/4273]





- ⚠️ **WARN** fonts/otf/HueCitadelDisplay-Bold.otf: The following codepoints supported by the font are not covered by any subsets defined in the font's metadata file, and will never be served. You can solve this by either manually adding additional subset declarations to METADATA.pb, or by editing the glyphset definitions.

* U+02D8 BREVE: try adding one of: canadian-aboriginal, yi
* U+02D9 DOT ABOVE: try adding one of: yi, canadian-aboriginal
* U+02DB OGONEK: try adding one of: canadian-aboriginal, yi
* U+0302 COMBINING CIRCUMFLEX ACCENT: try adding one of: tifinagh, math, cherokee, coptic
* U+0306 COMBINING BREVE: try adding one of: tifinagh, old-permic
* U+0307 COMBINING DOT ABOVE: try adding one of: old-permic, hebrew, duployan, malayalam, tifinagh, todhri, math, tai-le, coptic, syriac, canadian-aboriginal
* U+030A COMBINING RING ABOVE: try adding one of: duployan, syriac
* U+030B COMBINING DOUBLE ACUTE ACCENT: try adding one of: cherokee, osage
* U+030C COMBINING CARON: try adding one of: tai-le, cherokee
... and 9 others

Or you can add the above codepoints to one of the subsets supported by the font: latin-ext, latin, vietnamese [code: unreachable-subsetting]
  
  


- ⚠️ **WARN** fonts/otf/HueCitadelDisplay-Light.otf: The following codepoints supported by the font are not covered by any subsets defined in the font's metadata file, and will never be served. You can solve this by either manually adding additional subset declarations to METADATA.pb, or by editing the glyphset definitions.

* U+02D8 BREVE: try adding one of: canadian-aboriginal, yi
* U+02D9 DOT ABOVE: try adding one of: yi, canadian-aboriginal
* U+02DB OGONEK: try adding one of: canadian-aboriginal, yi
* U+0302 COMBINING CIRCUMFLEX ACCENT: try adding one of: tifinagh, math, cherokee, coptic
* U+0306 COMBINING BREVE: try adding one of: tifinagh, old-permic
* U+0307 COMBINING DOT ABOVE: try adding one of: old-permic, hebrew, duployan, malayalam, tifinagh, todhri, math, tai-le, coptic, syriac, canadian-aboriginal
* U+030A COMBINING RING ABOVE: try adding one of: duployan, syriac
* U+030B COMBINING DOUBLE ACUTE ACCENT: try adding one of: cherokee, osage
* U+030C COMBINING CARON: try adding one of: tai-le, cherokee
... and 9 others

Or you can add the above codepoints to one of the subsets supported by the font: latin-ext, latin, vietnamese [code: unreachable-subsetting]
  
  


- ⚠️ **WARN** fonts/otf/HueCitadelDisplay-Regular.otf: The following codepoints supported by the font are not covered by any subsets defined in the font's metadata file, and will never be served. You can solve this by either manually adding additional subset declarations to METADATA.pb, or by editing the glyphset definitions.

* U+02D8 BREVE: try adding one of: canadian-aboriginal, yi
* U+02D9 DOT ABOVE: try adding one of: yi, canadian-aboriginal
* U+02DB OGONEK: try adding one of: canadian-aboriginal, yi
* U+0302 COMBINING CIRCUMFLEX ACCENT: try adding one of: tifinagh, math, cherokee, coptic
* U+0306 COMBINING BREVE: try adding one of: tifinagh, old-permic
* U+0307 COMBINING DOT ABOVE: try adding one of: old-permic, hebrew, duployan, malayalam, tifinagh, todhri, math, tai-le, coptic, syriac, canadian-aboriginal
* U+030A COMBINING RING ABOVE: try adding one of: duployan, syriac
* U+030B COMBINING DOUBLE ACUTE ACCENT: try adding one of: cherokee, osage
* U+030C COMBINING CARON: try adding one of: tai-le, cherokee
... and 9 others

Or you can add the above codepoints to one of the subsets supported by the font: latin-ext, latin, vietnamese [code: unreachable-subsetting]
  
  

</div>
</details>


</div>
</details>






### Summary

| 🔥 FAIL | ⚠️ WARN | ℹ️ INFO | ✅ PASS | ⏩ SKIP | 
| ---|---|---|---|---|
| 5 | 39 | 22 | 278 | 251 | 
| 1% | 7% | 4% | 47% | 42% | 



