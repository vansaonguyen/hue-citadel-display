"""Render README specimens directly from the released OTFs.

Requires Pillow 11.3.0 and tools/requirements.txt.
"""
from pathlib import Path
import unicodedata
import json

from PIL import Image, ImageDraw, ImageFont
from fontTools.pens.basePen import BasePen
from fontTools.ttLib import TTFont

root = Path(__file__).resolve().parents[1]
BG, FG, ACCENT, LINE = "#121418", "#f0e5cb", "#e8ad30", "#343940"
WIDTH, PAD = 1760, 88
WEIGHTS = ("Light", "Regular", "Medium", "SemiBold", "Bold")
VERSION = json.loads((root / "fonts/release.json").read_text())["version"]


def font(size, weight="Bold"):
    return ImageFont.truetype(str(root / f"fonts/otf/HueCitadelDisplay-{weight}.otf"), size)


def fit(text, size, width, weight="Bold"):
    while font(size, weight).getlength(text) > width:
        size -= 1
    return font(size, weight)


hero = Image.new("RGB", (WIDTH, 838), BG)
draw = ImageDraw.Draw(hero)
headline = "HUẾ THƯƠNG"
headline_font = fit(headline, 400, WIDTH - 2 * PAD)
draw.text(((WIDTH - headline_font.getlength(headline)) / 2, 112), headline, font=headline_font, fill=FG, anchor="lt")
draw.line((PAD, 535, WIDTH - PAD, 535), fill=LINE, width=2)
COLUMN = (WIDTH - 2 * PAD - 284) / 4      # five columns, the last one ends at the margin
for i, weight in enumerate(WEIGHTS):
    x = PAD + i * COLUMN
    draw.text((x, 594), weight.upper(), font=font(30), fill=ACCENT, anchor="lt")
    draw.text((x, 650), "NGỌ MÔN", font=font(88, weight), fill=FG, anchor="lt")
draw.text((PAD, 790), f"VERSION {VERSION}", font=font(22, "Light"), fill=ACCENT, anchor="lt")
hero.save(root / "documentation/hue-citadel-display.png", optimize=True)
hero.save(root / "images/hue-citadel-display.png", optimize=True)  # the same picture at its old address, which other pages link to

# The five weights as nested outlines, each letter centred: Light in cream, Bold in gold, the others between them in grey
SCALE, LETTERS, UNIT = 4, "HMRỮ", 0.62
nest = Image.new("RGB", (WIDTH * SCALE, 830 * SCALE), BG)
draw = ImageDraw.Draw(nest)


class Flat(BasePen):
    """Contours as points close enough for drawing."""
    def __init__(self, glyphs):
        super().__init__(glyphs)
        self.contours = []

    def _moveTo(self, p): self.contours.append([p])
    def _lineTo(self, p): self.contours[-1].append(p)

    def _curveToOne(self, a, b, c):
        p = self.contours[-1][-1]
        for k in range(1, 25):
            t = k / 24
            u = 1 - t
            self.contours[-1].append(tuple(u**3 * p[j] + 3 * u * u * t * a[j] + 3 * u * t * t * b[j] + t**3 * c[j] for j in (0, 1)))


for weight, color in sorted(zip(WEIGHTS, (FG, "#77736a", "#77736a", "#77736a", ACCENT)), key=lambda x: x[1] in (FG, ACCENT)):
    face = TTFont(root / f"fonts/otf/HueCitadelDisplay-{weight}.otf")
    glyphs = face.getGlyphSet()
    for i, letter in enumerate(LETTERS):
        name = face.getBestCmap()[ord(letter)]
        pen = Flat(glyphs)
        glyphs[name].draw(pen)
        x = PAD + (i + 0.5) * (WIDTH - 2 * PAD) / len(LETTERS) - glyphs[name].width / 2 * UNIT
        for c in pen.contours:
            points = [((x + px * UNIT) * SCALE, (660 - py * UNIT) * SCALE) for px, py in c]
            draw.line(points + points[:2], fill=color, width=2 * SCALE, joint="curve")
nest = nest.resize((WIDTH, 830), Image.LANCZOS)
draw = ImageDraw.Draw(nest)
draw.text((PAD, 760), "LIGHT", font=font(30), fill=FG, anchor="lt")
draw.text((WIDTH - PAD, 760), "BOLD", font=font(30), fill=ACCENT, anchor="rt")
nest.save(root / "documentation/weights.png", optimize=True)

bold = TTFont(root / "fonts/otf/HueCitadelDisplay-Bold.otf")
cmap = bold.getBestCmap()
vietnamese = set("ĐƠƯÁÀẢÃẠĂẮẰẲẴẶÂẤẦẨẪẬÉÈẺẼẸÊẾỀỂỄỆÍÌỈĨỊÓÒỎÕỌÔỐỒỔỖỘỚỜỞỠỢÚÙỦŨỤỨỪỬỮỰÝỲỶỸỴ")
groups = {name: [] for name in ("LETTERS", "VIETNAMESE", "EXTENDED LATIN", "FIGURES", "SIGNS", "ARROWS", "MARKS")}
seen = set()
for cp, glyph in sorted(cmap.items()):
    c = chr(cp)
    category = unicodedata.category(c)
    if category.startswith("Z") or category == "Cf" or category == "Ll" or glyph in seen:
        continue
    seen.add(glyph)
    group = "LETTERS" if "A" <= c <= "Z" else "VIETNAMESE" if c in vietnamese else "MARKS" if category.startswith("M") else "EXTENDED LATIN" if category.startswith("L") else "FIGURES" if category.startswith("N") else "ARROWS" if 0x2190 <= cp <= 0x21FF else "SIGNS"
    groups[group].append(c)

