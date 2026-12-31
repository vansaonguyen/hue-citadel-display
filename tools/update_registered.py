"""Build 1.017: round the registered sign's inner R notch using the 8's waist.

Uses immutable 1.016 exports from Git commit da5330e. Only the registered
glyph outline changes; its outer frame, counter, advance and bearings stay.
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
VERSION = "1.017"
KAPPA = 0.5522847498


def baseline(path):
    return TTFont(BytesIO(subprocess.check_output(["git", "show", f"da5330e:{path}"], cwd=ROOT)), recalcTimestamp=False)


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
    # Locate the V: outer edge -> inward apex -> outer edge.
    candidates = []
    for i in range(1, len(body) - 1):
        triple = body[i - 1:i + 2]
        if all(op == "lineTo" for op, points in triple):
            a, b, c = [points[0] for op, points in triple]
            if a[0] == c[0] and b[0] < a[0] and a[1] < b[1] < c[1]:
                candidates.append((i, a, b, c))
    assert len(candidates) == 1
    index, start, apex, end = candidates[0]
    eight = DecomposingRecordingPen(glyphs)
    glyphs["eight"].draw(eight)
    # The ledge and vertical line after the rounded shoulder form 8's bridge.
    bridge = None
    for i in range(2, len(eight.value)):
        commands = eight.value[i - 2:i + 1]
        if commands[0][0] in ("lineTo", "curveTo") and all(op == "lineTo" for op, points in commands[1:]):
            a, b, c = [points[-1] for op, points in commands]
            if a[0] != b[0] and b[0] == c[0] and b[1] != c[1]:
                bridge = abs(c[1] - b[1])
                break
    assert bridge is not None
    ypoints = [p[1] for op, points in body for p in points]
    bridge *= (max(ypoints) - min(ypoints)) / font["OS/2"].sCapHeight
    outer, inner, center = start[0], apex[0], apex[1]
    low, high = center - bridge / 2, center + bridge / 2
    radius_x = outer - inner
    replacement = [
        ("curveTo", ((outer, start[1] + KAPPA * (low - start[1])), (inner + KAPPA * radius_x, low), (inner, low))),
        ("lineTo", ((inner, high),)),
        ("curveTo", ((inner + KAPPA * radius_x, high), (outer, end[1] - KAPPA * (end[1] - high)), end)),
    ]
    replacement = [(op, tuple((round(x), round(y)) for x, y in points)) for op, points in replacement]
    body[index:index + 2] = replacement
    result = DecomposingRecordingPen(glyphs)
    for contour in contours:
        for operator, points in contour:
            getattr(result, operator)(*points)
    return result


def revise_version(font):
    font["head"].fontRevision = float(VERSION)
    for record in font["name"].names:
        if record.nameID in (3, 5):
            record.string = record.toUnicode().replace("1.016", VERSION).encode(record.getEncoding())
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
print("Built 1.017: registered R has a rounded 8-style waist notch.")
