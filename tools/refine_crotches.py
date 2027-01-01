"""Build 1.019: adjust Y/M/W/V crotches to the supplied white reference.

Reads immutable 1.018 exports from Git commit 7a06b8b. A stays an alignment
reference. Propagates Y/W edits to accents and yen, preserving all metrics.
"""
from io import BytesIO
from pathlib import Path
import subprocess
import unicodedata

from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.ttLib import TTFont
from fontTools.varLib.cff import CFF2CharStringMergePen
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.varLib.models import VariationModel

ROOT = Path(__file__).resolve().parents[1]
VERSION = "1.019"
# Bold targets in font units: A's inner counter floor is y=252.
BOLD_BEFORE = {"Y": 494, "M": 389, "W": 284, "V": 290}
BOLD_TARGET = {"Y": 464, "M": 416, "W": 252, "V": 252}
POINTS = {"Y": (8, 9), "M": (19, 20), "W": (6, 7), "V": (9, 10)}


def baseline(path):
    data = subprocess.check_output(["git", "show", f"7a06b8b:{path}"], cwd=ROOT)
    return TTFont(BytesIO(data), recalcTimestamp=False)


def record(font, name):
    glyphs = font.getGlyphSet()
    pen = DecomposingRecordingPen(glyphs)
    glyphs[name].draw(pen)
    return pen


def affected(font):
    result = {}
    for cp, name in font.getBestCmap().items():
        base = unicodedata.normalize("NFD", chr(cp))[0].upper()
        if base in POINTS:
            result[name] = base
    for name in font.getGlyphOrder():
        if name.startswith("yen"):
            result[name] = "Y"
    return result


def revised(font, name, base):
    y_outline = record(font, "Y").value
    # Scale optical corrections with actual stem thickness, rather than
    # forcing the Bold depths onto the much lighter masters.
    strength = (y_outline[3][1][0][0] - y_outline[14][1][0][0]) / 146
    base_outline = record(font, base).value
    first, second = POINTS[base]
    old_y = base_outline[first][1][0][1]
    assert base_outline[second][1][0][1] == old_y
    delta = round((BOLD_TARGET[base] - BOLD_BEFORE[base]) * strength)
    original = record(font, name)
    result = DecomposingRecordingPen(font.getGlyphSet())
    changed = 0
    for op, points in original.value:
        new_points = []
        for x, y in points:
            if y == old_y:
                y += delta
                changed += 1
            new_points.append((x, y))
        getattr(result, op)(*new_points)
    assert changed == 2, (name, base, old_y, changed)
    return result


def revise_version(font):
    font["head"].fontRevision = float(VERSION)
    for record in font["name"].names:
        if record.nameID in (3, 5):
            record.string = record.toUnicode().replace("1.018", VERSION).encode(record.getEncoding())
    if "CFF " in font:
        font["CFF "].cff.topDictIndex[0].version = VERSION


for weight in ("Light", "Regular", "Bold"):
    path = f"fonts/otf/HueCitadelDisplay-{weight}.otf"
    font = baseline(path)
    # Capture every replacement before mutating the base glyphs.
    recordings = {name: revised(font, name, base) for name, base in affected(font).items()}
    top = font["CFF "].cff.topDictIndex[0]
    for name, recording in recordings.items():
        original = top.CharStrings[name]
        pen = T2CharStringPen(font["hmtx"][name][0] - getattr(original.private, "nominalWidthX", 0), font.getGlyphSet())
        recording.replay(pen)
        top.CharStrings[name] = pen.getCharString(private=original.private, globalSubrs=original.globalSubrs)
    revise_version(font)
    font.save(ROOT / path)
    font.flavor = "woff2"
    font.save(ROOT / f"fonts/webfonts/HueCitadelDisplay-{weight}.woff2")

path = "fonts/variable/HueCitadelDisplay[wght].woff2"
font = baseline(path)
top = font["CFF2"].cff.topDictIndex[0]
store = top.VarStore.otVarStore
assert store.VarRegionList.RegionCount == 1 and store.VarData[0].VarRegionIndex == [0]
region = store.VarRegionList.Region[0].VarRegionAxis[0]
assert (region.StartCoord, region.PeakCoord, region.EndCoord) == (0, 1, 1)
masters = [instantiateVariableFont(font, {"wght": weight}, inplace=False) for weight in (300, 700)]
for name, base in affected(font).items():
    pen = CFF2CharStringMergePen([], name, 2, 0)
    revised(masters[0], name, base).replay(pen)
    pen.restart(1)
    revised(masters[1], name, base).replay(pen)
    original = top.CharStrings[name]
    top.CharStrings[name] = pen.getCharString(private=original.private, globalSubrs=original.globalSubrs, var_model=VariationModel([{}, {"wght": 1}]))
revise_version(font)
font.save(ROOT / path)
print("Built 1.019: Y/M/W/V crotches, accented forms and yen updated.")
