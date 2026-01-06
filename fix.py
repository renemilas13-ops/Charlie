from pathlib import Path
import re

p = Path("index.html")
html = p.read_text(encoding="utf-8")

brand = "c&amp;b dom"              # u browseru će se prikazati kao c&b dom [web:300]
phone_int = "+385957845330"
phone_pretty = "+385 95 784 533 0".replace(" ", "")  # zaštita od razmaka
phone_pretty = "+385 95 784 5330"
wa = "385957845330"
email = "r.m.charlie@proton.me"

# A) popravi slomljene HTML entitete
for _ in range(3):
    html = html.replace("&amp;amp;", "&amp;")
    html = html.replace("amp;b", "&amp;b")
    html = html.replace("amp;", "&amp;")

# B) očisti “razvaljeni” brand u headeru (ono što ti se vidi na slici)
html = re.sub(
    r"c+Uređujemos*dom(?:&amp;)?bs*domBs*zas*uređenjes*doma(?:&amp;)?bs*dom",
    brand,
    html,
    flags=re.I
)

# C) zamijeni ostale stare varijante imena
html = re.sub(r"CUređujemos*domBs*zas*uređenjes*doma", brand, html, flags=re.I)
html = re.sub(r"Uređujemos*dom", brand, html, flags=re.I)
html = re.sub(r"C&Bs*zas*uređenjes*doma", brand, html, flags=re.I)

# D) ukloni duplo ponavljanje brenda ako se zalijepilo
html = re.sub(r"(?:%ss*){2,}" % re.escape(brand), brand + " ", html)

# E) broj, tel: i WhatsApp (escape + u regexu) [web:323]
html = re.sub(r"+385s*00s*000s*0000", phone_pretty, html)
html = html.replace("+385000000000", phone_int)
html = re.sub(r"095s*784s*5330", "0957845330", html)
html = re.sub(r"tel:[^"'s>]+", "tel:" + phone_int, html)
html = re.sub(r"https?://wa.me/d+", "https://wa.me/" + wa, html)

# F) email
html = html.replace("info@uredjujemodom.hr", email)

p.write_text(html, encoding="utf-8")
print("OK: index.html fixed")
