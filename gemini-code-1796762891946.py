import base64

# Map the 7 uploaded photos in order to the 7 album cards:
# 1) photo_2026-12-08_21-43-40.jpg -> Перше фото разом
# 2) photo_2026-12-08_21-44-04.jpg -> Перше фото у відносинах
# 3) photo_2026-12-08_21-44-02.jpg -> Наша перша прогулянка
# 4) photo_2026-12-08_21-44-01.jpg -> Ковбаса чи суші?
# 5) photo_2026-12-08_21-43-51.jpg -> Тепер в шлемі
# 6) photo_2026-12-08_21-43-42.jpg -> Сімейна пара (обрізане)
# 7) photo_2026-12-08_21-43-38.jpg -> Останнє фото разом

photo_files = [
    "photo_2026-12-08_21-43-40.jpg",
    "photo_2026-12-08_21-44-04.jpg",
    "photo_2026-12-08_21-44-02.jpg",
    "photo_2026-12-08_21-44-01.jpg",
    "photo_2026-12-08_21-43-51.jpg",
    "photo_2026-12-08_21-43-42.jpg",
    "photo_2026-12-08_21-43-38.jpg",
]

data_uris = []
for fn in photo_files:
    with open(fn, "rb") as img_f:
        b64 = base64.b64encode(img_f.read()).decode("ascii")
        data_uris.append(f"data:image/jpeg;base64,{b64}")
    print(f"Encoded {fn}: {len(b64)} chars")

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

# Replace albumData array and initialize each card with its embedded photo immediately
old_album_block_start = "      // 7 Polaroid cards data\n      const albumData = ["
old_album_block_end = "      const albumGrid = document.getElementById('albumGrid');"

s_idx = html.index(old_album_block_start)
e_idx = html.index(old_album_block_end)

new_album_data_lines = ["      // 7 Polaroid cards data with embedded photos", "      const albumData = ["]
titles_and_notes = [
    ("Картка 01", "Перше фото разом", "З цього кадру почалася наша особлива історія 🤍", False),
    ("Картка 02", "Перше фото у відносинах", "Офіційно разом і так тепло на душі 💕", False),
    ("Картка 03", "Наша перша прогулянка", "Довгі розмови, сміх і відчуття, що час зупинився 🌸", False),
    ("Картка 04", "Ковбаса чи суші?", "Вічна дилема, але разом смакує абсолютно все 😋", False),
    ("Картка 05", "Тепер в шлемі", "Вітер, дорога і повна довіра один до одного 🏍️❤️", False),
    ("Картка 06", "Сімейна пара", "Так по-справжньому і рідно, ніби ми завжди разом 🏡💖", True),
    ("Картка 07", "Останнє фото разом", "Кожен новий знімок — ще один доказ нашого півріччя ✨", False),
]

for i, (num, title, note, cropped) in enumerate(titles_and_notes):
    entry = f"""        {{
          num: '{num}',
          title: '{title}',
          backNote: '{note}',
          photoSrc: '{data_uris[i]}'"""
    if cropped:
        entry += ",\n          croppedCouple: true"
    entry += "\n        }" + ("," if i < len(titles_and_notes) - 1 else "")
    new_album_data_lines.append(entry)

new_album_data_lines.append("      ];\n")
new_album_block = "\n".join(new_album_data_lines)

html = html[:s_idx] + new_album_block + html[e_idx:]

# Also ensure img.src is set initially when item.photoSrc exists
old_img_setup = """        const img = document.createElement('img');
        img.alt = item.title;"""

new_img_setup = """        const img = document.createElement('img');
        img.alt = item.title;
        if (item.photoSrc) {
          img.src = item.photoSrc;
          photoBox.classList.add('has-photo');
        }"""

assert old_img_setup in html, "old_img_setup not found"
html = html.replace(old_img_setup, new_img_setup, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Successfully embedded all 7 photos into index.html. Total size:", len(html))