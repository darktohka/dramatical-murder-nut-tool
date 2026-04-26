#!/usr/bin/env python3
"""
Extract all translatable strings from decoded .nut JSON files.
Outputs a structured JSON organized by scene, preserving all formatting.
"""
import json
import os
import re
import sys
from collections import OrderedDict

EN_JSON_DIR = os.path.join(os.path.dirname(__file__), "..", "script.npk-unpacked", "media", "script", "lang", "en_json")
OUTPUT_FILE = os.path.join(os.path.dirname(__file__), "translations_for_hungarian.json")

# Known function names / non-translatable literal patterns to skip
SHORT_KEYWORDS = {
    "TransText", "TransAddText", "TransChoice", "TransLog", "TransVoice",
    "TransCoilMailAdd", "TransCoilMailAdd2", "SKIP_MESSAGE", "MERGED",
}

def extract_translation_entries(scene_name, literals):
    entries = []
    for lit in literals:
        s = lit.get("String", "")
        if not s:
            continue

        # Skip pure function-name literals
        if s in SHORT_KEYWORDS:
            continue

        # Skip format strings used in system
        if s.startswith("SEL_") or s == "- %s" or s.startswith("COILLOG_") or s == "[ %s ]\r\n \r\n" or s == "[ %s ]":
            continue
        if s == "Subject: %s" or s == "Sender: %s":
            continue

        # Determine type and extract speaker/text
        entry = extract_entry(scene_name, s)
        if entry:
            entries.append(entry)

    return entries

dialogue_re = re.compile(
    r'^\r\n//【(?P<speaker_ja>[^】]+)】\r\n'
    r'<voice\s+name=\'(?P<voice_name>[^\']+)\'\s+'
    r'class=\'(?P<voice_class>[^\']+)\'\s+'
    r'src=\'(?P<voice_src>[^\']+)\'>\r\n'
    r'"(?P<dialogue_text>.*)"\r\n$', re.DOTALL
)

narrative_no_speaker_re = re.compile(
    r'^\r\n(?P<text>.+?)\r\n$', re.DOTALL
)

# For MERGED or similar markers
marker_re = re.compile(r'^\r\n//\s*(?P<marker>.+?)\r\n$')

# Japanese name to English name mapping
NAME_MAP = {
    "蒼葉": "Aoba",
    "紅雀": "Koujaku",
    "ノイズ": "Noiz",
    "ミンク": "Mink",
    "クリア": "Clear",
    "タエ": "Tae",
    "ヨシエ": "Yoshie",
    "羽賀": "Haga",
    "ミズキ": "Mizuki",
    "悪島": "Ashima",
    "ウイルス": "Virus",
    "トリップ": "Trip",
    "竜峰": "Ryūhō",
    "警官Ａ": "Police Officer A",
    "電話の人": "Person on Phone",
    "赤髪": "Red Hair",
    "緑髪": "Green Hair",
    "金髪": "Blond Hair",
    "マスター": "Master",
    "ばあちゃん": "Granny",
    "水島": "Mizushima",
    "管理人": "Manager",
    "リンボ": "Limbo",
    "店員": "Clerk",
    "看護師": "Nurse",
    "先生": "Teacher",
    "アオバ": "Aoba",
}

def extract_entry(scene_name, s):
    # Check dialogue format
    m = dialogue_re.match(s)
    if m:
        speaker_ja = m.group("speaker_ja")
        speaker_en = NAME_MAP.get(speaker_ja, speaker_ja)
        text = m.group("dialogue_text")
        return {
            "type": "dialogue",
            "raw": s,
            "speaker_ja": speaker_ja,
            "speaker_en": speaker_en,
            "voice_name": m.group("voice_name"),
            "voice_class": m.group("voice_class"),
            "voice_src": m.group("voice_src"),
            "text_original": text,
            "text_translation": text,
        }

    # Check narrative (no speaker)
    m = narrative_no_speaker_re.match(s)
    if m:
        text = m.group("text")
        # Skip short markers like "// MERGED"
        if text.startswith("//") or text.startswith("//【"):
            return None
        return {
            "type": "narrative",
            "raw": s,
            "speaker_ja": None,
            "speaker_en": None,
            "text_original": text,
            "text_translation": text,
        }

    # Short strings that might be system text or names
    if len(s) < 100 and not s.startswith("\r\n"):
        # Could be name pairs or system strings
        return {
            "type": "string",
            "raw": s,
            "speaker_ja": None,
            "speaker_en": None,
            "text_original": s,
            "text_translation": s,
        }

    # Fallback: check if it has a dialogue-like structure with different format
    if "//【" in s:
        m2 = re.search(r'【(.+?)】', s)
        speaker_ja = m2.group(1) if m2 else "???"
        speaker_en = NAME_MAP.get(speaker_ja, speaker_ja)
        # Try to extract text from quotes
        qm = re.search(r'"(.+)"', s)
        text = qm.group(1) if qm else s
        return {
            "type": "dialogue_complex",
            "raw": s,
            "speaker_ja": speaker_ja,
            "speaker_en": speaker_en,
            "text_original": text,
            "text_translation": text,
        }

    return None


def main():
    scenes = OrderedDict()

    json_files = sorted(os.listdir(EN_JSON_DIR))

    for fname in json_files:
        if not fname.endswith(".json"):
            continue
        scene_name = fname.replace(".json", "")
        fpath = os.path.join(EN_JSON_DIR, fname)
        with open(fpath, "r", encoding="utf-8") as f:
            data = json.load(f)

        literals = data.get("literals", [])
        entries = extract_translation_entries(scene_name, literals)

        if entries:
            scenes[scene_name] = entries

    output = {
        "_meta": {
            "total_scenes": len(scenes),
            "total_entries": sum(len(v) for v in scenes.values()),
            "description": "Translation file for DRAMAtical Murder Hungarian translation. "
                          "Edit only text_original -> text_translation fields. "
                          "Keep raw, speaker_ja, speaker_en, voice_* fields UNCHANGED. "
                          "Do NOT translate character names. "
                          "Preserve HTML-like tags (<I>, <K>, <color=...>, etc.) in translations."
        },
        "scenes": scenes,
    }

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

    print(f"Extracted {output['_meta']['total_entries']} entries from {output['_meta']['total_scenes']} scenes.")
    print(f"Output: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
