import pillow_heif
from PIL import Image

files = [
    ("C:/Users/annaf/Downloads/Саша стрижки/IMG_6277.HEIC", "C:/Users/annaf/Claude/shura-barber/assets/work_6277.jpg"),
    ("C:/Users/annaf/Downloads/Саша стрижки/IMG_6258.HEIC", "C:/Users/annaf/Claude/shura-barber/assets/work_6258.jpg"),
    ("C:/Users/annaf/Downloads/Саша стрижки/mid fade классика.HEIC", "C:/Users/annaf/Claude/shura-barber/assets/work_midfade_classic.jpg"),
]

for src, dst in files:
    heif = pillow_heif.read_heif(src)
    img = Image.frombytes(heif.mode, heif.size, heif.data, "raw")
    if img.mode in ("RGBA", "P"):
        img = img.convert("RGB")
    img.save(dst, "JPEG", quality=88, optimize=True)
    print(f"OK: {dst}")
