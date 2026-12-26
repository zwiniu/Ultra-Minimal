#!/usr/bin/env python3
import base64
from pathlib import Path
root = Path(__file__).resolve().parents[1]
src = root / "app/src/main/assets-base64/drawable-nodpi"
dst = root / "app/src/main/res/drawable-nodpi"
dst.mkdir(parents=True, exist_ok=True)
for item in sorted(src.glob("*.png.b64")):
    target = dst / item.name.removesuffix(".b64")
    target.write_bytes(base64.b64decode(item.read_text()))
    print(target)
