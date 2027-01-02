"""Export the glyph outlines of the released OTFs as SVGs, for use in drawing apps. The font sources are in sources/."""
import argparse
import json
from pathlib import Path
import re
from xml.sax.saxutils import escape
import zipfile

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output", type=Path, default=root / "build/outlines-svg.zip")
args = parser.parse_args()
args.output.parent.mkdir(parents=True, exist_ok=True)
manifest = {"version": json.loads((root / "fonts/release.json").read_text())["version"], "provenance": "Exported from the released OTF files. The font sources are in sources/.", "weights": {}}
with zipfile.ZipFile(args.output, "w", zipfile.ZIP_DEFLATED) as archive:
    archive.writestr("README.txt", f"Hue Citadel Display {manifest['version']} outlines\n\nEvery glyph of the released OTF files as an SVG, without kerning or OpenType\nfeatures. To change the typeface, use the font sources in the repository:\nhttps://github.com/vansaonguyen/hue-citadel-display/tree/main/sources\n\nEach SVG uses font units, with the Y axis flipped for SVG display.\nmanifest.json records the advance width and Unicode mappings of each glyph.\nBlank glyphs intentionally have no path. Licensed under OFL.txt.\n")
    archive.writestr("OFL.txt", (root / "OFL.txt").read_bytes())
    for weight in ("Light", "Regular", "Medium", "SemiBold", "Bold"):
        font = TTFont(root / f"fonts/otf/HueCitadelDisplay-{weight}.otf")
        glyphs = font.getGlyphSet()
        mappings = {}
        for cp, name in font.getBestCmap().items():
            mappings.setdefault(name, []).append(f"U+{cp:04X}")
        records = []
        for index, name in enumerate(font.getGlyphOrder()):
            pen = SVGPathPen(glyphs)
            glyphs[name].draw(pen)
            bounds = BoundsPen(glyphs)
            glyphs[name].draw(bounds)
            advance = font["hmtx"].metrics[name][0]
            xmin, ymin, xmax, ymax = bounds.bounds or (0, 0, max(advance, 1), 1000)
            x = min(0, xmin) - 40
            top = max(font["hhea"].ascent, ymax) + 40
            bottom = min(font["hhea"].descent, ymin) - 40
            width = max(advance, xmax) + 40 - x
            filename = f"{weight}/{index:04d}-{re.sub(r'[^A-Za-z0-9_.-]', '_', name)}.svg"
            svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x:g} {-top:g} {width:g} {top-bottom:g}"><title>{escape(name)}</title><path transform="scale(1,-1)" d="{pen.getCommands()}"/></svg>\n'
            archive.writestr(filename, svg)
            records.append({"glyph": name, "file": filename, "advance": advance, "unicode": mappings.get(name, [])})
        manifest["weights"][weight] = records
    archive.writestr("manifest.json", json.dumps(manifest, indent=2))
print(f"Exported {sum(map(len, manifest['weights'].values()))} glyph SVGs to {args.output}")
