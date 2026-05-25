from PIL import Image

files = [
    ("C:/Users/annaf/Downloads/Саша стрижки/редактированые/78b27f80-b722-49da-b34c-2b427df9b232.png",
     "C:/Users/annaf/Claude/shura-barber/assets/work_6277.jpg"),
    ("C:/Users/annaf/Downloads/Саша стрижки/редактированые/adb09f14-8616-43c8-be36-3119db3a6a5e.png",
     "C:/Users/annaf/Claude/shura-barber/assets/work_midfade_classic.jpg"),
    ("C:/Users/annaf/Downloads/Саша стрижки/редактированые/ba437228-d49d-4be9-acfc-04d210b391e1.png",
     "C:/Users/annaf/Claude/shura-barber/assets/work_crop_fade.jpg"),
    ("C:/Users/annaf/Downloads/Саша стрижки/редактированые/bafdec57-fbf5-428e-a307-906943f40ac1.png",
     "C:/Users/annaf/Claude/shura-barber/assets/work_beard.jpg"),
]

for src, dst in files:
    img = Image.open(src).convert("RGB")
    img.save(dst, "JPEG", quality=90, optimize=True)
    print(f"OK: {dst}")
