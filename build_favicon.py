from pathlib import Path
from io import BytesIO
from PIL import Image
import re
import base64

root = Path(__file__).parent
html = (root / "index.html").read_text(encoding="utf-8")
match = re.search(r'data:image/png;base64,([^"]+)', html)
if not match:
    raise SystemExit("Logo embedded não encontrado")
image = Image.open(BytesIO(base64.b64decode(match.group(1)))).convert("RGBA")
size = image.height
symbol = image.crop((0, 0, size, size))
res = symbol.resize((64, 64), Image.Resampling.LANCZOS)
assets = root / "assets"
assets.mkdir(parents=True, exist_ok=True)
res.save(assets / "odniki-mark.png", optimize=True)
print(f"favicon={assets / 'odniki-mark.png'} dimensions={image.size} icon={res.size}")
