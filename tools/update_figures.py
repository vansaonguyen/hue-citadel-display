"""Build 1.016 from 1.015 using the approved figures from Equal width figures.html.

The selected HCD outlines are recorded in sources/figures-1.016.json and
verified against the immutable 1.015 baseline in Git commit 2102002.
This patch does not recover the original full-family generating sources.
"""
from io import BytesIO
import json
from pathlib import Path
import subprocess

from fontTools.misc.psCharStrings import T2CharString
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[1]
BASELINE = "2102002"
VERSION = "1.016"
REFERENCE = json.loads((ROOT / "sources/figures-1.016.json").read_text())


def baseline(path):
    data = subprocess.check_output(["git", "show", f"{BASELINE}:{path}"], cwd=ROOT)
    return TTFont(BytesIO(data), recalcTimestamp=False)


def patch(font):
    top = font["CFF2" if "CFF2" in font else "CFF "].cff.topDictIndex[0]
    for target in ("one", "four"):
        alternate = target + ".tf"
        source = top.CharStrings[alternate]
        source.decompile()
        top.CharStrings[target] = T2CharString(program=list(source.program), private=source.private, globalSubrs=source.globalSubrs)
        font["hmtx"][target] = font["hmtx"][alternate]
        if "HVAR" in font:
            for map_name in ("AdvWidthMap", "LsbMap", "RsbMap"):
                mapping = getattr(font["HVAR"].table, map_name, None)
                if mapping is not None:
                    mapping.mapping[target] = mapping.mapping[alternate]
    font["head"].fontRevision = float(VERSION)
    for record in font["name"].names:
        if record.nameID in (3, 5):
            record.string = record.toUnicode().replace("1.015", VERSION).encode(record.getEncoding())
    if "CFF " in font:
        top.version = VERSION


for weight in ("Light", "Regular", "Bold"):
    path = f"fonts/otf/HueCitadelDisplay-{weight}.otf"
    font = baseline(path)
    glyphs = font.getGlyphSet()
    for name, approved in REFERENCE["glyphs"][weight].items():
        recording = DecomposingRecordingPen(glyphs)
        glyphs[name].draw(recording)
        assert json.loads(json.dumps(recording.value)) == approved["outline"], (weight, name)
        assert glyphs[name].width == approved["advance"], (weight, name)
    patch(font)
    font.save(ROOT / path)
    font.flavor = "woff2"
    font.save(ROOT / f"fonts/webfonts/HueCitadelDisplay-{weight}.woff2")

path = "fonts/variable/HueCitadelDisplay[wght].woff2"
font = baseline(path)
patch(font)
font.save(ROOT / path)
print("Built 1.016 from the approved HCD figures: footed 1 and long-terminal 4 are defaults.")
