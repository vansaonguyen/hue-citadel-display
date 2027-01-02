"""Hue Citadel Display Bold, Draft 0.4. Built from Sao's Figma SVG exports (drawings/, never modified).

On top of build.py (Draft 0.1) this file: opens the inner gap to 80 units, rebalances A G K M N V W X Y,
thins the other stems to match, redraws 0 2 3 4 5 6 8 9 and ?, and sets the D-stroke bar (42 out, 150 tall, flared).
Approved by Sao on 2026-12-28. Run: python3 build_bold.py   Output: build/bold-drawing/
"""
import re, os, sys, unicodedata
import xml.etree.ElementTree as ET
import pathops
from fontTools.svgLib.path import parse_path
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.fontBuilder import FontBuilder
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString

import math
HERE = os.path.dirname(os.path.abspath(__file__))
SVG = os.path.join(HERE, "drawings")
OUT = os.environ.get("OUT") or os.path.join(HERE, "..", "..", "build", "bold-drawing")
S = 700 / 89.6
CAP = 89.6
GAP = 4.5          # mark gap above cap / below baseline (px)
U, D, I = pathops.PathOp.UNION, pathops.PathOp.DIFFERENCE, pathops.PathOp.INTERSECTION

# ---------------------------------------------------------------- geometry
def P():
    return pathops.Path()

def from_d(d, tx=0.0, ty=0.0, evenodd=False):
    """SVG path (y-down) -> pathops path in px y-up with (tx,ty)->(0,0)."""
    p = P()
    parse_path(d, TransformPen(p.getPen(), (1, 0, 0, -1, -tx, ty)))
    if evenodd:
        p.fillType = pathops.FillType.EVEN_ODD
    return simp(p)

def simp(p):

    return pathops.simplify(p, fix_winding=True)

def op(a, b, o):
    return pathops.op(a, b, o, fix_winding=True)

def union(*ps):
    r = P()
    for p in ps:
        r = op(r, p, U)
    return r

def diff(a, *bs):
    for b in bs:
        a = op(a, b, D)
    return a

def poly(pts):
    p = P(); pen = p.getPen()
    pen.moveTo(pts[0])
    for q in pts[1:]:
        pen.lineTo(q)
    pen.closePath()
    return simp(p)

K = 0.5523
def _arc(pen, p0, p1, center):
    """quarter arc from p0 to p1 around center (convex)."""
    (x0, y0), (x1, y1), (cx, cy) = p0, p1, center
    c1 = (x0 + (x0 - cx and 0) + K * (cx - x0 if x0 == x1 else 0), 0)
    # tangent at p0 is perpendicular to (p0-center)
    t0 = (-(y0 - cy), (x0 - cx)); t1 = (-(y1 - cy), (x1 - cx))
    # choose direction so tangent points toward p1
    def norm(t, ref):
        return t if (t[0] * (ref[0]) + t[1] * (ref[1])) > 0 else (-t[0], -t[1])
    d = (x1 - x0, y1 - y0)
    t0 = norm(t0, d); t1 = norm(t1, d)
    pen.curveTo((x0 + K * t0[0], y0 + K * t0[1]), (x1 - K * t1[0], y1 - K * t1[1]), (x1, y1))

def pmap(p, f):
    q=P(); pen=q.getPen()
    for c in p.contours:
        for v,a in c.segments:
            a=[f(x,y) for x,y in a]
            getattr(pen,v)(*a)
    return q

def nbox(x0, x1, y0, y1, R=9.0, r=3.0, corners="tl tr br bl"):
    """Box with Sao's 'lacquer-panel' corner: a big convex arc R and a small
    convex arc r meeting in a cusp (see C, O, S, G outlines)."""
    p = P(); pen = p.getPen()
    cs = corners.split()
    # start bottom-left going counter-clockwise? We go clockwise in y-up: up the left side.
    if "bl" in cs:
        pen.moveTo((x0, y0 + r + R))
    else:
        pen.moveTo((x0, y0))
    if "tl" in cs:
        pen.lineTo((x0, y1 - r - R))
        _arc(pen, (x0, y1 - r - R), (x0 + R, y1 - r), (x0 + R, y1 - r - R))
        _arc(pen, (x0 + R, y1 - r), (x0 + R + r, y1), (x0 + R + r, y1 - r))
    else:
        pen.lineTo((x0, y1))
    if "tr" in cs:
        pen.lineTo((x1 - R - r, y1))
        _arc(pen, (x1 - R - r, y1), (x1 - R, y1 - r), (x1 - R - r, y1 - r))
        _arc(pen, (x1 - R, y1 - r), (x1, y1 - r - R), (x1 - R, y1 - r - R))
    else:
        pen.lineTo((x1, y1))
    if "br" in cs:
        pen.lineTo((x1, y0 + r + R))
        _arc(pen, (x1, y0 + r + R), (x1 - R, y0 + r), (x1 - R, y0 + r + R))
        _arc(pen, (x1 - R, y0 + r), (x1 - R - r, y0), (x1 - R - r, y0 + r))
    else:
        pen.lineTo((x1, y0))
    if "bl" in cs:
        pen.lineTo((x0 + R + r, y0))
        _arc(pen, (x0 + R + r, y0), (x0 + R, y0 + r), (x0 + R + r, y0 + r))
        _arc(pen, (x0 + R, y0 + r), (x0, y0 + r + R), (x0 + R, y0 + r + R))
    else:
        pen.lineTo((x0, y0))
    pen.closePath()
    return simp(p)

def slit(cx, y0, y1, w=6.784):
    """Sao's slit counter: a rounded-end vertical slot."""
    r = w / 2
    p = P(); pen = p.getPen()
    x0, x1 = cx - r, cx + r
    pen.moveTo((x0, y0 + r))
    pen.lineTo((x0, y1 - r))
    _arc(pen, (x0, y1 - r), (cx, y1), (cx, y1 - r))
    _arc(pen, (cx, y1), (x1, y1 - r), (cx, y1 - r))
    pen.lineTo((x1, y0 + r))
    _arc(pen, (x1, y0 + r), (cx, y0), (cx, y0 + r))
    _arc(pen, (cx, y0), (x0, y0 + r), (cx, y0 + r))
    pen.closePath()
    return simp(p)

def stem(xl, xr, y0=0.0, y1=CAP, bl=True, br=True, tl=True, tr=True, f=2.0, fh=5.88):
    """Vertical stem with Sao's flared foot/head (2px over 5.88px, from H)."""
    pts = [(xl - f if bl else xl, y0), (xr + f if br else xr, y0)]
    if br: pts.append((xr, y0 + fh))
    if tr: pts += [(xr, y1 - fh), (xr + f, y1)]
    else: pts.append((xr, y1))
    pts.append((xl - f if tl else xl, y1))
    if tl: pts.append((xl, y1 - fh))
    if bl: pts.append((xl, y0 + fh))
    return poly(pts)

def bounds(p):
    bp = BoundsPen(None); p.draw(bp); return bp.bounds

def shift(p, dx=0.0, dy=0.0, sx=1.0, sy=1.0):
    q = P(); p.draw(TransformPen(q.getPen(), (sx, 0, 0, sy, dx, dy)))
    return simp(q) if (sx * sy) > 0 else simp(q)

def rot180(p, cx, cy):
    q = P(); p.draw(TransformPen(q.getPen(), (-1, 0, 0, -1, 2 * cx, 2 * cy)))
    return simp(q)

def tidy(p, tol=.12):
    """Drop points that sit on a straight line between their neighbours (lines only)."""
    out = P(); pen = out.getPen()
    for c in p.contours:
        seg = [(v, a) for v, a in c.segments if v not in ("closePath", "endPath")]
        start = seg[0][1][0]; seg = seg[1:]
        if math.dist(seg[-1][1][-1], start) > 1e-6: seg.append(("lineTo", (start,)))
        i = 0
        while i < len(seg) and len(seg) > 3:
            v, a = seg[i]; w, b = seg[(i + 1) % len(seg)]; q = seg[i - 1][1][-1]
            if v == w == "lineTo":
                m, e = a[0], b[0]; L = math.dist(q, e)
                if L and abs((e[0]-q[0])*(m[1]-q[1]) - (e[1]-q[1])*(m[0]-q[0])) / L < tol:
                    del seg[i]; i = max(i - 1, 0); continue
            i += 1
        pen.moveTo(seg[-1][1][-1])
        for v, a in seg: getattr(pen, v)(*a)
        pen.closePath()
    return out


