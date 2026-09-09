import os
import re
import json

root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def count_words(text):
    # Remove HTML tags
    text_no_html = re.sub(r'<[^>]+>', ' ', text)
    # Split words
    words = text_no_html.split()
    return len(words)

def verify_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
        
    word_count = count_words(content)
    
    # 1. Canonical tag check
    canonical_match = re.search(r'<link rel="canonical" href="([^"]+)">', content)
    has_canonical = canonical_match is not None
    canonical_val = canonical_match.group(1) if has_canonical else ""
    
    # 2. Windy iframe check
    # Check if there is an iframe referencing windy and verify overlay=radar
    has_windy = "windy.com" in content
    windy_correct = True
    if has_windy:
        windy_correct = "overlay=radar" in content or "overlay=wind" in content or "overlay=temp" in content or "overlay=pm2p5" in content
        # Specifically check if we don't have overlay=rain
        if "overlay=rain" in content:
            windy_correct = False
            
    # 3. JSON-LD check
    json_ld_matches = re.findall(r'<script type="application/ld\+json">([\s\S]*?)</script>', content)
    json_ld_valid = True
    parsed_json_ld = []
    for match in json_ld_matches:
        try:
            parsed = json.loads(match.strip())
            parsed_json_ld.append(parsed)
        except Exception as e:
            json_ld_valid = False
            
    return {
        "word_count": word_count,
        "has_canonical": has_canonical,
        "canonical": canonical_val,
        "has_windy": has_windy,
        "windy_correct": windy_correct,
        "json_ld_valid": json_ld_valid,
        "json_ld_count": len(json_ld_matches)
    }

