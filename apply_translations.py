#!/usr/bin/env python3
"""
Apply translations from translations_for_hungarian.json back into the 
decoded .nut JSON files, preserving all structure and formatting.
Then optionally reassemble back to .nut binary.

Usage:
  python3 apply_translations.py [--reassemble] [--output-dir <dir>]
"""
import json
import os
import re
import sys
import subprocess

EN_JSON_DIR = os.path.join(os.path.dirname(__file__), "..", "script.npk-unpacked", "media", "script", "lang", "en_json")
TRANSLATIONS_FILE = os.path.join(os.path.dirname(__file__), "translations_for_hungarian.json")
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "script.npk-unpacked", "media", "script", "lang", "en_translated")
NUT_TOOL = os.path.join(os.path.dirname(__file__), "target", "release", "nut-tool")


def apply_translations():
    with open(TRANSLATIONS_FILE, "r", encoding="utf-8") as f:
        trans_data = json.load(f)

    scenes = trans_data["scenes"]

    for scene_name, entries in scenes.items():
        json_path = os.path.join(EN_JSON_DIR, f"{scene_name}.json")
        if not os.path.exists(json_path):
            print(f"WARNING: {json_path} not found, skipping")
            continue

        with open(json_path, "r", encoding="utf-8") as f:
            nut_data = json.load(f)

        literals = nut_data.get("literals", [])

        # Build a mapping from raw string -> translated raw string
        raw_to_translated = {}
        for entry in entries:
            raw = entry["raw"]
            text_translation = entry["text_translation"]
            text_original = entry["text_original"]

            if not text_translation or text_translation == text_original:
                continue  # No change needed

            # Reconstruct the raw string with the translated text
            dtype = entry["type"]
            if dtype == "dialogue":
                # Replace text between the last pair of quotes
                # Pattern: ...>"text"\r\n
                new_raw = raw.replace('"' + text_original + '"', '"' + text_translation + '"', 1)
            elif dtype == "narrative":
                # Replace the narrative text portion
                new_raw = raw.replace(text_original, text_translation, 1)
            elif dtype == "string" or dtype == "dialogue_complex":
                new_raw = raw.replace(text_original, text_translation, 1)
            else:
                new_raw = raw

            raw_to_translated[raw] = new_raw

        # Apply the translations to the literals
        for lit in literals:
            s = lit.get("String", "")
            if s in raw_to_translated:
                lit["String"] = raw_to_translated[s]

        # Write the modified JSON
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        out_path = os.path.join(OUTPUT_DIR, f"{scene_name}.json")
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(nut_data, f, ensure_ascii=False, indent=2)

        print(f"  {scene_name}: applied {sum(1 for e in entries if e['text_translation'] != e['text_original'])} changes")

    print(f"\nAll translations applied. JSON files in: {OUTPUT_DIR}")


def reassemble():
    json_files = sorted(os.listdir(OUTPUT_DIR))
    count = 0
    for fname in json_files:
        if not fname.endswith(".json"):
            continue
        scene_name = fname.replace(".json", "")
        json_path = os.path.join(OUTPUT_DIR, fname)
        nut_out = os.path.join(OUTPUT_DIR, f"{scene_name}.nut")
        result = subprocess.run(
            [NUT_TOOL, "asm", json_path, nut_out],
            capture_output=True, text=True
        )
        if result.returncode == 0:
            count += 1
        else:
            print(f"  FAILED {scene_name}: {result.stderr.strip()}")

    print(f"\nReassembled {count} .nut files in: {OUTPUT_DIR}")


def main():
    import argparse
    parser = argparse.ArgumentParser(description="Apply translations to decoded .nut JSONs")
    parser.add_argument("--reassemble", action="store_true", help="Reassemble to .nut binaries after applying")
    args = parser.parse_args()

    print("Applying translations...")
    apply_translations()

    if args.reassemble:
        print("\nReassembling .nut files...")
        reassemble()


if __name__ == "__main__":
    main()