def flipv(p, cy):
    q = P(); p.draw(TransformPen(q.getPen(), (1, 0, 0, -1, 0, 2 * cy)))
    return simp(q)

# ---------------------------------------------------------------- read SVGs
def svg_shapes(fn):
    """[(pathops Path in svg coords y-up-unflipped=raw), bbox]"""
    root = ET.parse(os.path.join(SVG, fn)).getroot()
    out = []
    for el in root.iter():
        tag = el.tag.split('}')[-1]
        if el.get("stroke"):          # Figma component-set dashed frame
            continue
        if tag == "path":
            out.append((el.get("d"), el.get("fill-rule") == "evenodd"))
        elif tag == "rect":
            x, y = float(el.get("x", 0)), float(el.get("y", 0))
            w, h = float(el.get("width")), float(el.get("height"))
            out.append((f"M{x} {y}H{x+w}V{y+h}H{x}Z", False))
    return out

def raw_bbox(d):
    p = P(); parse_path(d, p.getPen()); return bounds(p)   # y-down raw

def letter(fn, top=0.0, left=None, pick=None):
    """Union of paths of a letter whose cap top is at svg y=top."""
    shapes = svg_shapes(fn)
    sel = [(d, eo) for d, eo in shapes if pick is None or pick(raw_bbox(d))]
    if left is None:
        left = min(raw_bbox(d)[0] for d, _ in sel)
    return union(*[from_d(d, left, top + CAP, eo) for d, eo in sel])

def mark(fn, y0, y1):
    shapes = svg_shapes(fn)
    for d, eo in shapes:
        b = raw_bbox(d)
        if b[1] >= y0 - 0.5 and b[3] <= y1 + 0.5:
            p = from_d(d, 0, 0, eo)
            bx = bounds(p)
            return shift(p, -bx[0], -bx[1])   # normalise: bbox at origin
    raise ValueError((fn, y0, y1))

G = {}       # glyph name -> pathops path (px, y-up, body starting x=0)
SRC = {}     # glyph name -> 'figma' | 'draft'

def band(y0, y1):
    return lambda b: b[1] >= y0 - 0.5 and b[3] <= y1 + 0.5

single = dict(C="C", F="F", G="G", H="H", I="I", J="J", L="L", M="M", N="N",
              P="P", Q="Q", R="R", S="S", V="V", X="X", Y="Y", Z="Z")
for g, f in single.items():
    G[g] = letter(f"Uppercase/{f}.svg"); SRC[g] = "figma"
G["T"] = letter("Uppercase/O/T.svg"); SRC["T"] = "figma"
G["A"] = letter("Uppercase/A Ă Â.svg", top=20, pick=band(20, 109.6)); SRC["A"] = "figma"
G["D"] = letter("Uppercase/D Đ.svg", top=20, pick=band(20, 109.6)); SRC["D"] = "figma"
G["Dcroat"] = letter("Uppercase/D Đ.svg", top=149.6, left=20.0, pick=band(149.6, 239.2)); SRC["Dcroat"] = "figma"
G["E"] = letter("Uppercase/E Ê.svg", top=20, pick=band(20, 109.6)); SRC["E"] = "figma"
G["O"] = letter("Uppercase/O.svg", top=20, pick=band(20, 110)); SRC["O"] = "figma"
G["Ohorn"] = letter("Uppercase/O.svg", top=280, left=20.0, pick=band(270, 370)); SRC["Ohorn"] = "figma"
G["U"] = letter("Uppercase/U.svg", top=20, pick=band(20, 110)); SRC["U"] = "figma"
G["Uhorn"] = letter("Uppercase/U.svg", top=149.88, left=20.0, pick=band(140, 240)); SRC["Uhorn"] = "figma"

M = {
    "acute": mark("Accent Marks.svg", 20, 32.5),
    "grave": mark("Accent Marks.svg", 52.5, 65),
    "hook": mark("Accent Marks.svg", 85, 109),
    "tilde": mark("Accent Marks.svg", 129, 139),
    "dotbelow": mark("Accent Marks.svg", 159, 171),
    "breve": mark("Vowel modifiers.svg", 20, 31),
    "circumflex": mark("Vowel modifiers.svg", 82, 93),
}
for k, v in M.items():
    G[k + "comb"] = v; SRC[k + "comb"] = "figma"

# ---------------------------------------------------------------- drafts
W = 44.8          # round-letter width (O, C, S)
SW = 19.07        # stem width
SL = 6.784        # slit width

def arm_spur_right(x1, ytop, th=16.64):
    """E/F arm end: arm of thickness th, end drops 3px with a 3.63px slant."""
    return [(x1, ytop), (x1, ytop - th - 3.0), (x1 - 3.63, ytop - th)]

# K: Sao's H stem + the right half of Sao's X (same diagonals, same notch)
X = G["X"]
K_ = union(stem(2, 21.072), op(X, poly([(21.0, -1), (60, -1), (60, 91), (21.0, 91)]), I))
G["K"] = K_; SRC["K"] = "draft"

# B: Sao's D/P vocabulary — straight stem flared on the left, two lacquer bowls
def B_():
    st = poly([(0, 0), (SW + 2, 0), (SW + 2, CAP), (0, CAP), (2, CAP - 5.88), (2, 5.88)])
    up = nbox(2, 43.8, 41, CAP, R=7.2, r=2.7, corners="tr br")
    lo = nbox(2, 46.8, 0, 48.5, R=7.2, r=2.7, corners="tr br")
    b = union(st, up, lo)
    return diff(b, slit(21.072 + SL / 2, 52.4, CAP - 16.64), slit(21.072 + SL / 2, 16.64, 36.4))
G["B"] = B_(); SRC["B"] = "draft"

# W: Sao's M turned upside down (vertical stems, full-height middle apex)
G["W"] = flipv(G["M"], CAP / 2); SRC["W"] = "draft"

# figures ---------------------------------------------------------------
# zero: Sao's O, narrowed by 3px and with a slimmer slit so it can't be read as O
z = nbox(0, W - 4, 0, CAP)
G["zero"] = diff(z, slit((W - 4) / 2, 16.2, CAP - 16.2, 4.8)); SRC["zero"] = "draft"

# one
G["one"] = union(stem(12, 12 + SW, tl=False), poly([(12, CAP), (0, CAP - 11), (0, CAP - 27), (12, CAP - 18)]))
SRC["one"] = "draft"

# two: lacquer bowl on top, a single diagonal, L-style base with Sao's spur
def two():
    top = nbox(0, W, 42, CAP)
    top = diff(top, slit(W / 2, 58.5, CAP - 16.2),
               poly([(-1, 42), (-1, 63), (W / 2 - SL / 2, 56), (W / 2 - SL / 2, 42)]))
    dia = poly([(0, 16.5), (20.5, 16.5), (W, 49), (W, 58.5), (W / 2 + SL / 2, 58.5), (0, 27.5)])
    base = poly([(0, 0), (W, 0), (W, 20.5), (W - 6.38, 16.5), (0, 16.5)])
    return union(top, dia, base)
G["two"] = two(); SRC["two"] = "draft"

# three: two stacked lacquer counters opened to the left, short middle tongue
def three():
    b = nbox(0, W, 0, CAP)
    b = diff(b,
             slit(W / 2, 52.5, CAP - 16.2), slit(W / 2, 16.2, 37.1),
             poly([(-1, 61.5), (W / 2 - SL / 2 + 0.5, 54.5), (W / 2 - SL / 2 + 0.5, 35), (-1, 28.1)]),
             )
    tongue = poly([(9.5, 37.1), (W / 2, 37.1), (W / 2, 52.5), (9.5, 52.5), (7, 44.8)])
    return union(b, tongue)
G["three"] = three(); SRC["three"] = "draft"

# four: closed, triangular slit counter, crossbar, stem with Sao's flared foot
def four():
    st = stem(W - SW, W, tl=False, tr=False, br=False)
    st = union(st, poly([(W - SW - 2, 0), (W, 0), (W, 5.88), (W - SW, 5.88)]))
    dia = poly([(0, 22), (0, 38), (W - SW + 1, CAP), (W, CAP), (W, 72), (W - SW, 38 + 0)])
    bar = poly([(0, 22), (W + 0, 22), (W, 38), (0, 38)])
    cnt = poly([(W - SW - 7.5, 38), (W - SW, 38), (W - SW, 56)])
    return diff(union(st, dia, bar), cnt)
G["four"] = four(); SRC["four"] = "draft"

