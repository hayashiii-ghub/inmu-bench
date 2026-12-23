# 本文と見出しの書体を、letters.txt の字だけにして作る。字を足すときは、足りない字を後ろに付ける
#   uv run --offline --with fonttools fonts.py 足りない字
import subprocess
import sys
import types
from pathlib import Path

# woff2 に要る brotli は Python に無いので、node の物を使う
BROTLI = "process.stdout.write(require('zlib').brotliCompressSync(require('fs').readFileSync(0)))"
sys.modules["brotli"] = types.SimpleNamespace(
    MODE_FONT=2,
    compress=lambda data, **_: subprocess.check_output(["node", "-e", BROTLI], input=data),
)

from fontTools import subset, ttLib  # noqa: E402
from fontTools.varLib import instancer  # noqa: E402

SOURCES = Path.home() / "work/projects/shigoto-video/formats"
SRC = Path(__file__).parent / "src"

letters = SRC / "letters.txt"
text = "".join(sorted({*letters.read_text(), *"".join(sys.argv[1:])} - {"\n"}))
letters.write_text(text)

for name, source, weight in [
    ("gothic", "kaisetsu/assets/fonts/NotoSansJP.ttf", (500, 700)),
    ("mincho", "sonn/assets/fonts/NotoSerifJP[wght].ttf", 900),
]:
    font = ttLib.TTFont(SOURCES / source)
    missing = [letter for letter in text if ord(letter) not in font.getBestCmap()]
    assert not missing, f"{source} に無い字: {missing}"
    # 0・13・14 は、著作権と許諾の表示
    subsetter = subset.Subsetter(subset.Options(name_IDs=[0, 1, 2, 13, 14]))
    subsetter.populate(text=text)
    subsetter.subset(font)
    font = instancer.instantiateVariableFont(font, {"wght": weight})
    font.flavor = "woff2"
    font.save(SRC / f"{name}.woff2")
