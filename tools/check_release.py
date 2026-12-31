"""Verify published binaries and the downloadable archive against the release manifest."""
import hashlib
import json
from pathlib import Path
import zipfile

from fontTools.ttLib import TTFont

root = Path(__file__).resolve().parents[1]
manifest = json.loads((root / "fonts/release.json").read_text())
with zipfile.ZipFile(root / "fonts/HueCitadelDisplay.zip") as archive:
    for entry in manifest["files"]:
        path = root / entry["path"]
        data = path.read_bytes()
        assert hashlib.sha256(data).hexdigest() == entry["sha256"], path
        assert archive.read(path.name) == data, f"ZIP mismatch: {path.name}"
        font = TTFont(path)
        assert font["name"].getDebugName(5) == "Version " + manifest["version"], path
        assert len(font.getBestCmap()) == manifest["encoded_characters"], path
        assert font["maxp"].numGlyphs == manifest["glyphs"], path
        if "fvar" in font:
            axis = font["fvar"].axes[0]
            assert (axis.axisTag, axis.minValue, axis.maxValue) == ("wght", 300, 700)
            assert [i.coordinates["wght"] for i in font["fvar"].instances] == [300, 400, 700]
    assert archive.read("OFL.txt") == (root / "OFL.txt").read_bytes()

variable = root / "fonts/variable/HueCitadelDisplay[wght].woff2"
assert (root / "website" / variable.name).read_bytes() == variable.read_bytes()
for filename in ("index.html", "style.css"):
    content = (root / "website" / filename).read_text()
    assert variable.name in content, f"Missing variable font reference in {filename}"
    assert "HueCitadelDisplayVF" not in content, filename
print(f"Version {manifest['version']}: seven fonts, archive, license and website font verified.")
