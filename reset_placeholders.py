import re

path = "C:/Users/annaf/Claude/shura-barber/index.html"
with open(path, encoding="utf-8") as f:
    html = f.read()

# Заменяем <img> в фигурах портфолио на плейсхолдер
html = re.sub(
    r'<img src="assets/work_[^"]+\.jpg"[^/]*/>\s*',
    '<div class="placeholder placeholder--work"><span>фото в&nbsp;процессе</span></div>\n          ',
    html
)

# Заменяем содержимое <span> внутри placeholder--work
html = re.sub(
    r'(class="placeholder placeholder--work"><span>).*?(</span>)',
    r'\1фото в процессе\2',
    html, flags=re.DOTALL
)

# Заменяем содержимое <span> внутри placeholder--video
html = re.sub(
    r'(class="placeholder placeholder--video"><span>).*?(</span>)',
    r'\1видео в процессе\2',
    html, flags=re.DOTALL
)

with open(path, "w", encoding="utf-8") as f:
    f.write(html)

print("Done")
