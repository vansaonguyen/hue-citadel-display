"""Render README specimens directly from the released 1.015 OTFs.

Requires Pillow 11.3.0 and tools/requirements.txt.
"""
from pathlib import Path
import unicodedata

from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont

root = Path(__file__).resolve().parents[1]
BG, FG, ACCENT, LINE = "#121418", "#f0e5cb", "#e8ad30", "#343940"
WIDTH, PAD = 1760, 88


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
for x, weight in zip((PAD, 730, 1380), ("Light", "Regular", "Bold")):
    draw.text((x, 594), weight.upper(), font=font(30), fill=ACCENT, anchor="lt")
    draw.text((x, 650), "NGỌ MÔN", font=fit("NGỌ MÔN", 94, WIDTH - PAD - x, weight), fill=FG, anchor="lt")
draw.text((PAD, 790), "VERSION 1.015", font=font(22, "Light"), fill=ACCENT, anchor="lt")
hero.save(root / "images/hue-citadel-display.png", optimize=True)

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
draw.text((PAD, 60), "HUE CITADEL DISPLAY · 1.015", font=font(36), fill=FG, anchor="lt")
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
sheet.save(root / "images/characters.png", optimize=True)
print("Rendered both README specimens from version 1.015.")
