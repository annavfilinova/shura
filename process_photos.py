from rembg import remove
from PIL import Image, ImageFilter
import io

files = [
    "C:/Users/annaf/Claude/shura-barber/assets/work_6277.jpg",
    "C:/Users/annaf/Claude/shura-barber/assets/work_6258.jpg",
    "C:/Users/annaf/Claude/shura-barber/assets/work_midfade_classic.jpg",
]

BG_COLOR = (17, 17, 17)  # #111111

for path in files:
    print(f"Processing {path}...")
    with open(path, "rb") as f:
        data = f.read()

    result_bytes = remove(data)
    fg = Image.open(io.BytesIO(result_bytes)).convert("RGBA")

    bg = Image.new("RGBA", fg.size, (*BG_COLOR, 255))
    bg.paste(fg, mask=fg.split()[3])
    out = bg.convert("RGB")
    out.save(path, "JPEG", quality=90, optimize=True)
    print(f"  Done: {fg.size}")

print("All done.")
