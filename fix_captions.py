path = "C:/Users/annaf/Claude/shura-barber/index.html"
with open(path, "rb") as f:
    html = f.read()

# Low fade + кроп -> Mid fade + кроп
html = html.replace(
    "<figcaption>Low fade + кроп</figcaption>".encode("utf-8"),
    "<figcaption>Mid fade + кроп</figcaption>".encode("utf-8")
)
# Моделирование + бритьё -> Моделирование бороды
html = html.replace(
    "<figcaption>Моделирование + бритьё</figcaption>".encode("utf-8"),
    "<figcaption>Моделирование бороды</figcaption>".encode("utf-8")
)

with open(path, "wb") as f:
    f.write(html)
print("Done")
