"""Build 1.020: match @ and copyright inner radii to the registered sign.

Uses immutable 1.019 exports from Git commit 96d4f6f. Only the negative
inner openings of @ and copyright change; outer contours and metrics stay.
"""
from io import BytesIO
from pathlib import Path
import subprocess

from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.ttLib import TTFont
from fontTools.varLib.cff import CFF2CharStringMergePen
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.varLib.models import VariationModel

ROOT = Path(__file__).resolve().parents[1]
VERSION = "1.020"
K = .5522847498


def baseline(path):
    data = subprocess.check_output(["git", "show", f"96d4f6f:{path}"], cwd=ROOT)
    return TTFont(BytesIO(data), recalcTimestamp=False)


def contours(font, name):
    glyphs = font.getGlyphSet()
    pen = DecomposingRecordingPen(glyphs)
    glyphs[name].draw(pen)
    result = []
    for command in pen.value:
        if command[0] == "moveTo":
            result.append([])
        result[-1].append(command)
    return result


def refined(font, name):
    original = contours(font, name)
    registered = contours(font, "registered")[3]
    r = registered[2][1][-1][0] - registered[1][1][0][0]
    assert 0 < r < 20
    if name == "at":
        points = [p for op, pts in original[1] for p in pts]
        left, right = min(p[0] for p in points), max(p[0] for p in points)
        bottom, top = min(p[1] for p in points), max(p[1] for p in points)
        original[1] = [
            ("moveTo", ((left, bottom+r),)),
            ("lineTo", ((left, top-r),)),
            ("curveTo", ((left, top-r+K*r), (left+r-K*r, top), (left+r, top))),
            ("lineTo", ((right-r, top),)),
            ("curveTo", ((right-r+K*r, top), (right, top-r+K*r), (right, top-r))),
            ("lineTo", ((right, bottom+r),)),
            ("curveTo", ((right, bottom+r-K*r), (right-r+K*r, bottom), (right-r, bottom))),
            ("lineTo", ((left+r, bottom),)),
            ("curveTo", ((left+r-K*r, bottom), (left, bottom+r-K*r), (left, bottom+r))),
            ("closePath", ()),
        ]
    else:
        assert name == "copyright"
        body = original[2]
        right = body[5][1][0][0]
        bottom = body[6][1][-1][1]
        left = body[8][1][-1][0]
        top = body[10][1][-1][1]
        body[5:13] = [
            ("lineTo", ((right, bottom+r),)),
            ("curveTo", ((right, bottom+r-K*r), (right-r+K*r, bottom), (right-r, bottom))),
            ("lineTo", ((left+r, bottom),)),
            ("curveTo", ((left+r-K*r, bottom), (left, bottom+r-K*r), (left, bottom+r))),
            ("lineTo", ((left, top-r),)),
            ("curveTo", ((left, top-r+K*r), (left+r-K*r, top), (left+r, top))),
            ("lineTo", ((right-r, top),)),
            ("curveTo", ((right-r+K*r, top), (right, top-r+K*r), (right, top-r))),
        ]
    pen = DecomposingRecordingPen(font.getGlyphSet())
    for contour in original:
        for op, points in contour:
            getattr(pen, op)(*(tuple((round(x), round(y)) for x, y in points)))
    return pen


def revise_version(font):
    font["head"].fontRevision = float(VERSION)
    for record in font["name"].names:
        if record.nameID in (3, 5):
            record.string = record.toUnicode().replace("1.019", VERSION).encode(record.getEncoding())
    if "CFF " in font:
        font["CFF "].cff.topDictIndex[0].version = VERSION


for weight in ("Light", "Regular", "Bold"):
    path = f"fonts/otf/HueCitadelDisplay-{weight}.otf"
    font = baseline(path)
    top = font["CFF "].cff.topDictIndex[0]
    for name in ("at", "copyright"):
        original = top.CharStrings[name]
        pen = T2CharStringPen(font["hmtx"][name][0] - getattr(original.private, "nominalWidthX", 0), font.getGlyphSet())
        refined(font, name).replay(pen)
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
for name in ("at", "copyright"):
    pen = CFF2CharStringMergePen([], name, 2, 0)
    refined(masters[0], name).replay(pen)
    pen.restart(1)
    refined(masters[1], name).replay(pen)
    original = top.CharStrings[name]
    top.CharStrings[name] = pen.getCharString(private=original.private, globalSubrs=original.globalSubrs, var_model=VariationModel([{}, {"wght": 1}]))
revise_version(font)
font.save(ROOT / path)
print("Built 1.020: @ and copyright inner radii match registered.")
