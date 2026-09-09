import os
import re

poradniki_dir = r"C:\Users\fabia\meteolive\poradniki"

author_html = """<div class="author-box" style="margin-top: 1rem; padding: 0.75rem 1.25rem; border-radius: 12px; background: rgba(255,255,255,0.04); border: 1px solid var(--border); display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; font-size: 0.85rem; color: var(--text-dim); gap: 0.5rem;">
  <div>✍️ <strong>Autor:</strong> Zespół Ekspertów MeteoLive.pl (Dział Synoptyki i Analiz)</div>
  <div>📅 <strong>Ostatnia aktualizacja:</strong> Wrzesień 2026 · <strong>Weryfikacja:</strong> Standardy IMGW-PIB / WMO</div>
</div>"""

updated_count = 0

for root, dirs, files in os.walk(poradniki_dir):
    if "index.html" in files and root != poradniki_dir:
        filepath = os.path.join(root, "index.html")
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()

        if 'class="author-box"' in content:
            continue

        # Insert right after </section> of the hero, or inside hero
        if '</section>' in content:
            # We can insert author_html right inside the first hero section before </section>
            # Let's find <section class="hero"> ... </div></section>
            hero_match = re.search(r'(<section class="hero">.*?</section>)', content, re.DOTALL)
            if hero_match:
                hero_text = hero_match.group(1)
                # insert author_box before the closing </section>
                new_hero_text = hero_text.replace('</section>', f'{author_html}</section>')
                content = content.replace(hero_text, new_hero_text, 1)
                
                with open(filepath, "w", encoding="utf-8") as f:
                    f.write(content)
                updated_count += 1
                print(f"Updated: {os.path.basename(root)}")

print(f"Total guides updated with author boxes: {updated_count}")