# five: E-style top arm with spur, short stem, lacquer bowl opened bottom-left
def five():
    arm = poly([(0, CAP), (W, CAP)] + arm_spur_right(W, CAP)[1:] + [(SW, CAP - 16.64)][:0] + [(0, CAP - 16.64)])
    st = poly([(0, 44), (SW, 44), (SW, CAP), (0, CAP)])
    bowl = nbox(0, W, 0, 58)
    bowl = diff(bowl, slit(W / 2, 16.2, 41.8),
                poly([(-1, 27.5), (W / 2 - SL / 2 + 0.5, 34.5), (W / 2 - SL / 2 + 0.5, 15), (-1, 15)]))
    return union(arm, st, bowl)
G["five"] = five(); SRC["five"] = "draft"

# six: full-height left stem, lacquer bowl below, terminal cut like Sao's C
def six():
    b = nbox(0, W, 0, CAP)
    b = diff(b, slit(W / 2, 16.2, 40.2), slit(W / 2, 56, CAP - 16.2),
             poly([(W / 2 + SL / 2 - 0.5, 56), (W + 1, 56), (W + 1, 66), (W / 2 + SL / 2 - 0.5, 60.5)]))
    return b
G["six"] = six(); SRC["six"] = "draft"
G["nine"] = rot180(G["six"], W / 2, CAP / 2); SRC["nine"] = "draft"

# seven: T-style arm with Sao's spur on the left, a straight diagonal stem
def seven():
    arm = poly([(0, CAP), (W, CAP), (W, CAP - 16.64), (5.08, CAP - 16.64), (0, CAP - 19.64)])
    dia = poly([(W - SW - 1, CAP - 16.64), (W, CAP - 16.64), (W, CAP - 22), (25.5, 5.88), (27.5, 0),
                (6, 0), (8, 5.88), (W - SW - 1, CAP - 22)])
    return union(arm, dia)
G["seven"] = seven(); SRC["seven"] = "draft"

# eight: two slit counters, a lacquer waist notch on both sides
def eight():
    b = nbox(0, W, 0, CAP)
    return diff(b, slit(W / 2, 16.2, 38.6), slit(W / 2, 51, CAP - 16.2),
                poly([(-1, 40.3), (3, 44.8), (-1, 49.3)]), poly([(W + 1, 40.3), (W - 3, 44.8), (W + 1, 49.3)]))
G["eight"] = eight(); SRC["eight"] = "draft"

# punctuation ------------------------------------------------------------
DOT = M["dotbelow"]
db = bounds(DOT)
dot = shift(DOT, 0, 0, SW / (db[2] - db[0]), SW / (db[2] - db[0]))   # Sao's rosette dot, scaled to stem width
NEWM = os.environ.get("MARKS") != "old"      # Sao, 2026-12-30: heavier circumflex and breve, taller dot. MARKS=old: before
if NEWM:
    UP = 17 / S                                                       # dot 149 x 129 (was 149 x 112), corners unchanged
    dot = pmap(dot, lambda x, y: (x, y + UP) if y > 56 / S else (x, y))
    M["dotbelow"] = dot                                               # the dot below is the same dot (was 125 x 94)
    _u = lambda *q: poly([(x / S, y / S) for x, y in q])
    def roof():                                                       # traced from Sao: 262 x 103 (was 242 x 86)
        n_ = P(); n = n_.getPen(); q = lambda x, y: ((x + 131) / S, y / S)
        n.moveTo(q(-131, 0)); n.lineTo(q(-52, 0)); n.lineTo(q(-52, 15)); _arc(n, q(-52, 15), q(-44, 23), q(-44, 15))
        n.lineTo(q(44, 23)); _arc(n, q(44, 23), q(52, 15), q(44, 15)); n.lineTo(q(52, 0)); n.lineTo(q(131, 0))
        n.lineTo(q(131, 21)); n.lineTo(q(69, 103)); n.lineTo(q(56, 103)); n.lineTo(q(33, 87)); n.lineTo(q(-33, 87))
        n.lineTo(q(-56, 103)); n.lineTo(q(-69, 103)); n.lineTo(q(-131, 21)); n.closePath()
        return n_
    M["circumflex"] = roof(); M["breve"] = flipv(roof(), 51.5 / S)
    for k in ("dotbelow", "breve", "circumflex"): G[k + "comb"] = M[k]
dh = bounds(dot)[3]
G["period"] = dot; SRC["period"] = "draft"
tail = poly([(SW - 6.5, 0.0), (SW, 0.0), (SW, -1.0), (6.0, -14.5), (2.0, -14.5), (SW - 8.0, 0.0)])
G["comma"] = union(dot, tail); SRC["comma"] = "draft"
G["colon"] = union(dot, shift(dot, 0, 44.8 - dh / 2 + 4)); SRC["colon"] = "draft"
G["semicolon"] = union(G["comma"], shift(dot, 0, 44.8 - dh / 2 + 4)); SRC["semicolon"] = "draft"
G["exclam"] = union(shift(dot, 0, 0), poly([(-2, CAP), (SW + 2, CAP), (SW, CAP - 5.88), (SW - 3.5, dh + 9), (3.5, dh + 9), (0, CAP - 5.88)]))
SRC["exclam"] = "draft"
def question():
    top = nbox(0, W, 44, CAP)
    top = diff(top, slit(W / 2, 60, CAP - 16.2),
               poly([(-1, 44), (-1, 64.5), (W / 2 - SL / 2, 57.5), (W / 2 - SL / 2, 44)]),
               poly([(W / 2 - SL / 2, 44), (W / 2 + SL / 2 - 0.01, 44), (W / 2 + SL / 2 - 0.01, 60), (W / 2 - SL / 2, 60)]))
    neck = poly([(W / 2 - SL / 2 - 6, dh + 9), (W / 2 + SL / 2 + 6, dh + 9), (W / 2 + SL / 2 + 6, 58), (W / 2 - SL / 2 - 6, 58)])
    neck = union(neck, poly([(W / 2 - SL / 2 - 6, 52), (W, 52), (W, 60), (W / 2 - SL / 2 - 6, 60)]))
    return union(top, neck, shift(dot, W / 2 - SW / 2, 0))
G["question"] = question(); SRC["question"] = "draft"
G["periodcentered"] = shift(dot, 0, 44.8 - dh / 2); SRC["periodcentered"] = "draft"
G["hyphen"] = poly([(0, 36.4), (26, 36.4), (26, 53.2), (0, 53.2)]); SRC["hyphen"] = "draft"
G["endash"] = poly([(0, 36.4), (W, 36.4), (W, 53.2), (0, 53.2)]); SRC["endash"] = "draft"
G["emdash"] = poly([(0, 36.4), (CAP, 36.4), (CAP, 53.2), (0, 53.2)]); SRC["emdash"] = "draft"
G["slash"] = poly([(0, -6), (12, -6), (34, CAP + 6), (22, CAP + 6)]); SRC["slash"] = "draft"
tick = poly([(0, CAP), (11, CAP), (9, CAP - 26), (2, CAP - 26)])
G["quotesingle"] = tick; SRC["quotesingle"] = "draft"
G["quotedbl"] = union(tick, shift(tick, 15)); SRC["quotedbl"] = "draft"
q_ = union(shift(G["comma"], 0, CAP - dh)); G["quoteright"] = q_; SRC["quoteright"] = "draft"
G["quoteleft"] = rot180(q_, SW / 2, CAP - dh / 2 - 7.25 + 7.25 / 1 - 0.0); SRC["quoteleft"] = "draft"
G["quotedblright"] = union(q_, shift(q_, SW + 5)); SRC["quotedblright"] = "draft"
G["quotedblleft"] = union(G["quoteleft"], shift(G["quoteleft"], SW + 5)); SRC["quotedblleft"] = "draft"
def paren():
    o = nbox(0, 22, -8, CAP + 8, R=7, r=2.5, corners="tl bl")
    o = diff(o, poly([(14, 6), (23, 6), (23, CAP - 6), (14, CAP - 6)]))
    return o
G["parenleft"] = paren(); SRC["parenleft"] = "draft"
G["parenright"] = shift(paren(), 22, 0, -1, 1); SRC["parenright"] = "draft"


import sys as _s
TARGET=80.0
def segs(p):
    r=[]
    for c in p.contours:
        on=[a[-1] for v,a in c.segments if a]; r.append(on)
    return r
