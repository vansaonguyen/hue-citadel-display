"""Verify published binaries and the downloadable archive against the release manifest."""
import hashlib
import json
from pathlib import Path
import zipfile

from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen

root = Path(__file__).resolve().parents[1]
manifest = json.loads((root / "fonts/release.json").read_text())
with zipfile.ZipFile(root / "fonts/HueCitadelDisplay.zip") as archive:
    for entry in manifest["files"] + manifest.get("truetype_files", []):
        path = root / entry["path"]
        data = path.read_bytes()
        assert hashlib.sha256(data).hexdigest() == entry["sha256"], path
        if entry in manifest["files"]:
            assert archive.read(path.name) == data, f"ZIP mismatch: {path.name}"
        font = TTFont(path)
        assert font["name"].getDebugName(5) == "Version " + manifest["version"], path
        assert len(font.getBestCmap()) == manifest["encoded_characters"], path
        assert font["maxp"].numGlyphs == manifest["glyphs"], path
        if tuple(map(int, manifest["version"].split("."))) >= (1, 16):
            glyphs = font.getGlyphSet()
            for name in ("one", "four"):
                default = DecomposingRecordingPen(glyphs)
                alternate = DecomposingRecordingPen(glyphs)
                glyphs[name].draw(default)
                glyphs[name + ".tf"].draw(alternate)
                assert default.value == alternate.value, (path, name)
                assert font["hmtx"][name] == font["hmtx"][name + ".tf"], (path, name)
            assert len({glyphs[n + ".tf"].width for n in ("zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine")}) == 1, path
        if "CFF " in font:
            assert font["hhea"].numberOfHMetrics == font["maxp"].numGlyphs, path
        if "fvar" in font:
            axis = font["fvar"].axes[0]
            assert (axis.axisTag, axis.minValue, axis.maxValue) == ("wght", 300, 700)
            assert [i.coordinates["wght"] for i in font["fvar"].instances] == [300, 400, 500, 600, 700]
    assert archive.read("OFL.txt") == (root / "OFL.txt").read_bytes()

variable = root / "fonts/variable/HueCitadelDisplay[wght].woff2"
assert (root / "website" / variable.name).read_bytes() == variable.read_bytes()
for filename in ("index.html", "style.css"):
    content = (root / "website" / filename).read_text()
    assert variable.name in content, f"Missing variable font reference in {filename}"
    assert "HueCitadelDisplayVF" not in content, filename
count = len(manifest["files"]) + len(manifest.get("truetype_files", []))
print(f"Version {manifest['version']}: {count} fonts, archive, license and website font verified.")
