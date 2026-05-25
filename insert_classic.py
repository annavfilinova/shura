path = "C:/Users/annaf/Claude/shura-barber/index.html"
with open(path, "rb") as f:
    html = f.read()

PLACEHOLDER = b'<div class="placeholder placeholder--work"><span>\xd1\x84\xd0\xbe\xd1\x82\xd0\xbe \xd0\xb2\xc2\xa0\xd0\xbf\xd1\x80\xd0\xbe\xd1\x86\xd0\xb5\xd1\x81\xd1\x81\xd0\xb5</span></div>'

# Найти первый classic-плейсхолдер — по figcaption "Классическая стрижка"
cap = b'\xd0\x9a\xd0\xbb\xd0\xb0\xd1\x81\xd1\x81\xd0\xb8\xd1\x87\xd0\xb5\xd1\x81\xd0\xba\xd0\xb0\xd1\x8f \xd1\x81\xd1\x82\xd1\x80\xd0\xb8\xd0\xb6\xd0\xba\xd0\xb0'  # "Классическая стрижка"
cap_idx = html.find(b'<figcaption>' + cap)
ph_idx = html.rfind(PLACEHOLDER, 0, cap_idx)

IMG = b'<img src="assets/work_french_crop.jpg" alt="French crop + \xd0\xbd\xd0\xb8\xd0\xb7\xd0\xba\xd0\xb8\xd0\xb9 \xd1\x84\xd0\xb5\xd0\xb9\xd0\xb4" loading="lazy" />'

html = html[:ph_idx] + IMG + html[ph_idx + len(PLACEHOLDER):]

# Обновить подпись
html = html.replace(
    "<figcaption>Классическая стрижка</figcaption>".encode("utf-8"),
    "<figcaption>French crop + низкий фейд</figcaption>".encode("utf-8"),
    1
)

with open(path, "wb") as f:
    f.write(html)
print("OK" if cap_idx != -1 else "NOT FOUND")
