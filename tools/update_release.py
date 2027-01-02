"""Put a fresh build (sources/build.sh) in place as the release: fonts/, the download zip, the release manifest and the website font."""
import hashlib
import json
from pathlib import Path
import shutil
import zipfile

from fontTools.ttLib import TTFont

root = Path(__file__).resolve().parents[1]
build = root / "build/fonts"
VARIABLE = "HueCitadelDisplay[wght]"
STATIC = [f"HueCitadelDisplay-{w}" for w in ("Light", "Regular", "Medium", "SemiBold", "Bold")]
# The download holds what a designer installs or puts on a web page. The TrueType files are for Google Fonts.
DOWNLOAD = [f"otf/{n}.otf" for n in STATIC] + [f"webfonts/{n}.woff2" for n in STATIC] + [f"variable/{VARIABLE}.woff2"]
TRUETYPE = [f"ttf/{n}.ttf" for n in STATIC] + [f"variable/{VARIABLE}.ttf"]


def entry(name):
    return {"path": f"fonts/{name}", "sha256": hashlib.sha256((root / "fonts" / name).read_bytes()).hexdigest()}


for name in DOWNLOAD + TRUETYPE:
    (root / "fonts" / name).parent.mkdir(exist_ok=True)
    shutil.copyfile(build / name, root / "fonts" / name)
shutil.copyfile(build / f"variable/{VARIABLE}.woff2", root / f"website/{VARIABLE}.woff2")
font = TTFont(root / "fonts/otf/HueCitadelDisplay-Regular.otf")
manifest = {
    "version": font["name"].getDebugName(5).removeprefix("Version "),
    "glyphs": font["maxp"].numGlyphs,
    "encoded_characters": len(font.getBestCmap()),
    "weights": {"Light": 300, "Regular": 400, "Medium": 500, "SemiBold": 600, "Bold": 700},
    "variable_axis": {"tag": "wght", "minimum": 300, "default": 300, "maximum": 700},
    "files": [entry(n) for n in DOWNLOAD],
    "truetype_files": [entry(n) for n in TRUETYPE],
}
(root / "fonts/release.json").write_text(json.dumps(manifest, indent=2) + "\n")
with zipfile.ZipFile(root / "fonts/HueCitadelDisplay.zip", "w", zipfile.ZIP_DEFLATED) as archive:
    for path in [root / "fonts" / n for n in DOWNLOAD] + [root / "OFL.txt"]:
        info = zipfile.ZipInfo(path.name, (2027, 1, 2, 0, 0, 0))
        info.compress_type, info.external_attr = zipfile.ZIP_DEFLATED, 0o644 << 16
        archive.writestr(info, path.read_bytes())
print(f"Version {manifest['version']} is in fonts/ and website/.")
