"""Bring the numbers and outlines that the website stores in line with the released fonts:
the letter widths in app.js, and the nested outlines of the Weights section in weights.js."""
import json
from pathlib import Path

from fontTools.pens.basePen import BasePen
from fontTools.ttLib import TTFont

root = Path(__file__).resolve().parents[1]
LETTERS = "HMRỮ"


class Steps(BasePen):
    """Keeps the commands and the coordinates apart, so that two weights differ only in their numbers."""
    def __init__(self, glyphs):
        super().__init__(glyphs)
        self.commands, self.numbers = "", []

    def add(self, command, *points):
        self.commands += command
        self.numbers += [round(v) for p in points for v in p]

    def _moveTo(self, p): self.add("M", p)
    def _lineTo(self, p): self.add("L", p)
    def _qCurveToOne(self, a, b): self.add("Q", a, b)
    def _closePath(self): self.add("Z")


def put(path, marker, value):
    """Replace the JSON value that follows marker."""
    text = path.read_text()
    start = text.index(marker) + len(marker)
    _, length = json.JSONDecoder().raw_decode(text[start:])
    path.write_text(text[:start] + json.dumps(value, ensure_ascii=False, separators=(",", ":")) + text[start + length:])


fonts = [TTFont(root / f"fonts/otf/HueCitadelDisplay-{w}.otf") for w in ("Light", "Regular", "Bold")]
app = root / "website/app.js"
text = app.read_text()
data, _ = json.JSONDecoder().raw_decode(text[text.index("const DATA=") + 11:])
for group in data["groups"]:
    for item in group["items"]:
        item["w"] = [f["hmtx"][f.getBestCmap()[ord(item["c"])]][0] for f in fonts]
put(app, "const DATA=", data)

variable = TTFont(root / "fonts/variable/HueCitadelDisplay[wght].ttf")
letters = []
for letter in LETTERS:
    name, ends = variable.getBestCmap()[ord(letter)], []
    for weight in (300, 700):
        glyphs = variable.getGlyphSet(location={"wght": weight})
        pen = Steps(glyphs)
        glyphs[name].draw(pen)
        ends.append((pen, round(glyphs[name].width)))
    (light, a), (bold, b) = ends
    assert light.commands == bold.commands, letter
    letters.append({"c": light.commands, "light": [a, *light.numbers], "bold": [b, *bold.numbers]})
put(root / "website/weights.js", "const LETTERS = ", letters)
print("Website widths and outlines are up to date.")
