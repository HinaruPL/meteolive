import os
import xml.etree.ElementTree as ET

sitemap_path = r"C:\Users\fabia\meteolive\sitemap.xml"

new_urls = [
    "https://meteolive.pl/dla-rolnikow/",
    "https://meteolive.pl/temperatura-wody/",
    "https://meteolive.pl/dla-alergikow/",
    "https://meteolive.pl/dla-kierowcow/",
    "https://meteolive.pl/astronomia/",
    "https://meteolive.pl/bezpieczenstwo-kryzysowe/",
    "https://meteolive.pl/jakosc-powietrza/",
    "https://meteolive.pl/atlas-chmur/",
    "https://meteolive.pl/widzet-pogodowy/",
    "https://meteolive.pl/kalkulatory/okno-opryskowe/",
    "https://meteolive.pl/kalkulatory/temperatura-w-gorach/",
    "https://meteolive.pl/kalkulatory/ryzyko-przymrozku/",
    "https://meteolive.pl/kalkulatory/punkt-rosy/",
    "https://meteolive.pl/kalkulatory/podstawa-chmur/",
    "https://meteolive.pl/kalkulatory/cisnienie-barometryczne/",
    "https://meteolive.pl/kalkulatory/skala-beauforta/",
    "https://meteolive.pl/kalkulatory/zlota-godzina/",
    "https://meteolive.pl/raporty/",
    "https://meteolive.pl/raporty/anomalie-pogodowe-w-polsce-modele-sezonowe/",
    "https://meteolive.pl/raporty/jak-powstaja-orzechy-gradu-i-nawalnice-derecho/",
    "https://meteolive.pl/raporty/zorza-polarna-nad-polska-aktywnosc-sloneczna/"
]

with open(sitemap_path, "r", encoding="utf-8") as f:
    content = f.read()

added = 0
for u in new_urls:
    if f"<loc>{u}</loc>" not in content:
        url_entry = f"""  <url>
    <loc>{u}</loc>
    <changefreq>daily</changefreq>
    <priority>0.8</priority>
  </url>
"""
        # Insert before </urlset>
        content = content.replace("</urlset>", f"{url_entry}</urlset>")
        added += 1

with open(sitemap_path, "w", encoding="utf-8") as f:
    f.write(content)

print(f"Added {added} new URLs to sitemap.xml")
