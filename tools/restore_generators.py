import os
import re

tools_dir = os.path.dirname(os.path.abspath(__file__))
scratch_dir = r"C:\Users\fabia\.gemini\antigravity\brain\9896f960-1d5c-4b0e-b9c4-93ddf816854b\scratch"

recovered_city_path = os.path.join(scratch_dir, "recovered_city_rep_1223.txt")
recovered_region_path = os.path.join(scratch_dir, "recovered_region_rep_1239.txt")

city_mjs_path = os.path.join(os.path.dirname(tools_dir), "tools", "generate-weather-city-pages.mjs")
region_mjs_path = os.path.join(os.path.dirname(tools_dir), "tools", "generate-weather-region-pages.mjs")

# 1. Restore cityPage in city_mjs_path
if os.path.exists(recovered_city_path) and os.path.exists(city_mjs_path):
    print("Restoring cityPage function...")
    with open(recovered_city_path, 'r', encoding='utf-8') as f:
        new_city_page_code = f.read().strip()
        
    with open(city_mjs_path, 'r', encoding='utf-8') as f:
        mjs_content = f.read()
        
    # Let's find the boundaries of function cityPage(city) { ... }
    # Using regex to find the start and end indices
    pattern = r"function cityPage\(city\) \{[\s\S]*?\}\n\nfunction main\(\)"
    match = re.search(pattern, mjs_content)
    if match:
        start_idx = match.start()
        end_idx = match.end()
        # We replace the text in that range
        updated_content = mjs_content[:start_idx] + new_city_page_code + "\n\nfunction main()" + mjs_content[end_idx:]
        with open(city_mjs_path, 'w', encoding='utf-8') as f:
            f.write(updated_content)
        print("Successfully restored cityPage in generate-weather-city-pages.mjs!")
    else:
        print("Error: Could not match cityPage pattern in generate-weather-city-pages.mjs")
else:
    print("Error: Files for city page restoration not found.")

# 2. Restore generateRegionPage in region_mjs_path
if os.path.exists(recovered_region_path) and os.path.exists(region_mjs_path):
    print("Restoring generateRegionPage function...")
    with open(recovered_region_path, 'r', encoding='utf-8') as f:
        new_region_page_code = f.read().strip()
        
    with open(region_mjs_path, 'r', encoding='utf-8') as f:
        mjs_content = f.read()
        
    pattern = r"function generateRegionPage\(region, cities\) \{[\s\S]*?\}\n\nfunction main\(\)"
    match = re.search(pattern, mjs_content)
    if match:
        start_idx = match.start()
        end_idx = match.end()
        updated_content = mjs_content[:start_idx] + new_region_page_code + "\n\nfunction main()" + mjs_content[end_idx:]
        with open(region_mjs_path, 'w', encoding='utf-8') as f:
            f.write(updated_content)
        print("Successfully restored generateRegionPage in generate-weather-region-pages.mjs!")
    else:
        print("Error: Could not match generateRegionPage pattern in generate-weather-region-pages.mjs")
else:
    print("Error: Files for region page restoration not found.")