def widen(p, xl, xr, fix={}, skip=lambda x,y:False, reach=2.3):
    d=(TARGET/S-(xr-xl))/2; cx=(xl+xr)/2; h=(xr-xl)/2
    # slopes of long diagonals ending on a gap edge: the point slides along its own diagonal
    sl={}
    for on in segs(p):
        n=len(on)
        for i,(x,y) in enumerate(on):
            for (a,b) in (on[i-1],on[(i+1)%n]):
                if abs(a-x)>12 and abs(b-y)>4: sl[(round(x,2),round(y,2))]=(b-y)/(a-x)
    def f(x,y):
        k=(round(x,2),round(y,2))
        if k in fix: return (x+fix[k]*d, y)
        if skip(x,y) or abs(x-cx)>h+reach: return (x,y)
        dx = (x-cx)/h*d if abs(x-cx)<=h else (d if x>cx else -d)
        return (x+dx, y+sl.get(k,0)*dx)
    return pmap(p,f)
def nudge(p, pred, dx):
    return pmap(p, lambda x,y:(x+dx,y) if pred(x,y) else (x,y))
if TARGET:
    base=dict(A=(20.97,27.8),B=(21.07,27.86),C=(19.07,25.86),D=(21.07,27.6),Dcroat=(22.21,28.74),H=(21.07,27.86),
              J=(21.07,27.86),O=(19.07,25.86),Ohorn=(19.07,25.86),P=(21.07,27.6),Q=(19.07,25.86),R=(21.07,27.6),
              S=(19.07,25.86),U=(21.07,27.86),Uhorn=(21.07,27.86),zero=(18.5,23.3),six=(19.0,25.8),eight=(19.0,25.8))
    d0=(TARGET/S-6.784)/2
    for n,(a,b) in base.items():
        if n in('zero','six','eight'): continue
        kw={}
        if n=='R': kw['fix']={(22.22,24.70):1}
        if n=='Q': kw['skip']=lambda x,y:y<=0
        G[n]=widen(G[n],a,b,**kw)
    for n in 'EFLK': G[n]=nudge(G[n],lambda x,y:20.9<x<23.2 and (n!='K' or y<10 or y>80),-d0)
    G['I']=nudge(G['I'],lambda x,y:x>12,-d0)
    c=(bounds(G['T'])[0]+bounds(G['T'])[2])/2
    G['T']=pmap(G['T'],lambda x,y:(x+(d0/2 if x<c else -d0/2),y) if abs(x-c)<12.5 else (x,y))
    # M and N cannot be opened from the inside alone: half comes from the walls, half from added width
    e=2*d0
    def N_(x,y):
        lo=y<45
        if x<18 and not(not lo and x>17): return(x,y)
        if x<21 and lo and x<20.6 and not(abs(x-20.56)<.02): return(x-e/4,y)
        if abs(x-20.64)<.02 and y<1: return(x-e/4,y)
        if lo and abs(x-20.56)<.02 or lo and x>29 and x<31: return(x+e*3/4,y)
        if not lo and x<19.5 and x>18 and abs(x-18.64)>.02: return(x,y) if x<18 else (x+e*1/4,y)
        if abs(x-18.64)<.02: return(x-e/4,y)
        if not lo and abs(x-28.24)<.02: return(x+e/4,y)
        if not lo and x>28 and x<31: return(x+e*5/4,y)
        return(x+e,y)
    G['N']=pmap(G['N'],N_)
    def M_(x,y):
        lo=y<45; m=59.936/2
        if x>m: a,b=M_(59.936-x,y); return(2*e+59.936-a,y)
        if x<18: return(x,y)
        if lo: return(x-e/4,y) if x<19.7 and abs(x-19.41)>.02 else (x+e*3/4,y)
        return(x+e/2,y)       # V notch edge
    G['M']=pmap(G['M'],M_)
    G['W']=flipv(G['M'],CAP/2)
    # one-unit steps left over in the source outlines
    for n in ('U','Uhorn','J'): G[n]=pmap(G[n],lambda x,y:(46.8 if abs(x-46.84)<.02 else x,y))
    for n in ('O','Ohorn'): G[n]=pmap(G[n],lambda x,y:(44.8 if 44.5<x<44.85 and y<12 else x,y))
BAL=True
if BAL:
    w=46.4; a=17.3; b=28.6; m=(a+b)/2; t=(b-a)/2; ie=3.6
    p=P(); n=p.getPen(); bot=-.4; hh=16.2
    n.moveTo((w,49.5)); n.lineTo((w,bot+11.07)); _arc(n,(w,bot+11.07),(w-8.07,bot+3),(w-8.07,bot+11.07)); _arc(n,(w-8.07,bot+3),(w-11.07,bot),(w-11.07,bot+3))
    n.lineTo((12,bot)); _arc(n,(12,bot),(9,bot+3),(12,bot+3)); _arc(n,(9,bot+3),(0,bot+12),(9,bot+12)); n.lineTo((0,CAP-12)); _arc(n,(0,CAP-12),(9,CAP-3),(9,CAP-12)); _arc(n,(9,CAP-3),(12,CAP),(12,CAP-3))
    n.lineTo((w-11.07,CAP)); _arc(n,(w-11.07,CAP),(w-8.07,CAP-3),(w-11.07,CAP-3)); _arc(n,(w-8.07,CAP-3),(w,CAP-11.07),(w-8.07,CAP-11.07)); n.lineTo((w,59.1)); n.lineTo((b,59.1))
    T=CAP-hh; B_=bot+hh
    n.lineTo((b,T-ie)); n.curveTo((b,T-ie*.45),(m+t*.55,T),(m,T)); n.curveTo((m-t*.55,T),(a,T-ie*.45),(a,T-ie)); n.lineTo((a,B_+ie)); n.curveTo((a,B_+ie*.45),(m-t*.55,B_),(m,B_)); n.curveTo((m+t*.55,B_),(b,B_+ie*.45),(b,B_+ie))
    tip=a+6.4; n.lineTo((b,31.4)); n.lineTo((tip,27.4)); n.lineTo((tip,49.5)); n.closePath(); G['G']=simp(p)
    w=53.0; c=w/2
    o=[(0,0),(2.71,5.88),(13.9,83.88),(13.6,CAP)]
    i=[(22.0,0),(20.9,5.88),(21.1,13.0)]; k=[(21.9,32.2),(24.2,64.5)]
    M_r=lambda l:[(w-x,y) for x,y in l][::-1]
    G['A']=diff(poly(o+M_r(o)+[(w-22.0,0),(w-20.9,5.88),(w-21.1,13.0),(21.1,13.0),(20.9,5.88),(22.0,0)]),poly(k+M_r(k)))
    e=2.4; j=.7
    def V_(x,y):
        r=x>24.4
        inner=(abs(x-24.4)<4.3 and y>5.8 and y<88)
        return(x+(e if r else 0)+((j if r else -j) if inner else 0),y)
    G['V']=pmap(G['V'],V_)
    def X_(x,y):
        r=x>24.4; inner=abs(x-24.45)<3.2
        return(x+(e if r else 0)+((j if r else -j) if inner else 0),y)
    G['X']=pmap(G['X'],X_)
    def Y_(x,y):
        if y<40: return(x+e/2+(-.6 if x>24 else .6),y)
        return X_(x,y)
    G['Y']=pmap(G['Y'],Y_)
    def K_f(x,y):
        r=x>24.6; inner=20.8<x<28
        return(x+(e if r else 0)+(j if inner and r else 0),y)
    G['K']=pmap(G['K'],K_f)
    w0=TARGET/S; m=W/2; xl=m-w0/2; xr=m+w0/2; TP=CAP-16.2
    def sl(y0,y1,cx=m,w=w0):       # counter with Sao's soft end, flattened for the wider gap
        r=3.43; h=w/2; q=P(); n=q.getPen(); k=.5523; a,b=cx-h,cx+h
        n.moveTo((a,y0+r)); n.lineTo((a,y1-r)); n.curveTo((a,y1-r+k*r),(cx-k*h,y1),(cx,y1)); n.curveTo((cx+k*h,y1),(b,y1-r+k*r),(b,y1-r)); n.lineTo((b,y0+r)); n.curveTo((b,y0+r-k*r),(cx+k*h,y0),(cx,y0)); n.curveTo((cx-k*h,y0),(a,y0+r-k*r),(a,y0+r)); n.closePath(); return simp(q)
    c=.528*xl                          # rise of the diagonal cut across one wall, same angle as S and C
    # 2: Sao's S mirrored for the bowl and the spine, standing on the base of L
    sm=shift(G['S'],W,0,-1,1)
    bowl=op(sm,poly([(-1,0),(-1,CAP+1),(W+1,CAP+1),(W+1,50),(xr,44.8-9),(xl+.01,44.8-9+4),(xl+.01,0)]),I)
    x2=W-25.8562-(w0-6.784)/2      # inner wall of the mirrored S
    two_=union(op(sm,poly([(-1,20),(-1,CAP+1),(W+1,CAP+1),(W+1,44),(W-.0,44),(x2,29),(x2,20)]),I),poly([(0,0),(x2,0),(x2,33),(0,33)]),poly([(0,0),(W,0),(W,20.5),(W-6.38,16.5),(0,16.5)]))
    G['two']=two_
    six_=diff(nbox(0,W,0,CAP),sl(16.2,38.4),sl(56,TP),poly([(xl,54.2),(W+1,54.2),(W+1,62+c+.528),(xr,62),(xl,62)]))
    G['six']=six_; G['nine']=rot180(six_,W/2,CAP/2)
    ft=42.2
    G['five']=union(poly([(0,CAP),(W,CAP),(W,CAP-19.64),(W-3.63,CAP-16.64),(xl,CAP-16.64),(xl,58.4),(0,58.4)]),
        poly([(0,ft),(xl+3,ft),(xl+3,58.4),(0,58.4)]),
        diff(op(nbox(0,W,0,58.4),poly([(-1,-1),(W+1,-1),(W+1,60),(xl,60),(xl,ft),(-1,ft)]),I),sl(16.2,ft),poly([(-1,34.4+.528),(xl,34.4-c),(m,34.4-c),(m,ft),(-1,ft)])))
    G['three']=diff(nbox(0,W,0,CAP),sl(52.5,TP),sl(16.2,37.1),poly([(-1,59-.528),(xl,59+c),(m,59+c),(m,52.5),(12.6,52.5),(10.4,49.5),(10.4,40.1),(12.6,37.1),(m,37.1),(m,30.6-c),(xl,30.6-c),(-1,30.6+.528)]))
    G['eight']=diff(nbox(0,W,0,CAP),sl(16.2,38.6),sl(51,TP),poly([(-1,40.3),(3,44.8),(-1,49.3)]),poly([(W+1,40.3),(W-3,44.8),(W+1,49.3)]))
    # question mark: the bowl of the 2, its spine turning down into a centred neck
    hw=9.4; ql=m-hw
    qt=op(sm,poly([(-1,CAP+1),(W+1,CAP+1),(W+1,44),(W,44),(xl,29),(ql,29),(ql,47.9+.531*(ql+1)),(-1,47.9)]),I)
    G['question']=union(qt,poly([(ql,dh+9),(m+hw,dh+9),(m+hw,43),(ql,45)]),shift(dot,m-SW/2,0))
    G['zero']=diff(nbox(0,W-3,0,CAP),sl(16.2,TP,(W-3)/2,w0*.9))
    G['four']=diff(G['four'],poly([(W-SW-9.8,38),(W-SW+1.2,38),(W-SW+1.2,63)]))
