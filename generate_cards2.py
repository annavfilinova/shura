import urllib.request
import urllib.parse
import time
import os

HEADERS = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
BASE = "https://image.pollinations.ai/prompt/{prompt}?width=600&height=600&nologo=true&model=flux&seed={seed}"
OUT = "C:/Users/annaf/Claude/shura-barber/assets/"

cards = [
    ("card_fade.jpg",     43, "men's skin fade haircut close up side view, sharp gradient, dark background, professional barbershop photography, photorealistic"),
    ("card_combo.jpg",    44, "men's haircut and beard trim, styled beard clean lines, dark background, professional barbershop photography, photorealistic"),
    ("card_beard.jpg",    45, "men's beard grooming shaping close up, clean beard contour, dark background, professional barber photography, photorealistic"),
    ("card_shave.jpg",    46, "straight razor hot shave barber, warm towel, classic barbershop dark background, professional photography, photorealistic"),
    ("card_bioperm.jpg",  47, "men's bio perm curly natural hair texture, dark background, professional barbershop photography, photorealistic"),
]

for filename, seed, prompt in cards:
    dst = OUT + filename
    if os.path.exists(dst) and os.path.getsize(dst) > 10000:
        print(f"Skip (exists): {filename}")
        continue
    url = BASE.format(prompt=urllib.parse.quote(prompt), seed=seed)
    print(f"Generating {filename}...")
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=90) as r:
                data = r.read()
            with open(dst, 'wb') as f:
                f.write(data)
            print(f"  OK: {len(data)//1024} KB")
            break
        except Exception as e:
            print(f"  Attempt {attempt+1} error: {e}")
            time.sleep(15)
    time.sleep(10)

print("All done")
