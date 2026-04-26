#!/usr/bin/env python3
"""
Clean up stray partially-translated scenes in DRAMAtical Murder Hungarian translation JSON.
"""
import json, re

INPUT = "/home/user/DRAMAtical Murder/nut-tool/translations_for_hungarian.json"
OUTPUT = "/home/user/DRAMAtical Murder/nut-tool/translations_for_hungarian.json"

with open(INPUT, "r", encoding="utf-8") as f:
    data = json.load(f)

scenes = data["scenes"]

def is_script_code(s):
    return s in ("time", "text", "x", "Center", "y", "add")

def is_voice_ref(s):
    return s.startswith("voice/")

def is_file_ref(s):
    return bool(re.match(r'^dm\d+/', s)) or bool(re.match(r'^\d+_\d+$', s))

def is_name_title_key(s):
    return bool(re.match(r'^(hime\d+_name|hime\d+_title|dm\d+[a-z]?_name|dm\d+[a-z]?_title)$', s))

def is_sl_scene(name):
    return name.endswith("sl")

# === Define all missing-text translations ===

TRANSLATIONS = {
    # dm0660_vs
    "dm0660_vs": {
        14: "Csak jönnek és jönnek, mint a zombik, és a szemük üres és kifejezéstelen.",
    },
    # dm0725_vs
    "dm0725_vs": {
        39: "Toue!",
    },
    # dm2030 - Koujaku route Platinum Jail (name/title entries kept as self-ref)
    "dm2030": {
        0: "hime0240_name",
        2: "hime0240_title",
        4: "hime0250_name",
        5: "hime0250_title",
        6: "hime0270_name",
        7: "hime0270_title",
        8: "hime0280_name",
        9: "hime0280_title",
        10: "hime0290_name",
        11: "hime0290_title",
        12: "dm0480a_name",
        13: "dm0480a_title",
        14: "dm1030a_name",
        16: "dm1030a_title",
    },
    # dm3030 - Mink route tunnel to Platinum Jail
    "dm3030": {
        0: "hime0240_name",
        1: "Bajbajutott szűz",
        2: "hime0240_title",
        3: "Kérlek, ments meg",
        4: "hime0250_name",
        5: "hime0250_title",
        6: "hime0270_name",
        7: "hime0270_title",
        8: "hime0280_name",
        9: "hime0280_title",
        10: "hime0290_name",
        11: "hime0290_title",
        12: "dm0480a_name",
        13: "dm0480a_title",
        14: "dm1030a_name",
        15: "Haga úr",
        16: "dm1030a_title",
        17: "Titkos út Platinum Jail-be",
    },
    # dm3561scr - Mink route mindscape
    "dm3561scr": {
        0: "...Ah!",
        1: "Megfordulok, és a hang irányába futok.",
        2: "Egy katonát találok, aki egy férfit cipel a hajánál fogva.",
        3: "Állj!",
        4: "A katona megáll a hangomra, aztán félredobja a férfit.",
        5: "A katona aztán eltűnik, mint a füst, a férfi pedig futva menekül, miután sokszor megköszönte.",
    },
    # dm3562scr - Mink route mindscape branch
    "dm3562scr": {
        0: "...Ah!",
        1: "Meg kell találnom Minket...",
        2: "Becsukom a szemem, és továbbmegyek.",
    },
    # dm3571scr - Mink route mindscape branch
    "dm3571scr": {
        0: "A francba!",
        1: "A hang felé futok. Nem hagyhatom figyelmen kívül.",
        2: "Egy férfi fekszik a földön, egy pisztoly csöve az arcába irányítva. A katona már húzza a ravaszt.",
        3: "Hagyd abba!",
        4: "Megrúgom a katonát, és a fegyvere a levegőbe sül el.",
        5: "A katona aztán eltűnik, mint a füst, a férfi pedig futva menekül, miután sokszor megköszönte.",
    },
    # dm3572scr - Mink route mindscape branch
    "dm3572scr": {
        0: "......",
        1: "Nem. Meg kell találnom Minket.",
        2: "Bármennyire is fáj a szívem, továbbmegyek.",
    },
    # dm3581scr - Mink route mindscape branch
    "dm3581scr": {
        0: "Hagyd abba!",
        1: "Képtelen vagyok figyelmen kívül hagyni őket, odafutok és megrúgom a katonát.",
        2: "Eltűnik, mint a füst.",
        3: "Köszönöm, uram!",
        4: "Kösz!",
        5: "Köszi!",
    },
    # dm3582scr - Mink route mindscape branch
    "dm3582scr": {
        0: "......",
        1: "Nem. Meg kell találnom Minket!",
        2: "Elfordulok, és továbbmegyek.",
    },
    # dm3591scr - Mink route mindscape branch
    "dm3591scr": {
        0: "Állj!",
        1: "Képtelen vagyok figyelmen kívül hagyni, odafutok és megrúgom a katonát.",
        2: "Eltűnik, mint a füst.",
        3: "Az életemet köszönhetem neked!",
        4: "Az öregasszony többször meghajol, majd elfut.",
    },
    # dm3592scr - Mink route mindscape branch
    "dm3592scr": {
        0: "......",
        1: "Nem. Meg kell találnom Minket!",
        2: "Elfordulok, és továbbmegyek.",
    },
}