if True:
    # ================= Revised 3 figures (approved by Sao 2026-12-28) =================
    # Sao's redraws (Figma frame number-revised-3) put back on the Bold's own walls, gap and corners.
    HT=38.; HB=22.; AR=CAP-16.64
    arm=[(0,CAP),(W,CAP)]
    # 2: spine lowered until its opening is as wide as every other gap (80 units, measured square to the cut)
    d2=4.35
    G['two']=pmap(G['two'],lambda x,y:(x,y-d2) if (28<y<34 and abs(x-x2)<.01 and y>33) or (abs(x-39.56)<.6 and y<46) or (abs(x-42.79)<.1 and y<48) or (x>44.7 and 50<y<55) or (abs(x-27.45)<.02 and y<60) or (x<5.3 and 38<y<48) else (x,y))
    # 3: flat roof (Sao's pick 3B): arm of the 7, one diagonal, bowl with the family corner
    # Sao, 2026-12-28: no stepped "shoulder bone" where the diagonal lands; it runs straight into one plain curve
    BT=54.2; sl3=1.42; tx=11.2; R3=13.; th=math.radians(17)
    xo=W-R3+R3*math.sin(th); yo=BT-R3*(1-math.cos(th))      # landing point, a little way down the curve
    yk3=yo+(W-xo)*sl3
    hz=20.6; xi=lambda y:xo-hz+(y-yo)/sl3; yi=lambda x:yo+(x-xo+hz)*sl3
    def three3(rise):
        q=P(); n=q.getPen(); k=.5523
        a0=math.pi/2-th; kk=4/3*math.tan(a0/4)*R3; ex=(W-R3+R3*math.sin(th),BT-R3+R3*math.cos(th))
        n.moveTo((0,CAP)); n.lineTo((W,CAP)); n.lineTo((W,yk3)); n.lineTo(ex)
        n.curveTo((ex[0]+kk*math.cos(th),ex[1]-kk*math.sin(th)),(W,BT-R3+kk),(W,BT-R3))
        for q_ in [(W,20),(tx,20),(tx,yi(tx)),(xi(AR),AR),(5.08,AR),(0,CAP-19.64)]: n.lineTo(q_)
        n.closePath(); q=simp(q)
        low=op(nbox(0,W,0,60),poly([(-1,-1),(W+1,-1),(W+1,37),(-1,37)]),I)
        cut=[(-1,40),(-1,30.6+.528),(xl,30.6-c),(m,30.6-c),(m,37.1),(tx,37.1),(tx,40)]
        if rise: cut[1:4]=[(-1,18.4-.528),(xl,18.4+c),(m,18.4+c)]
        return diff(union(q,low),sl(16.2,37.1),poly(cut))
    G['three']=three3(True)      # rising cut, the same finish as 5 and 9
    # 4: Sao's wider triangle and the flared stub of the Đ bar on the right
    sx=4.1; st=3.8; x1=W+sx; x0=x1-SW
    stm=poly([(x0-2,0),(x1+1.6,0),(x1,5.88),(x1,CAP-5.88),(x1+1.6,CAP),(x0,CAP),(x0,5.88)])
    sf=CAP-HT; dx=17.6; k4=(x0)/sf     # outer diagonal reaches the top exactly at the stem
    dia=poly([(0,HB),(0,HT),(x0,CAP),(x0+3,CAP),(x0+3,HB)])
    ci=x0+1.2; cn=poly([(dx,HT),(ci,HT),(ci,HT+(ci-dx)/k4)])
    G['four']=union(diff(union(stm,dia),cn),poly([(x1-3,HB),(x1+st,HB-1.4),(x1+st,HT+1.4),(x1-3,HT)]))
    # 5: square top left, Sao's round elbow, Sao's rising cut
    up=op(nbox(0,W,ft,CAP+20,corners="bl"),poly([(-1,ft-1),(xl,ft-1),(xl,CAP),(-1,CAP)]),I)
    bw=diff(op(nbox(0,W,0,58.4),poly([(-1,-1),(W+1,-1),(W+1,60),(xl,60),(xl,ft),(-1,ft)]),I),sl(16.2,ft),poly([(-1,25.1-.528),(xl,25.1+c),(m,25.1+c),(m,ft),(-1,ft)]))
    G['five']=union(poly([(0,CAP),(W,CAP),(W,CAP-19.64),(W-3.63,AR),(0,AR)]),up,poly([(xl-1,ft),(xl+3,ft),(xl+3,58.4),(xl-1,58.4)]),bw)
    # 6: the bowl gets the round corner Sao gave the 9; 9 is the same shape turned around
    six_=diff(union(nbox(0,W,0,54.2,corners="tr br bl"),op(nbox(0,W,0,CAP),poly([(-1,40),(xl+3,40),(xl+3,62),(xr,62),(W+1,62+c+.528+.0),(W+1,CAP+1),(-1,CAP+1)]),I)),sl(16.2,38.4),sl(56,TP),poly([(xl,54.2),(W+1,54.2),(W+1,62+c+.528),(xr,62),(xl,62)]))
    G['six']=six_; G['nine']=rot180(six_,W/2,CAP/2)
    # 7: pillar (Sao's pick 7B)
    pl=11.6; pr=pl+SW; s7=1.85; yk=60.6
    ye=yk-(W-pr)*s7; hx=20.2           # hx: horizontal width of the diagonal
    yn=ye+ (pr-hx-pl)*-s7
    xn=27.3; ynb=ye+(xn-(pr-hx))*s7
    G['seven']=poly([(0,CAP),(W,CAP),(W,yk),(pr,ye),(pr,5.88),(pr+2,0),(pl-2,0),(pl,5.88),(pl,yn),(xn,ynb),(xn,AR),(5.08,AR),(0,CAP-19.64)])
    # 8: Sao's split waist, shorter and open enough to hold at small sizes
    hh=1.6; dp=4.4; rr=2.7
    def tier(y0,y1,cs):
        # outer end carries the family corner, the waist end a single small one
        q=nbox(0,W,y0,y1,corners=cs); e=y0 if 't' in cs else y1; s_=1 if 't' in cs else -1
        k=diff(poly([(-1,e-s_),(rr,e-s_),(rr,e+s_*rr),(-1,e+s_*rr)]),circ(rr,e+s_*rr,rr))
        return diff(q,k,shift(k,W,0,-1,1))
    def circ(cx,cy,r):
        q=P();n=q.getPen();h=.5523*r
        n.moveTo((cx+r,cy));n.curveTo((cx+r,cy+h),(cx+h,cy+r),(cx,cy+r));n.curveTo((cx-h,cy+r),(cx-r,cy+h),(cx-r,cy));n.curveTo((cx-r,cy-h),(cx-h,cy-r),(cx,cy-r));n.curveTo((cx+h,cy-r),(cx+r,cy-h),(cx+r,cy));n.closePath();return q
    mid=44.8
    G['eight']=diff(union(tier(mid+hh,CAP,"tl tr"),tier(0,mid-hh,"bl br"),poly([(dp,mid-3),(W-dp,mid-3),(W-dp,mid+3),(dp,mid+3)])),sl(16.2,38.6),sl(51,TP))
    # ?: keeps the wider opening of the 2 it is built from
    G['question']=pmap(G['question'],lambda x,y:(x,y-d2) if x>12.9 and 41<y<60 else (x,y))