def main():
    print("=== METEOLIVE QUALITY AUDIT & VERIFICATION ===")
    
    # 1. Check core pages
    core_pages = [
        "index.html",
        "radar-opadow/index.html",
        "radar-burz/index.html",
        "radar-wiatru/index.html",
        "mapa-temperatury/index.html",
        "ostrzezenia-pogodowe/index.html",
        "skad-bierzemy-dane-pogodowe/index.html",
        "pogoda-na-weekend/index.html",
        "pogoda-w-gorach/index.html",
        "pogoda-nad-morzem/index.html",
        "poradniki/index.html",
        "kalkulatory/index.html",
        "kalkulatory/odleglosc-od-burzy/index.html",
        "kalkulatory/temperatura-odczuwalna/index.html",
        "kalkulatory/bezpieczne-opalanie/index.html",
        "kalkulatory/quiz-burzowy/index.html",
        "slownik/index.html"
    ]

    industry_hubs = [
        "dla-rolnikow/index.html",
        "temperatura-wody/index.html",
        "dla-alergikow/index.html",
        "dla-kierowcow/index.html",
        "astronomia/index.html",
        "bezpieczenstwo-kryzysowe/index.html",
        "jakosc-powietrza/index.html",
        "atlas-chmur/index.html",
        "widzet-pogodowy/index.html"
    ]

    new_calculators = [
        "kalkulatory/okno-opryskowe/index.html",
        "kalkulatory/temperatura-w-gorach/index.html",
        "kalkulatory/ryzyko-przymrozku/index.html",
        "kalkulatory/punkt-rosy/index.html",
        "kalkulatory/podstawa-chmur/index.html",
        "kalkulatory/cisnienie-barometryczne/index.html",
        "kalkulatory/skala-beauforta/index.html",
        "kalkulatory/zlota-godzina/index.html"
    ]

    synoptic_reports = [
        "raporty/index.html",
        "raporty/anomalie-pogodowe-w-polsce-modele-sezonowe/index.html",
        "raporty/jak-powstaja-orzechy-gradu-i-nawalnice-derecho/index.html",
        "raporty/zorza-polarna-nad-polska-aktywnosc-sloneczna/index.html"
    ]

    eeat_pages = [
        "o-nas/index.html",
        "kontakt/index.html"
    ]
    
    all_ok = True
    print("\n--- Core Pages Check ---")
    for cp in core_pages:
        path = os.path.join(root_dir, cp)
        if os.path.exists(path):
            res = verify_file(path)
            status = "OK" if res["word_count"] >= 1000 and res["has_canonical"] and res["json_ld_valid"] else "FAIL"
            if status == "FAIL":
                all_ok = False
            print(f"{cp}: {res['word_count']} words | Canonical: {res['has_canonical']} | JSON-LD: {res['json_ld_valid']} ({res['json_ld_count']}) | STATUS: {status}")
        else:
            print(f"{cp}: NOT FOUND")
            all_ok = False

    print("\n--- Industry Hubs & Special Tools Check ---")
    for ih in industry_hubs:
        path = os.path.join(root_dir, ih)
        if os.path.exists(path):
            res = verify_file(path)
            status = "OK" if res["word_count"] >= 1000 and res["has_canonical"] and res["json_ld_valid"] else "FAIL"
            if status == "FAIL":
                all_ok = False
            print(f"{ih}: {res['word_count']} words | Canonical: {res['has_canonical']} | JSON-LD: {res['json_ld_valid']} ({res['json_ld_count']}) | STATUS: {status}")
        else:
            print(f"{ih}: NOT FOUND")
            all_ok = False

    print("\n--- New Interactive Calculators Check ---")
    for calc in new_calculators:
        path = os.path.join(root_dir, calc)
        if os.path.exists(path):
            res = verify_file(path)
            status = "OK" if res["word_count"] >= 1000 and res["has_canonical"] and res["json_ld_valid"] else "FAIL"
            if status == "FAIL":
                all_ok = False
            print(f"{calc}: {res['word_count']} words | Canonical: {res['has_canonical']} | JSON-LD: {res['json_ld_valid']} ({res['json_ld_count']}) | STATUS: {status}")
        else:
            print(f"{calc}: NOT FOUND")
            all_ok = False

    print("\n--- Synoptic Reports Check ---")
    for rep in synoptic_reports:
        path = os.path.join(root_dir, rep)
        if os.path.exists(path):
            res = verify_file(path)
            status = "OK" if res["word_count"] >= 1000 and res["has_canonical"] and res["json_ld_valid"] else "FAIL"
            if status == "FAIL":
                all_ok = False
            print(f"{rep}: {res['word_count']} words | Canonical: {res['has_canonical']} | JSON-LD: {res['json_ld_valid']} ({res['json_ld_count']}) | STATUS: {status}")
        else:
            print(f"{rep}: NOT FOUND")
            all_ok = False

    print("\n--- E-E-A-T & Trust Pages Check ---")
    for ep in eeat_pages:
        path = os.path.join(root_dir, ep)
        if os.path.exists(path):
            res = verify_file(path)
            # o-nas requires >= 1000 words, kontakt is a utility page with >= 200 words
            min_words = 1000 if ep == "o-nas/index.html" else 200
            status = "OK" if res["word_count"] >= min_words and res["has_canonical"] and res["json_ld_valid"] else "FAIL"
            if status == "FAIL":
                all_ok = False
            print(f"{ep}: {res['word_count']} words | Canonical: {res['has_canonical']} | JSON-LD: {res['json_ld_valid']} ({res['json_ld_count']}) | STATUS: {status}")
        else:
            print(f"{ep}: NOT FOUND")
            all_ok = False

    # 2. Check 14 guides
    print("\n--- Weather Guides Check ---")
    guides_dir = os.path.join(root_dir, "poradniki")
    if os.path.exists(guides_dir):
        for slug in os.listdir(guides_dir):
            slug_path = os.path.join(guides_dir, slug)
            if os.path.isdir(slug_path):
                index_path = os.path.join(slug_path, "index.html")
                if os.path.exists(index_path):
                    res = verify_file(index_path)
                    status = "OK" if res["word_count"] >= 1000 and res["has_canonical"] and res["json_ld_valid"] else "FAIL"
                    if status == "FAIL":
                        all_ok = False
                    print(f"poradniki/{slug}: {res['word_count']} words | Canonical: {res['has_canonical']} | JSON-LD: {res['json_ld_valid']} | STATUS: {status}")

    # 3. Check sample region page
    print("\n--- Region Pages Check (Sample) ---")
    region_sample = "pogoda/mazowieckie/index.html"
    region_path = os.path.join(root_dir, region_sample)
    if os.path.exists(region_path):
        res = verify_file(region_path)
        status = "OK" if res["word_count"] >= 1000 and res["has_canonical"] and res["json_ld_valid"] else "FAIL"
        if status == "FAIL":
            all_ok = False
        print(f"{region_sample}: {res['word_count']} words | Canonical: {res['has_canonical']} | JSON-LD: {res['json_ld_valid']} | STATUS: {status}")
    else:
        print(f"{region_sample}: NOT FOUND")
        all_ok = False

    # 4. Check sample city pages
    print("\n--- City Pages Check (Sample) ---")
    city_samples = [
        "pogoda/warszawa/index.html",
        "pogoda/krakow/index.html",
        "pogoda/gdansk/index.html",
        "pogoda/wroclaw/index.html"
    ]
    for cs in city_samples:
        city_path = os.path.join(root_dir, cs)
        if os.path.exists(city_path):
            res = verify_file(city_path)
            status = "OK" if res["word_count"] >= 1000 and res["has_canonical"] and res["json_ld_valid"] and res["windy_correct"] else "FAIL"
            if status == "FAIL":
                all_ok = False
            print(f"{cs}: {res['word_count']} words | Canonical: {res['has_canonical']} | JSON-LD: {res['json_ld_valid']} | Windy Correct: {res['windy_correct']} | STATUS: {status}")
        else:
            print(f"{cs}: NOT FOUND")
            all_ok = False

    print("\n=== FINAL AUDIT RESULT ===")
    if all_ok:
        print("SUCCESS: All checked pages conform to quality criteria (>1000 words, canonical tags present, valid JSON-LD structure, Windy radar correctly configured).")
    else:
        print("FAILURE: Some pages failed verification. Please review the logs above.")

if __name__ == '__main__':
    main()
