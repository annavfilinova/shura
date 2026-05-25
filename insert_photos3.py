path = "C:/Users/annaf/Claude/shura-barber/index.html"

with open(path, "rb") as f:
    html = f.read()

# "фото в\xa0процессе" — non-breaking space после "в"
PLACEHOLDER = b'<div class="placeholder placeholder--work"><span>\xd1\x84\xd0\xbe\xd1\x82\xd0\xbe \xd0\xb2\xc2\xa0\xd0\xbf\xd1\x80\xd0\xbe\xd1\x86\xd0\xb5\xd1\x81\xd1\x81\xd0\xb5</span></div>'

def img_tag(src, alt_utf8):
    return b'<img src="' + src.encode() + b'" alt="' + alt_utf8 + b'" loading="lazy" />'

# Находим placeholder по тексту figcaption после него
replacements = [
    (b'Mid fade + \xd0\xba\xd0\xbb\xd0\xb0\xd1\x81\xd1\x81\xd0\xb8\xd0\xba\xd0\xb0 \xc2\xb7',
     img_tag("assets/work_midfade_classic.jpg", "Mid fade + \xd0\xba\xd0\xbb\xd0\xb0\xd1\x81\xd1\x81\xd0\xb8\xd0\xba\xd0\xb0".encode())),
    (b'High fade + \xd0\xba\xd0\xbb\xd0\xb0\xd1\x81\xd1\x81\xd0\xb8\xd0\xba\xd0\xb0<',
     img_tag("assets/work_6277.jpg", "High fade + \xd0\xba\xd0\xbb\xd0\xb0\xd1\x81\xd1\x81\xd0\xb8\xd0\xba\xd0\xb0".encode())),
    (b'Low fade + \xd0\xba\xd1\x80\xd0\xbe\xd0\xbf<',
     img_tag("assets/work_crop_fade.jpg", "Mid fade + \xd0\xba\xd1\x80\xd0\xbe\xd0\xbf".encode())),
    (b'\xd0\x9c\xd0\xbe\xd0\xb4\xd0\xb5\xd0\xbb\xd0\xb8\xd1\x80\xd0\xbe\xd0\xb2\xd0\xb0\xd0\xbd\xd0\xb8\xd0\xb5 + \xd0\xb1\xd1\x80\xd0\xb8\xd1\x82\xd1\x8c\xd1\x91',
     img_tag("assets/work_beard.jpg", "\xd0\x91\xd0\xbe\xd1\x80\xd0\xbe\xd0\xb4\xd0\xb0".encode())),
]

for cap_start, img in replacements:
    # Найти figcaption с нужным текстом
    cap_idx = html.find(b'<figcaption>' + cap_start)
    if cap_idx == -1:
        print("Caption not found:", cap_start[:20])
        continue

    # Найти PLACEHOLDER перед этим figcaption (ищем назад от cap_idx)
    ph_idx = html.rfind(PLACEHOLDER, 0, cap_idx)
    if ph_idx == -1:
        print("Placeholder not found before caption")
        continue

    html = html[:ph_idx] + img + html[ph_idx + len(PLACEHOLDER):]
    print("OK:", img[:50])

with open(path, "wb") as f:
    f.write(html)

print("Done")
