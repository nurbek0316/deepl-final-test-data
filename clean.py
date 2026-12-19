from pathlib import Path
from PIL import Image, ImageOps

SRC = Path("test_data")        # originals, stay on your laptop
DST = Path("phone_test")       # clean copies, go to GitHub

n = 0
for p in sorted(SRC.glob("*/*")):
    if p.suffix.lower() not in {".jpg", ".jpeg"}:
        continue
    img = ImageOps.exif_transpose(Image.open(p)).convert("RGB")
    clean = Image.new("RGB", img.size)
    clean.paste(img)
    out = DST / p.parent.name / (p.stem + ".jpg")
    out.parent.mkdir(parents=True, exist_ok=True)
    clean.save(out, quality=95)
    assert len(Image.open(out).getexif()) == 0, out
    n += 1
print("clean photos:", n)