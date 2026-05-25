from PIL import Image, ImageEnhance
import numpy as np

src = "C:/Users/annaf/Claude/about_line611.jpg"
dst = "C:/Users/annaf/Claude/shura-barber/assets/about.jpg"

img = Image.open(src).convert("RGB")
w, h = img.size
print(f"Original: {w}x{h}")

# Crop to 3:4 portrait — person is centred, take middle horizontally
target_ratio = 3 / 4
new_w = int(h * target_ratio)
if new_w > w:
    new_h = int(w / target_ratio)
    top = (h - new_h) // 4   # slightly higher crop — show more top (building ceiling)
    img = img.crop((0, top, w, top + new_h))
else:
    left = (w - new_w) // 2
    img = img.crop((left, 0, left + new_w, h))

# Resize
img = img.resize((900, 1200), Image.LANCZOS)

# 1. Darken — bright airy building → moody editorial
img = ImageEnhance.Brightness(img).enhance(0.72)

# 2. Contrast pop
img = ImageEnhance.Contrast(img).enhance(1.30)

# 3. Slight desaturation → muted, editorial feel
img = ImageEnhance.Color(img).enhance(0.82)

# 4. Vignette — darkens corners, draws eye to centre
arr = np.array(img, dtype=np.float32)
rows, cols = arr.shape[:2]
Y, X = np.ogrid[:rows, :cols]
cx, cy = cols / 2, rows / 2
dist = np.sqrt(((X - cx) / (cols / 2)) ** 2 + ((Y - cy) / (rows / 2)) ** 2)
vignette = 1 - 0.40 * np.clip((dist - 0.45) / 0.55, 0, 1)
arr = arr * vignette[:, :, np.newaxis]
img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))

img.save(dst, "JPEG", quality=88, optimize=True)
print(f"Saved: {dst}")
