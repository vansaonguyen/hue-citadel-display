"""Build 1.018: approved shallower notch and matching small counter radii.

Uses immutable 1.017 exports from Git commit 8eafdfe. Only the registered
glyph changes; its outer frame, counter bounds, advance and bearings stay.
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
VERSION = "1.018"
KAPPA = 0.5522847498


def baseline(path):
    return TTFont(BytesIO(subprocess.check_output(["git", "show", f"8eafdfe:{path}"], cwd=ROOT)), recalcTimestamp=False)


def rounded_registered(font):
    glyphs = font.getGlyphSet()
    original = DecomposingRecordingPen(glyphs)
    glyphs["registered"].draw(original)
    contours = []
    for command in original.value:
        if command[0] == "moveTo":
            contours.append([])
        contours[-1].append(command)
    body = contours[2]
    first = next(i for i, (op, points) in enumerate(body) if op == "curveTo")
    assert body[first + 1][0] == "lineTo" and body[first + 2][0] == "curveTo"
    start, end = body[first - 1][1][0], body[first + 2][1][-1]
    outer, center = start[0], (start[1] + end[1]) / 2

    def shrink(point):
        x, y = point
        return (round(outer + (x - outer) * .75), round(center + (y - center) * .9))

    body[first - 1] = ("lineTo", (shrink(start),))
    for i in range(first, first + 3):
        op, points = body[i]
        body[i] = (op, tuple(shrink(p) for p in points))
    # Same small radius for both negative openings, scaled with the stem.
    radius = round((body[1][1][0][0] - body[0][1][0][0]) * .1)
    (x, y), (xr, yr) = body[2][1][0], body[3][1][0]
    r, k = radius, KAPPA
    body[2:4] = [
        ("lineTo", ((x, y-r),)),
        ("curveTo", ((x, y-r+k*r), (x+r-k*r, y), (x+r, y))),
        ("lineTo", ((xr-r, yr),)),
        ("curveTo", ((xr-r+k*r, yr), (xr, yr-r+k*r), (xr, yr-r))),
    ]
    points = [p for op, pts in contours[3] for p in pts]
    left, right = min(p[0] for p in points), max(p[0] for p in points)
    bottom, top = min(p[1] for p in points), max(p[1] for p in points)
    contours[3] = [
        ("moveTo", ((left, bottom+r),)),
        ("lineTo", ((left, top-r),)),
        ("curveTo", ((left, top-r+k*r), (left+r-k*r, top), (left+r, top))),
        ("lineTo", ((right-r, top),)),
        ("curveTo", ((right-r+k*r, top), (right, top-r+k*r), (right, top-r))),
        ("lineTo", ((right, bottom+r),)),
        ("curveTo", ((right, bottom+r-k*r), (right-r+k*r, bottom), (right-r, bottom))),
        ("lineTo", ((left+r, bottom),)),
        ("curveTo", ((left+r-k*r, bottom), (left, bottom+r-k*r), (left, bottom+r))),
        ("closePath", ()),
    ]
    result = DecomposingRecordingPen(glyphs)
    for contour in contours:
        for operator, pts in contour:
            getattr(result, operator)(*(tuple((round(x), round(y)) for x, y in pts)))
    return result


def revise_version(font):
    font["head"].fontRevision = float(VERSION)
    for record in font["name"].names:
        if record.nameID in (3, 5):
            record.string = record.toUnicode().replace("1.017", VERSION).encode(record.getEncoding())
    if "CFF " in font:
        font["CFF "].cff.topDictIndex[0].version = VERSION


for weight in ("Light", "Regular", "Bold"):
    path = f"fonts/otf/HueCitadelDisplay-{weight}.otf"
    font = baseline(path)
    top = font["CFF "].cff.topDictIndex[0]
    original = top.CharStrings["registered"]
    pen = T2CharStringPen(font["hmtx"]["registered"][0] - getattr(original.private, "nominalWidthX", 0), font.getGlyphSet())
    rounded_registered(font).replay(pen)
    top.CharStrings["registered"] = pen.getCharString(private=original.private, globalSubrs=original.globalSubrs)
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
pen = CFF2CharStringMergePen([], "registered", 2, 0)
rounded_registered(masters[0]).replay(pen)
pen.restart(1)
rounded_registered(masters[1]).replay(pen)
original = top.CharStrings["registered"]
top.CharStrings["registered"] = pen.getCharString(private=original.private, globalSubrs=original.globalSubrs, var_model=VariationModel([{}, {"wght": 1}]))
revise_version(font)
font.save(ROOT / path)
print("Built 1.018: shallower registered notch and matching small counter radii.")