label_font = font(29)
left, right, cell, row = 376, WIDTH - PAD, 48, 92
columns = int((right - left) // cell)
height = 180 + sum(((len(chars) + columns - 1) // columns) * row + 64 for chars in groups.values() if chars) + 90
sheet = Image.new("RGB", (WIDTH, height), BG)
draw = ImageDraw.Draw(sheet)
draw.text((PAD, 60), f"HUE CITADEL DISPLAY · {VERSION}", font=font(36), fill=FG, anchor="lt")
draw.text((WIDTH - PAD, 66), "289 GLYPHS · 434 ENCODED CHARACTERS", font=font(24, "Light"), fill=ACCENT, anchor="rt")
y = 180
for name, chars in groups.items():
    if not chars:
        continue
    draw.text((PAD, y + 10), name, font=label_font, fill=ACCENT, anchor="lt")
    for index, char in enumerate(chars):
        # Draw marks on A so their placement remains visible in the specimen.
        text = "A" + char if unicodedata.category(char).startswith("M") else char
        f = fit(text, 62, cell - 8)
        x = left + index % columns * cell
        baseline = y + 68 + index // columns * row
        draw.text((x, baseline), text, font=f, fill=FG, anchor="ls")
    y += ((len(chars) + columns - 1) // columns) * row + 64
    draw.line((PAD, y - 34, WIDTH - PAD, y - 34), fill=LINE, width=2)
draw.text((PAD, height - 60), "LOWERCASE INPUT USES CAPITAL FORMS", font=font(24, "Light"), fill=ACCENT, anchor="lt")
sheet.save(root / "documentation/characters.png", optimize=True)

# Render the real tabular substitutions through temporary cmap-mapped copies.
figures = Image.new("RGB", (WIDTH, 1500), BG)
draw = ImageDraw.Draw(figures)
draw.text((PAD, 60), f"FIGURES · VERSION {VERSION}", font=font(36), fill=FG, anchor="lt")
for index, weight in enumerate(("Light", "Regular", "Bold")):
    y = 160 + index * 430
    draw.text((PAD, y), weight.upper(), font=font(30), fill=ACCENT, anchor="lt")
    base_font = TTFont(root / f"fonts/otf/HueCitadelDisplay-{weight}.otf")
    digit_names = {cp: base_font.getBestCmap()[cp] for cp in range(48, 58)}
    for table in base_font["cmap"].tables:
        if table.isUnicode():
            for codepoint in range(48, 58):
                name = digit_names[codepoint]
                table.cmap[codepoint] = name + ".tf"
    temporary = root / f"build/preview-{weight}-tabular.otf"
    temporary.parent.mkdir(parents=True, exist_ok=True)
    base_font.save(temporary)
    for label, offset, path in (("DEFAULT", 65, root / f"fonts/otf/HueCitadelDisplay-{weight}.otf"), ("TABULAR", 235, temporary)):
        number_font = ImageFont.truetype(str(path), 190)
        draw.text((PAD, y + offset + 40), label, font=font(26, "Light"), fill=ACCENT, anchor="lt")
        draw.text((376, y + offset), "0123456789", font=number_font, fill=FG, anchor="lt")
    draw.line((PAD, y + 400, WIDTH - PAD, y + 400), fill=LINE, width=2)
figures.save(root / "documentation/figures.png", optimize=True)
registered = Image.new("RGB", (1500, 650), BG)
draw = ImageDraw.Draw(registered)
for index, weight in enumerate(("Light", "Regular", "Bold")):
    draw.text((60 + index * 490, 60), weight.upper(), font=font(36, "Regular"), fill=ACCENT, anchor="lt")
    draw.text((50 + index * 490, 210), "8®", font=font(420, weight), fill=FG, anchor="lt")
registered.save(root / "documentation/registered.png", optimize=True)
crotches = Image.new("RGB", (WIDTH, 1000), BG)
draw = ImageDraw.Draw(crotches)
draw.text((PAD, 55), f"CROTCHES · VERSION {VERSION}", font=font(34), fill=FG, anchor="lt")
for index, weight in enumerate(("Light", "Regular", "Bold")):
    y = 180 + index * 265
    draw.text((PAD, y + 50), weight.upper(), font=font(30), fill=ACCENT, anchor="lt")
    draw.text((376, y), "¥YAMWV", font=font(240, weight), fill=FG, anchor="lt")
crotches.save(root / "documentation/crotches.png", optimize=True)
symbols = Image.new("RGB", (WIDTH, 1260), BG)
draw = ImageDraw.Draw(symbols)
draw.text((PAD, 55), f"INNER RADII · VERSION {VERSION}", font=font(34), fill=FG, anchor="lt")
for index, weight in enumerate(("Light", "Regular", "Bold")):
    y = 180 + index * 350
    draw.text((PAD, y + 100), weight.upper(), font=font(30), fill=ACCENT, anchor="lt")
    draw.text((376, y), "@©®", font=font(400, weight), fill=FG, anchor="lt")
symbols.save(root / "documentation/symbols.png", optimize=True)
print(f"Rendered README specimens and figures from version {VERSION}.")