# === Scenes that are choice labels -> all missing entries set to empty string ===
SL_SCENES = {
    "dm0630sl", "dm0640sl", "dm0650sl", "dm0660sl", "dm0680sl",
    "dm0840sl", "dm1230sl", "dm1290sl", "dm2130sl", "dm3110sl",
    "dm3230sl", "dm3360sl", "dm3560sl", "dm3570sl", "dm3580sl",
    "dm3590sl", "dm3600sl",
}

# === Scenes with script codes / file refs only (no real text missing) ===
SCRIPT_CODE_SCENES = {
    "dm0620", "dm2020_vs", "dm2350", "dm2410scr", "dm2420scr", "dm3740",
}

all_scenes_to_fix = list(SL_SCENES) + list(SCRIPT_CODE_SCENES) + list(TRANSLATIONS.keys())
all_scenes_to_fix.sort()

fixed_counts = {}

for sname in all_scenes_to_fix:
    if sname not in scenes:
        print(f"WARNING: {sname} not found in JSON")
        continue

    entries = scenes[sname]
    count = 0

    for idx, entry in enumerate(entries):
        orig = entry.get("text_original", "")
        trans = entry.get("text_translation", "")

        # Only process entries with non-empty original and empty/falsy translation
        if not orig or not orig.strip():
            continue
        if trans and trans.strip():
            continue

        new_val = None

        if sname in SL_SCENES:
            # Choice labels -> empty string
            new_val = ""

        elif sname in SCRIPT_CODE_SCENES:
            # Script codes / file refs / voice refs
            if is_script_code(orig):
                new_val = ""
            elif is_voice_ref(orig):
                new_val = orig
            elif is_file_ref(orig):
                new_val = orig
            elif is_name_title_key(orig):
                new_val = orig
            else:
                # Shouldn't happen for these scenes, but keep as fallback
                new_val = orig

        elif sname in TRANSLATIONS:
            if idx in TRANSLATIONS[sname]:
                new_val = TRANSLATIONS[sname][idx]
            elif is_script_code(orig):
                new_val = ""
            elif is_voice_ref(orig):
                new_val = orig
            elif is_file_ref(orig):
                new_val = orig
            elif is_name_title_key(orig):
                new_val = orig
            else:
                # Unexpected missing entry - keep original as safe fallback
                new_val = orig

        if new_val is not None:
            entry["text_translation"] = new_val
            count += 1

    fixed_counts[sname] = count

# Save
with open(OUTPUT, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

# Report
print("=== Cleanup Report ===")
for sname in sorted(fixed_counts.keys()):
    print(f"  {sname}: {fixed_counts[sname]} entries fixed")
print(f"\nTotal: {sum(fixed_counts.values())} entries fixed across {len(fixed_counts)} scenes")
