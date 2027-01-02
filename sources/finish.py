"""Last step of build.sh: the settings fontmake does not write, and the web files.
 - variable fonts: a STAT table that names the five weights
 - all fonts: the script they are made for
 - TrueType fonts: gasp and prep for fonts without hints, as Google Fonts asks (smooth drawing at every size)
 - WOFF2 files for the web, and the folders of the release: ttf, otf, webfonts, variable"""
import sys
from pathlib import Path
from fontTools.otlLib.builder import buildStatTable
from fontTools.ttLib import TTFont, newTable
from fontTools.ttLib.tables.ttProgram import Program

out = Path(sys.argv[1])
STAT = [dict(tag="wght", name="Weight", values=[
    dict(value=300, name="Light"),
    dict(value=400, name="Regular", flags=2, linkedValue=700),
    dict(value=500, name="Medium"),
    dict(value=600, name="SemiBold"),
    dict(value=700, name="Bold"),
])]


def unhinted(font):
    gasp = font["gasp"] = newTable("gasp")
    gasp.gaspRange = {0xFFFF: 15}
    prep = font["prep"] = newTable("prep")
    prep.program = Program()
    prep.program.fromAssembly(["PUSHW[]", "511", "SCANCTRL[]", "PUSHB[]", "4", "SCANTYPE[]"])
    font["head"].flags |= 1 << 3


def languages(font):
    """Made for Latin script, which includes Vietnamese."""
    font["meta"] = newTable("meta")
    font["meta"].data = {"dlng": "Latn", "slng": "Latn"}


def web(font, path):
    font.flavor = "woff2"
    font.save(path)


for folder in ("ttf", "otf", "webfonts"):
    (out / folder).mkdir(exist_ok=True)
for path in sorted((out / "static").iterdir()):
    font = TTFont(path, recalcTimestamp=False)
    languages(font)
    if path.suffix == ".ttf":
        unhinted(font)
    font.save(out / path.suffix[1:] / path.name)
    if path.suffix == ".otf":      # the cubic outlines make the smaller web files
        web(font, out / "webfonts" / (path.stem + ".woff2"))
    path.unlink()
(out / "static").rmdir()

for suffix in (".ttf", ".otf"):
    path = out / "variable" / ("HueCitadelDisplay[wght]" + suffix)
    font = TTFont(path, recalcTimestamp=False)
    languages(font)
    buildStatTable(font, STAT, elidedFallbackName=2, macNames=False)
    if suffix == ".ttf":
        unhinted(font)
        font.save(path)
    else:
        path.unlink()
        web(font, path.with_suffix(".woff2"))
print("Built", len([p for p in out.rglob("*") if p.is_file()]), "fonts in", out.resolve())
