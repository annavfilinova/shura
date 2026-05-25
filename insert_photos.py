path = "C:/Users/annaf/Claude/shura-barber/index.html"
with open(path, encoding="utf-8") as f:
    html = f.read()

NL = "\r\n"

def fig(cat, placeholder_cap, img_src, img_alt, caption):
    old = (
        f'<figure class="work" data-cat="{cat}">{NL}'
        f'          <div class="placeholder placeholder--work"><span>фото в процессе</span></div>{NL}'
        f'          <figcaption>{placeholder_cap}</figcaption>{NL}'
        f'        </figure>'
    )
    new = (
        f'<figure class="work" data-cat="{cat}">{NL}'
        f'          <img src="{img_src}" alt="{img_alt}" loading="lazy" />{NL}'
        f'          <figcaption>{caption}</figcaption>{NL}'
        f'        </figure>'
    )
    return old, new

replacements = [
    fig("fade",
        "Mid fade + классика \xb7 ~50&nbsp;мин",
        "assets/work_midfade_classic.jpg", "Mid fade + классика",
        "Mid fade + классика \xb7 ~50&nbsp;мин"),
    fig("fade",
        "High fade + классика",
        "assets/work_6277.jpg", "High fade + классика",
        "High fade + классика"),
    fig("fade",
        "Low fade + кроп",
        "assets/work_crop_fade.jpg", "Mid fade + кроп",
        "Mid fade + кроп"),
    fig("beard",
        "Моделирование + бритьё",
        "assets/work_beard.jpg", "Моделирование бороды",
        "Моделирование бороды"),
]

for old, new in replacements:
    if old in html:
        html = html.replace(old, new, 1)
        print("OK:", img := new.split('src="')[1].split('"')[0])
    else:
        print("NOT FOUND, trying stripped search...")
        # попробуем найти по уникальной figcaption
        cap = old.split("<figcaption>")[1].split("</figcaption>")[0]
        print("  caption was:", cap[:40])

with open(path, "w", encoding="utf-8") as f:
    f.write(html)

print("Done")
