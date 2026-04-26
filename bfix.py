#!/usr/bin/env python3
import json
import re

with open("translations_for_hungarian.json", encoding="utf-8") as f:
    data = json.load(f)

scenes = data["scenes"]

def fill(sid, idx, value):
    e = scenes[sid][idx]
    if isinstance(e, dict) and not e.get("text_translation"):
        e["text_translation"] = value

def set_trans(sid, idx, value):
    e = scenes[sid][idx]
    if isinstance(e, dict):
        e["text_translation"] = value

def is_voice_xml(s):
    return "<voice" in s

def extract_text_from_voice(s):
    m = re.search(r'"(.+?)"', s)
    return m.group(1) if m else s

# =============================================================
# 1. Name/title metadata for dm1030, dm1080
#    *_name → Hungarian card name, *_title → Hungarian card title
# =============================================================
name_title = {
    "hime0240_name": "Kislány a bajban",
    "hime0240_title": "Kislány a bajban",
    "hime0250_name": "Kislány a bajban",
    "hime0250_title": "Kislány a bajban",
    "hime0270_name": "Kislány a bajban",
    "hime0270_title": "Kislány a bajban",
    "hime0280_name": "Kislány a bajban",
    "hime0280_title": "Kislány a bajban",
    "hime0290_name": "Kislány a bajban",
    "hime0290_title": "Kislány a bajban",
    "dm0480a_name": "",
    "dm0480a_title": "",
    "dm1030a_name": "Titkos út Platinum Jailhez",
    "dm1030a_title": "Titkos út Platinum Jailhez",
    "dm1080a_name": "(Nincs tárgy)",
    "dm1080a_title": "(Nincs tárgy)",
}

for sid in ("dm1030", "dm1080"):
    for i, e in enumerate(scenes[sid]):
        if not isinstance(e, dict):
            continue
        to = e.get("text_original", "")
        if to in name_title:
            if name_title[to]:
                if not e.get("text_translation"):
                    e["text_translation"] = name_title[to]
            else:
                e["text_translation"] = to

# =============================================================
# 2. Script metadata → text_original (fill with same value)
# =============================================================
script_meta_keys = {"dm14/6000020a01", "dm15/0000010e14", "time", "text", "x", "Center", "y", "add"}

for sid in ("dm1460sl",):
    for i, e in enumerate(scenes[sid]):
        if not isinstance(e, dict) or e.get("text_translation"):
            continue
        to = e.get("text_original", "")
        if to in script_meta_keys:
            e["text_translation"] = to

# =============================================================
# 3. Choice labels (10_1, 10_2) → text_original
# =============================================================
for sid in ("dm1160sl", "dm1460sl"):
    for i, e in enumerate(scenes[sid]):
        if not isinstance(e, dict) or e.get("text_translation"):
            continue
        to = e.get("text_original", "")
        if to in ("10_1", "10_2"):
            e["text_translation"] = to

# =============================================================
# 5. dm1160sl: translate choice text
# =============================================================
fill("dm1160sl", 1, "Hagyom, hogy Koujaku segítsen.")
fill("dm1160sl", 3, "Próbálok egyedül boldogulni.")

# =============================================================
# 6. dm1161: translate narrative+voice dialogue
# =============================================================
fill("dm1161", 0, "Koujaku megragadja a karom, és próbál segíteni felállni.")
fill("dm1161", 1, "De nem bírok felállni. Még mindig szédül a fejem.")
fill("dm1161", 2, "Azt hiszem, ebből nem lesz semmi.")

# =============================================================
# 7. dm1162: translate narrative text
# =============================================================
fill("dm1162", 0, "Nem akarok még nagyobb teher lenni.")
fill("dm1162", 1, "Valahogy sikerül felállnom.")
fill("dm1162", 2, "De a lábaim remegnek. Alig bírok megállni.")
fill("dm1162", 3, "Végül meg kell kapaszkodnom Koujaku vállába.")

# =============================================================
# 8. dm1500: entries 0-17
# =============================================================
dm1500_idx_fill = {
    1: "time",
    2: "text",
    3: '"Ez egy vészhelyzeti riasztás."',
    4: "x",
    5: "Center",
    6: "y",
    7: "add",
    9: '"Kérem, azonnal hagyják el a tornyot."',
}
for idx, val in dm1500_idx_fill.items():
    fill("dm1500", idx, val)

set_trans("dm1500", 0, "dm15/0000010e14")
set_trans("dm1500", 8, " ")

# =============================================================
# 9. dm1260[32]: space → " "
# =============================================================
set_trans("dm1260", 32, " ")

# =============================================================
# 4/10/11: ...... → same, ! → same, voice XML → extract+translate
# =============================================================
for sid in ("dm1450scr", "dm1462", "dm1463ed", "dm1470scr", "dm1480scr", "dm1490", "dm1520", "dm1500"):
    for i, e in enumerate(scenes[sid]):
        if not isinstance(e, dict) or e.get("text_translation"):
            continue
        to = e.get("text_original", "")
        if to == "......":
            e["text_translation"] = "......"
        elif to == "!":
            e["text_translation"] = "!"
        elif to == "...Ngh...":
            e["text_translation"] = "...Ngh..."

# dm1450scr[47]: 8 spaces → same
e47 = scenes["dm1450scr"][47]
if isinstance(e47, dict) and not e47.get("text_translation"):
    e47["text_translation"] = e47.get("text_original", "")

# dm1500[56]: voice XML "Hell yeah!" → "Ez az!"
for i, e in enumerate(scenes["dm1500"]):
    if not isinstance(e, dict) or e.get("text_translation"):
        continue
    to = e.get("text_original", "")
    if is_voice_xml(to):
        text = extract_text_from_voice(to)
        if text == "Hell yeah!":
            e["text_translation"] = "Ez az!"
        else:
            e["text_translation"] = text

# H-scenes: voice XML, choice labels, ......, !
h_voice_map = {
    'H-Hey―': 'H-Hé―',
}

for sid in ("dm1550h", "dm1551h", "dm1552h"):
    for i, e in enumerate(scenes[sid]):
        if not isinstance(e, dict) or e.get("text_translation"):
            continue
        to = e.get("text_original", "")
        if to == "......":
            e["text_translation"] = "......"
        elif to == "!":
            e["text_translation"] = "!"
        elif to in ("210_1", "10_1", "10_2"):
            e["text_translation"] = to
        elif is_voice_xml(to):
            text = extract_text_from_voice(to)
            e["text_translation"] = h_voice_map.get(text, text)

with open("translations_for_hungarian.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("bfix done")