if True:
    # ================= Draft 0.4: comma, W, S from Sao's redraw (2026-12-30) =================
    # Traced from Sao's picture, then set to the font's cap height, baseline and dot size.
    u=lambda *q:poly([(x/S,y/S) for x,y in q])
    # W: splayed outer strokes. Sao's drawing is 677 high (17 to 694); stretched to 0-700, width kept.
    hw_=337.5; vy=lambda y:(y-17)*700/677
    half=[(0,694),(17,661),(149,53),(143,17),(281,17),(281,54),(325,328)]
    top_=[(292,694),(294,661),(239,383),(208,383),(150,661),(155,694)]      # second drawing, Sao 2026-12-30: wider notches, slimmer outer strokes
    R_=lambda l:[(2*hw_-x,y) for x,y in l][::-1]
    G['W']=u(*[(x,round(vy(y))) for x,y in half+R_(half)+R_(top_)[::1]+top_]); SRC['W']='figma'
    # S: both terminals cut back by the same 23 units (Sao, 2026-12-30: the top opening looked smaller than the bottom).
    # S_DRAWN=1 gives the uneven first sketch (top 10), for comparison only.
    dn_=23/S; up_=(10 if os.environ.get('S_DRAWN') else 23)/S
    G['S']=pmap(G['S'],lambda x,y:(x,y+up_) if (x>27 and 50<y<62 and (x>44.7 and y<54 or y>60.5)) else ((x,y-dn_) if (x<18 and 30<y<42 and (x<.5 or y<33)) else (x,y)))
    # comma: Sao's two tails, head the same dot as the period, standing on the baseline
    # five, six, nine on the diagonal of 2 and S, round elbow (Sao, 2026-12-30).
    # FIVE=square: the 5 with a sharp elbow. FIVE=shelf / SIXNINE=shelf: the 0.3 shapes.
    AND=lambda p,q:pathops.op(p,q,pathops.PathOp.INTERSECTION)
    bx=lambda x0,y0,x1,y1:u((x0,y0),(x1,y0),(x1,y1),(x0,y1))
    snap=lambda p:pmap(tidy(p),lambda x,y:({135:134,213:214}.get(round(x*S),round(x*S))/S,round(y*S)/S))   # whole units, walls stay vertical
    t2=shift(G['two'],-bounds(G['two'])[0],0); t5=flipv(t2,CAP/2)       # both start at x=0, 350 wide
    if os.environ.get('SIXNINE')!='shelf':
        top=AND(t2,bx(-5,500,400,800))                       # closed bowl: roof of the 2
        low=AND(t5,bx(-5,-10,400,265))                       # foot and right stem
        end=AND(t5,bx(-5,200,136,300))                       # cut-back end, lower left
        spn=union(AND(t5,bx(-5,250,350,440)),u((0,438),(30,400),(214,300),(214,200),(350,200),(350,510),(214,510),(214,427),(134,471),(134,510),(0,510)))
        n9=snap(union(top,low,end,spn)); r6=rot180(n9,bounds(n9)[2]/2,CAP/2)
        for g_,p_ in (('nine',n9),('six',r6)): G[g_]=shift(p_,round(bounds(G[g_])[0]*S)/S-bounds(p_)[0],0)
    if os.environ.get('FIVE')!='shelf':
        if os.environ.get('FIVE')=='square': t5=union(t5,u((0,470),(0,385),(41,362.8),(60,470)))
        G['five']=shift(snap(t5),round(bounds(G['two'])[0]*S)/S,0)
    CM=os.environ.get('COMMA','2'); z=SW*S/137; q=P(); n=q.getPen()
    X=lambda x,y:(x*z/S,(y-11.5)*z/S)
    if CM=='1':
        n.moveTo(X(137,75)); n.lineTo(X(137,-77)); _arc(n,X(137,-77),X(115,-99),X(115,-77)); n.lineTo(X(48,-99)); n.lineTo(X(48,-46)); n.lineTo(X(66,-46)); _arc(n,X(66,-46),X(70,-42),X(66,-42)); n.lineTo(X(70,75)); n.closePath()
    else:
        n.moveTo(X(137,75)); n.lineTo(X(137,-27)); _arc(n,X(137,-27),X(65,-99),X(65,-27)); n.lineTo(X(44,-99)); n.lineTo(X(44,-46)); n.lineTo(X(52,-46)); _arc(n,X(52,-46),X(68,-30),X(52,-30)); n.lineTo(X(68,75)); n.closePath()
    if NEWM:                                   # Sao, 2026-12-30: shorter, rounder tail
        q=P(); n=q.getPen(); X=lambda x,y:(x/S,y/S)
        n.moveTo(X(149,64)); n.lineTo(X(149,-2)); _arc(n,X(149,-2),X(59,-92),X(59,-2)); n.lineTo(X(48,-92)); n.lineTo(X(48,-40)); _arc(n,X(48,-40),X(72,-16),X(48,-16)); n.lineTo(X(72,64)); n.closePath()
    G['comma']=union(dot,simp(q)); SRC['comma']='figma'
    y2=239/S if NEWM else 44.8-dh/2+4          # upper dot of ; and :
    G['colon']=union(dot,shift(dot,0,y2))
    if NEWM: G['colon']=shift(G['colon'],0,(CAP-bounds(G['colon'])[3])/2)      # centred on the letter height (Sao, 2026-12-30)
    if os.environ.get('FOLLOW','1')=='1':      # glyphs that carry the comma
        G['semicolon']=union(G['comma'],shift(dot,0,y2))
        q_=shift(G['comma'],0,CAP-dh); G['quoteright']=q_; b_=bounds(q_)
        G['quoteleft']=rot180(q_,SW/2,(b_[1]+b_[3])/2)
        G['quotedblright']=union(q_,shift(q_,SW+5)); G['quotedblleft']=union(G['quoteleft'],shift(G['quoteleft'],SW+5))
DB=(42, 150, 'flare')
if DB:
    ov,ht,sty=DB[:3]; ov/=S; ht/=S; y0=44.8-ht/2; y1=44.8+ht/2; x0=2-ov; xe=10
    if sty=='square': bar=poly([(x0,y0),(xe,y0),(xe,y1),(x0,y1)])
    if sty=='flare':
        k=1.6; w=ov*.62; bar=poly([(x0,y0-k),(x0+w,y0),(xe,y0),(xe,y1),(x0+w,y1),(x0,y1+k)])
    if sty=='step':
        r=1.5; q=2.6; p=P(); n=p.getPen()
        n.moveTo((xe,y0)); n.lineTo((x0+r+q,y0)); _arc(n,(x0+r+q,y0),(x0+r,y0+r),(x0+r+q,y0+r)); _arc(n,(x0+r,y0+r),(x0,y0+r+q),(x0+r,y0+r+q)); n.lineTo((x0,y1-r-q)); _arc(n,(x0,y1-r-q),(x0+r,y1-r),(x0+r,y1-r-q)); _arc(n,(x0+r,y1-r),(x0+r+q,y1),(x0+r+q,y1-r)); n.lineTo((xe,y1)); n.closePath(); bar=simp(p)
    G['Dcroat']=union(G['D'],bar)
    if len(DB)>3:
        gw=TARGET/S; a=(21.07+27.6)/2-gw/2; G['Dcroat']=union(G['Dcroat'],poly([(a-3,y0),(a+gw/2,y0),(a+gw/2,y1),(a-3,y1)]))
# ---------------------------------------------------------------- spacing
# sidebearings in px (straight stems with flared feet 4.4, rounds 3.4,
# diagonals 1.0, open sides 2.0). Draft values, tuned on the proofs.
ST, RD, DG, OP = 7.0, 5.6, 2.2, 3.6
SB = dict(A=(DG, DG), B=(ST, RD), C=(RD, OP), D=(ST, RD), Dcroat=(ST, RD), E=(ST, OP), F=(ST, OP), G=(RD, RD),
          H=(ST, ST), I=(ST, ST), J=(2.4, ST), K=(ST, DG), L=(ST, 2.4), M=(ST, ST), N=(ST, ST),
          O=(RD, RD), Ohorn=(RD, 2.5), P=(ST, RD), Q=(RD, RD), R=(ST, DG), S=(RD, RD), T=(1.8, 1.8),
          U=(ST, ST), Uhorn=(ST, 2.5), V=(DG, DG), W=(DG, DG), X=(DG, DG), Y=(DG, DG), Z=(3.6, 3.6),
          zero=(RD, RD), one=(2.6, ST), two=(RD, RD), three=(RD, RD), four=(2.2, 2.6), five=(ST, RD),
          six=(RD, RD), seven=(2.6, 2.0), eight=(RD, RD), nine=(RD, RD),
          periodcentered=(4.0, 4.0), period=(3.0, 3.0), comma=(3.0, 3.0), colon=(3.0, 3.0), semicolon=(3.0, 3.0), exclam=(3.5, 3.5),
          question=(RD, RD), hyphen=(3.0, 3.0), endash=(2.0, 2.0), emdash=(2.0, 2.0), slash=(0.5, 0.5),
          quotesingle=(3.0, 3.0), quotedbl=(3.0, 3.0), quoteright=(2.5, 2.5), quoteleft=(2.5, 2.5),
          quotedblright=(2.5, 2.5), quotedblleft=(2.5, 2.5), parenleft=(3.4, 1.5), parenright=(1.5, 3.4))

if DB: SB["Dcroat"]=(ST-max(0,-bounds(G["Dcroat"])[0]),RD)
# ---- Horn (Sao, 2026-12-30). HORN: near (default: step kept, horn tucked in by HD=36) | step | old | sao | flat | wall
HORN = os.environ.get("HORN", "near")
def horn(w, top=837, hb=735, roof=700, r=68, left=-36, inner=12, tail=75, wd=117):
    """Horn on a letter whose right wall is at x=w (font units). hb: bottom of the head, roof: where the tail lands."""
    X = lambda x, y: ((w + x) / S, y / S); a = 11; R_ = left + wd; h = P(); n = h.getPen()
    b0 = roof - tail
    n.moveTo(X(left + 2*a, top)); n.lineTo(X(R_ - 2*a, top)); _arc(n, X(R_ - 2*a, top), X(R_ - a, top - a), X(R_ - 2*a, top - a))
    _arc(n, X(R_ - a, top - a), X(R_, top - 2*a), X(R_ - a, top - 2*a)); n.lineTo(X(R_, b0 + r)); _arc(n, X(R_, b0 + r), X(R_ - r, b0), X(R_ - r, b0 + r))
    n.lineTo(X(-40, b0)); n.lineTo(X(-40, roof)); n.lineTo(X(inner - 5, roof)); _arc(n, X(inner - 5, roof), X(inner, roof + 5), X(inner - 5, roof + 5))
    n.lineTo(X(inner, hb)); n.lineTo(X(left + 2*a, hb)); _arc(n, X(left + 2*a, hb), X(left + a, hb + a), X(left + 2*a, hb + a))
    _arc(n, X(left + a, hb + a), X(left, hb + 2*a), X(left + a, hb + 2*a)); n.lineTo(X(left, top - 2*a)); _arc(n, X(left, top - 2*a), X(left + a, top - a), X(left + a, top - 2*a))
    _arc(n, X(left + a, top - a), X(left + 2*a, top), X(left + 2*a, top - a)); n.closePath()
    return simp(h)
if HORN != "old":
    bx_ = lambda x0, y0, x1, y1: poly([(x0/S, y0/S), (x1/S, y0/S), (x1/S, y1/S), (x0/S, y1/S)])
    if HORN == "sao":
        G["Uhorn"] = union(G["U"], horn(364.5, 815, 719)); G["Ohorn"] = union(G["O"], horn(350, 815, 719, left=-30, inner=17), bx_(306, 610, 350, 700))
    else:
        G["Uhorn"] = union(G["U"], horn(364.5))
        if HORN == "flat": G["Ohorn"] = union(G["O"], horn(350), bx_(200, 600, 350, 700))
        if HORN == "step": G["Ohorn"] = union(G["O"], horn(350, roof=677), bx_(200, 580, 350, 677))
        if HORN == "near":                                         # step kept, horn moved in by HD, narrower head
            hd = float(os.environ.get("HD", 36)); k = dict(left=-36 - hd + 6, inner=12 - hd, wd=float(os.environ.get("HW", 108)), tail=float(os.environ.get("HT", 66)), top=float(os.environ.get("HY", 821)), hb=float(os.environ.get("HY", 821)) - 96)
            G["Uhorn"] = union(G["U"], horn(364.5, **k)); G["Ohorn"] = union(G["O"], horn(350, roof=677, **k), bx_(200, 580, 340, 677), bx_(300, 614, 350, 640) if hd > 60 else bx_(300, 600, 350, 630))
        if HORN == "wall": G["Ohorn"] = union(G["O"], horn(350, roof=606, inner=12))
    SRC["Uhorn"] = SRC["Ohorn"] = "draft"

# ---- Vietnamese
COMB = {"́": "acute", "̀": "grave", "̉": "hook", "̃": "tilde",
        "̣": "dotbelow", "̆": "breve", "̂": "circumflex"}
BASES = {"A": "A", "E": "E", "I": "I", "O": "O", "U": "U", "Y": "Y", "D": "D"}

def cx_of(name):
    b = bounds(G[name])
    if name in ("Ohorn", "Uhorn"):
        return (G["O" if name == "Ohorn" else "U"] and bounds(G[name[0]]))[2] / 2
    return (b[0] + b[2]) / 2

def place_above(m, cx, ybot, how="center"):
    b = bounds(M[m])
    w = b[2] - b[0]
    if m == "acute":
        x = cx - (w / 2 - 12 / S if NEWM else 4.5)      # optical centre, 12 units right of the letter's
    elif m == "grave":
        x = cx - (w / 2 + 12 / S if NEWM else w - 4.5)
    else:
        x = cx - w / 2
    return shift(M[m], x, ybot)

def compose(base, marks):
    parts = [G[base]]
    cx = cx_of(base)
    top = CAP + GAP
    below = [m for m in marks if m == "dotbelow"]
    above = [m for m in marks if m != "dotbelow"]
    if above:
        first = above[0]
        air = 26 / S if NEWM else 2.5
        if first == "tilde" and base in ("Ohorn", "Uhorn") and HORN != "old":
            # beside the horn: a tilde 50 units narrower, ending 24 units before the horn head
            t_ = pmap(M["tilde"], lambda x, y: (x - 50 / S * min(1, max(0, (x * S - 85) / 95)), y))
            hx = min(x for c in G[base].contours for v, a in c.segments for x, y in a if y > 730 / S)
            parts.append(shift(t_, hx - 24 / S - bounds(t_)[2], top))
        else:
            parts.append(place_above(first, cx, top))
        mb = bounds(M[first])
        if len(above) > 1:
            t = above[1]
            if first == "circumflex":
                cw = mb[2] - mb[0]
                right = cx + cw / 2
                if t == "tilde":
                    parts.append(place_above("tilde", cx, top + (mb[3] - mb[1]) + air))
                else:
                    tb = bounds(M[t])
                    y = top + {"acute": 6.0, "grave": 6.0, "hook": 2.5}[t]
                    x = right - 3.0
                    if NEWM:
                        # circumflex stays centred on the letter; the tone rides on its right slope (Sao, 2026-12-30)
                        y = top + {"acute": 84, "grave": 78, "hook": 60}[t] / S
                        x = cx + {"acute": 111, "grave": 55, "hook": 107}[t] / S
                    parts.append(shift(M[t], x, y))
            else:   # breve + tone: tone centred above
                parts.append(place_above(t, cx, top + (mb[3] - mb[1]) + air))
    if below:
        cx = cx_of(base)
        db = bounds(M["dotbelow"])
        parts.append(shift(M["dotbelow"], cx - (db[2] - db[0]) / 2, -GAP - (db[3] - db[1]) - 0.4))
    return union(*parts)

VI = ("AÁÀẢÃẠĂẮẰẲẴẶÂẤẦẨẪẬEÉÈẺẼẸÊẾỀỂỄỆIÍÌỈĨỊOÓÒỎÕỌÔỐỒỔỖỘƠỚỜỞỠỢ"
      "UÚÙỦŨỤƯỨỪỬỮỰYÝỲỶỸỴ")
CMAP = {}
for ch in VI:
    nfd = unicodedata.normalize("NFD", ch)
    base, marks = nfd[0], [c for c in nfd[1:]]
    if "̛" in marks:
        base = "Ohorn" if base == "O" else "Uhorn"
        marks = [m for m in marks if m != "̛"]
    names = [COMB[m] for m in marks]
    # Vietnamese order: vowel modifier first, then tone
    names.sort(key=lambda n: 0 if n in ("breve", "circumflex") else 1)
    if not names:
        gname = base if base not in "AEIOUY" else base
        CMAP[ord(ch)] = gname
        continue
    gname = "uni%04X" % ord(ch)
    G[gname] = compose(base, names); SRC[gname] = "composed"
    CMAP[ord(ch)] = gname

for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
    CMAP[ord(c)] = c
CMAP[0x0110] = "Dcroat"; CMAP[0x01A0] = "Ohorn"; CMAP[0x01AF] = "Uhorn"
for n, cp in dict(zero=0x30, one=0x31, two=0x32, three=0x33, four=0x34, five=0x35, six=0x36,
                  seven=0x37, eight=0x38, nine=0x39, period=0x2E, comma=0x2C, colon=0x3A,
                  semicolon=0x3B, exclam=0x21, question=0x3F, hyphen=0x2D, endash=0x2013,
                  emdash=0x2014, slash=0x2F, quotesingle=0x27, quotedbl=0x22, quoteright=0x2019,
                  quoteleft=0x2018, quotedblright=0x201D, quotedblleft=0x201C,
                  parenleft=0x28, parenright=0x29, periodcentered=0xB7).items():
    CMAP[cp] = n
# caps-only: lowercase codepoints show the capitals
for cp, g in list(CMAP.items()):
    lo = chr(cp).lower()
    if len(lo) == 1 and ord(lo) != cp and ord(lo) not in CMAP:
        CMAP[ord(lo)] = g
for mk in ("acute", "grave", "hook", "tilde", "dotbelow", "breve", "circumflex"):
    pass

# ---------------------------------------------------------------- build
def sb_for(name):
    if name in SB:
        return SB[name]
    if name.startswith("uni"):
        ch = chr(int(name[3:], 16))
        nfd = unicodedata.normalize("NFD", ch)
        b = nfd[0]
        if "̛" in nfd:
            return SB["Ohorn" if b == "O" else "Uhorn"]
        return SB.get(b, (3, 3))
    return (3, 3)

def build():
    order = [".notdef", "space"] + [n for n in G]
    charstrings, metrics = {}, {}
    for name in order:
        if name == ".notdef":
            pen = T2CharStringPen(500, None)
            pen.moveTo((50, 0)); pen.lineTo((450, 0)); pen.lineTo((450, 700)); pen.lineTo((50, 700)); pen.closePath()
            charstrings[name] = pen.getCharString(); metrics[name] = (500, 50); continue
        if name == "space":
            pen = T2CharStringPen(260, None); charstrings[name] = pen.getCharString(); metrics[name] = (260, 0); continue
        p = G[name]
        b = bounds(p)
        if name.startswith("uni") and not name.endswith("comb"):
            # space accented letters by their base letter, so an accent never opens a hole in the word
            nfd = unicodedata.normalize("NFD", chr(int(name[3:], 16)))
            b = bounds(G[nfd[0] + ("horn" if "\u031b" in nfd else "")])
        if name.endswith("comb"):
            lsb, rsb = 0, 0
            # zero-width combining marks, centred on origin, above cap
            p2 = shift(p, -(b[2] - b[0]) / 2 - b[0], CAP + GAP if name != "dotbelowcomb" else -GAP - (b[3] - b[1]))
            p2 = shift(p2, 0, 0, S, S)
            pen = T2CharStringPen(0, None); p2.draw(pen)
            charstrings[name] = pen.getCharString(); metrics[name] = (0, int(round(bounds(p2)[0]))); continue
        lsb, rsb = sb_for(name)
        p2 = shift(p, -b[0] + lsb, 0)
        p2 = shift(p2, 0, 0, S, S)
        bb = bounds(p2)
        adv = int(round((b[2] - b[0] + lsb + rsb) * S))
        pen = T2CharStringPen(adv, None); p2.draw(pen)
        charstrings[name] = pen.getCharString()
        metrics[name] = (adv, int(round(bb[0])))
    fb = FontBuilder(1000, isTTF=False)
    fb.setupGlyphOrder(order)
    cmap = dict(CMAP); cmap[0x20] = "space"; cmap[0xA0] = "space"
    fb.setupCharacterMap(cmap)
    fb.setupCFF("HueCitadelDisplay-Bold", {"FullName": "Hue Citadel Display Bold", "FamilyName": "Hue Citadel Display", "Weight": "Bold"}, charstrings, {})
    fb.setupHorizontalMetrics(metrics)
    fb.setupHorizontalHeader(ascent=1080, descent=-260)
    fb.setupNameTable({"familyName": "Hue Citadel Display", "styleName": "Bold", "fullName": "Hue Citadel Display Bold",
                       "psName": "HueCitadelDisplay-Bold", "uniqueFontIdentifier": "0.400;HueCitadelDisplay-Bold",
                       "version": "Version 0.400; draft", "copyright": "Draft for review. Designer: Sao."})
    fb.setupOS2(usWeightClass=700, fsSelection=0x20, sTypoAscender=1080, sTypoDescender=-260, sTypoLineGap=0, usWinAscent=1100, usWinDescent=280,
                sCapHeight=700, sxHeight=700, achVendID="NONE")
    fb.setupPost(); fb.font['head'].macStyle = 1; fb.font['head'].fontRevision = 0.4
    fea = KERN_FEA
    addOpenTypeFeaturesFromString(fb.font, fea)
    os.makedirs(OUT, exist_ok=True)
    fb.save(os.path.join(OUT, "HueCitadelDisplay-Bold.otf"))
    fb.font.flavor = "woff2"
    fb.save(os.path.join(OUT, "HueCitadelDisplay-Bold.woff2"))
    return fb.font

# minimal draft kerning (font units)
KERN_FEA = """
languagesystem DFLT dflt;
languagesystem latn dflt;
@A = [A uni00C1 uni00C0 uni1EA2 uni00C3 uni1EA0 uni0102 uni1EAE uni1EB0 uni1EB2 uni1EB4 uni1EB6 uni00C2 uni1EA4 uni1EA6 uni1EA8 uni1EAA uni1EAC];
@Y = [Y uni00DD uni1EF2 uni1EF6 uni1EF8 uni1EF4];
feature kern {
  pos [uni1EBE uni1EC0 uni1EC2] [quoteright quotedblright quotesingle quotedbl] 90;
  pos [uni1EA4 uni1EA6 uni1EA8 uni1ED0 uni1ED2 uni1ED4] [quoteright quotedblright quotesingle quotedbl] 50;
  pos T @A -40; pos @A T -40;
  pos V @A -30; pos @A V -30;
  pos W @A -30; pos @A W -30; pos W comma -30; pos W period -30;
  pos @Y @A -30; pos @A @Y -30;
  pos L T -60; pos L V -50; pos L @Y -50; pos L quoteright -80; pos L quotesingle -80;
  pos P @A -30; pos F @A -25;
  pos T comma -50; pos T period -50; pos V comma -40; pos V period -40;
  pos @Y comma -40; pos @Y period -40; pos P comma -40; pos P period -40;
} kern;
"""

if __name__ == "__main__":
    f = build()
    print("glyphs:", len(f.getGlyphOrder()), "cmap:", len(f.getBestCmap()))
    import json
    json.dump(SRC, open(os.path.join(OUT, "glyph-sources.json"), "w"), ensure_ascii=False, indent=1)
