#!/usr/bin/env python3
"""
Agentic translation loop for DRAMAtical Murder Hungarian translation.

This script provides the structure for an LLM agent to iterate through
the translations file, translating each string to Hungarian while:
- Preserving ALL formatting/speaker/voice markup
- Keeping character names in Japanese
- Maintaining a World Dictionary for consistency
- Logging character speech patterns
- Saving progress with checkpointing

Usage:
  python3 translate_agent.py --status              # Show translation progress
  python3 translate_agent.py --translate-scene <scene>  # Translate a specific scene
  python3 translate_agent.py --export-for-agent    # Export a batch for the agent to process
  python3 translate_agent.py --import-batch <file> # Import agent's completed batch
  python3 translate_agent.py --checkpoint          # Show untranslated entries

Typical agent workflow:
  1. --export-for-agent --batch-size 50  → gets a JSON batch
  2. Translate each entry's text_original → text_translation
  3. --import-batch batch_completed.json → saves to main file
  4. Update world_dictionary.json with new terms
"""
import json
import os
import re
import sys
import copy
from datetime import datetime

BASE_DIR = os.path.dirname(__file__)
TRANSLATIONS_FILE = os.path.join(BASE_DIR, "translations_for_hungarian.json")
WORLD_DICT_FILE = os.path.join(BASE_DIR, "world_dictionary.json")
BATCH_DIR = os.path.join(BASE_DIR, "translation_batches")
CHECKPOINT_FILE = os.path.join(BASE_DIR, "translation_checkpoint.json")

os.makedirs(BATCH_DIR, exist_ok=True)


def load_translations():
    with open(TRANSLATIONS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_translations(data):
    with open(TRANSLATIONS_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def load_world_dict():
    if os.path.exists(WORLD_DICT_FILE):
        with open(WORLD_DICT_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def save_world_dict(wd):
    with open(WORLD_DICT_FILE, "w", encoding="utf-8") as f:
        json.dump(wd, f, ensure_ascii=False, indent=2)


# Tags and special patterns that must be preserved in translations
PROTECTED_PATTERNS = [
    (r'<I>', r'</I>'),
    (r'<K>', None),
    (r'<color=[^>]+>', r'</color>'),
    (r'<size=[^>]+>', r'</size>'),
    (r'<b>', r'</b>'),
]

# Characters whose names must NOT be translated in the //【】 tags
JAPANESE_CHARACTERS = {
    "蒼葉", "紅雀", "ノイズ", "ミンク", "クリア", "タエ", "ミズキ",
    "羽賀", "ヨシエ", "悪島", "ウイルス", "トリップ", "竜峰",
    "赤髪", "緑髪", "金髪", "電話の人", "警官Ａ", "警官Ｂ",
    "マスター", "ばあちゃん", "水島", "管理人", "リンボ",
    "店員", "看護師", "先生", "アオバ", "甲斐", "レン",
}


def get_progress(data):
    """Get translation progress statistics."""
    scenes = data["scenes"]
    total_entries = 0
    translated_entries = 0
    untranslated_by_scene = {}

    for scene_name, entries in scenes.items():
        scene_total = len(entries)
        scene_done = sum(1 for e in entries if e["text_translation"])
        scene_pending = scene_total - scene_done

        total_entries += scene_total
        translated_entries += scene_done

        if scene_pending > 0:
            untranslated_by_scene[scene_name] = {
                "total": scene_total,
                "translated": scene_done,
                "pending": scene_pending,
            }

    return {
        "total_entries": total_entries,
        "translated_entries": translated_entries,
        "pending_entries": total_entries - translated_entries,
        "percent_done": round(100 * translated_entries / total_entries, 1) if total_entries else 0,
        "total_scenes": len(scenes),
        "completed_scenes": sum(1 for v in scenes.values() if all(e["text_translation"] for e in v)),
        "pending_scenes": len(untranslated_by_scene),
        "untranslated_by_scene": untranslated_by_scene,
    }


def export_batch(batch_size=50, scene_filter=None):
    """Export a batch of untranslated entries for the agent to translate."""
    data = load_translations()
    scenes = data["scenes"]

    batch = {}
    count = 0

    for scene_name in sorted(scenes.keys()):
        if scene_filter and scene_name not in scene_filter:
            continue

        entries = scenes[scene_name]
        untranslated = [e for e in entries if not e["text_translation"]]
        if not untranslated:
            continue

        batch[scene_name] = untranslated
        count += len(untranslated)
        if count >= batch_size:
            break

    # Create batch file
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    batch_file = os.path.join(BATCH_DIR, f"batch_{timestamp}.json")
    batch_output = {
        "_meta": {
            "batch_id": timestamp,
            "total_entries": count,
            "scenes": list(batch.keys()),
            "instructions": (
                "Translate each entry's 'text_original' to Hungarian in 'text_translation'.\n"
                "RULES:\n"
                "1. Keep ALL HTML-like tags (<I>, </I>, <K>, <color=...>, </color>, etc.) INTACT in the translation.\n"
                "2. Keep character names in Japanese (//【蒼葉】 etc.) UNCHANGED.\n"
                "3. Do NOT translate the 'raw' field, 'speaker_*', or 'voice_*' fields.\n"
                "4. Only modify 'text_translation'. Start with a copy of text_original and translate it.\n"
                "5. For dialogue type: translate only the spoken text (between quotes).\n"
                "6. For narrative type: translate the narrative text.\n"
                "7. Maintain character voice: Aoba speaks casually/respectfully, rougher characters use slang, etc.\n"
                "8. Important names (Aoba, Koujaku, Noiz, Mink, Clear, Tae, etc.) stay in their English/Japanese form.\n"
                "9. After translating, save/update the world_dictionary.json with new terms and character speech notes.\n"
                "10. If a string contains \\r\\n, preserve those line breaks.\n"
                "11. Preserve any <voice> tags exactly as-is.\n"
                "12. For system strings (type='string'): translate the text but keep any format strings like %s intact."
            )
        },
        "batch": batch,
    }

    with open(batch_file, "w", encoding="utf-8") as f:
        json.dump(batch_output, f, ensure_ascii=False, indent=2)

    print(f"Exported batch with {count} entries to: {batch_file}")
    print(f"Scenes: {', '.join(batch.keys())}")
    return batch_file


def import_batch(batch_file):
    """Import a completed batch back into the main translations file."""
    with open(batch_file, "r", encoding="utf-8") as f:
        batch_data = json.load(f)

    data = load_translations()
    scenes = data["scenes"]
    import_count = 0

    for scene_name, entries in batch_data.get("batch", {}).items():
        if scene_name not in scenes:
            print(f"  WARNING: Scene '{scene_name}' not found in translations")
            continue

        main_entries = scenes[scene_name]
        batch_entry_map = {}

        for batch_entry in entries:
            raw = batch_entry["raw"]
            batch_entry_map[raw] = batch_entry

        for main_entry in main_entries:
            raw = main_entry["raw"]
            if raw in batch_entry_map:
                batch_entry = batch_entry_map[raw]
                new_trans = batch_entry.get("text_translation", "")
                old_orig = batch_entry.get("text_original", "")

                if new_trans != old_orig:
                    main_entry["text_translation"] = new_trans
                    import_count += 1

    save_translations(data)

    progress = get_progress(data)
    print(f"Imported {import_count} translations from {batch_file}")
    print(f"Overall progress: {progress['percent_done']}% ({progress['translated_entries']}/{progress['total_entries']})")

    return import_count


def update_world_dictionary_from_batch(batch_file):
    """Extract new terms and patterns from a completed batch to update world dictionary."""
    # This is a placeholder for the agent to implement
    # The agent should read the batch, extract new character names, terms, etc.
    # and add them to world_dictionary.json
    pass


def show_checkpoint():
    """Display current translation progress."""
    data = load_translations()
    progress = get_progress(data)

    print("=" * 60)
    print("TRANSLATION PROGRESS")
    print("=" * 60)
    print(f"  Total entries:  {progress['total_entries']}")
    print(f"  Translated:     {progress['translated_entries']} ({progress['percent_done']}%)")
    print(f"  Pending:        {progress['pending_entries']}")
    print(f"  Total scenes:   {progress['total_scenes']}")
    print(f"  Done scenes:    {progress['completed_scenes']}")
    print(f"  Scenes w/ work: {progress['pending_scenes']}")
    print("-" * 60)

    if progress["pending_scenes"] > 0:
        print("  Scenes with pending translations:")
        for scene_name, info in sorted(progress["untranslated_by_scene"].items()):
            done_pct = round(100 * info["translated"] / info["total"], 1)
            bar_len = 20
            filled = int(bar_len * done_pct / 100)
            bar = "█" * filled + "░" * (bar_len - filled)
            print(f"    {scene_name:20s} [{bar}] {done_pct:5.1f}% ({info['translated']:4d}/{info['total']:4d})")


def find_similar_entries(text, threshold=0.5):
    """Find similar untranslated entries across scenes for consistency."""
    data = load_translations()
    results = []

    for scene_name, entries in data["scenes"].items():
        for entry in entries:
            if not entry["text_translation"]:
                orig = entry["text_original"]
                if text and orig and len(orig) > 10:
                    # Simple word overlap
                    words_a = set(text.lower().split())
                    words_b = set(orig.lower().split())
                    if len(words_a) > 0 and len(words_b) > 0:
                        overlap = len(words_a & words_b) / max(len(words_a), len(words_b))
                        if overlap >= threshold:
                            results.append((scene_name, entry))

    return results


def main():
    import argparse
    parser = argparse.ArgumentParser(description="DRAMAtical Murder Hungarian Translation Agent")
    parser.add_argument("--status", action="store_true", help="Show translation progress")
    parser.add_argument("--export-batch", type=int, metavar="SIZE", help="Export batch of N untranslated entries")
    parser.add_argument("--import-batch", metavar="FILE", help="Import completed batch")
    parser.add_argument("--scene", metavar="SCENE", help="Filter by specific scene")
    parser.add_argument("--find-similar", metavar="TEXT", help="Find similar untranslated entries")
    parser.add_argument("--checkpoint", action="store_true", help="Show detailed checkpoint info")

    args = parser.parse_args()

    if args.status or args.checkpoint:
        show_checkpoint()
        return

    if args.export_batch:
        scene_filter = {args.scene} if args.scene else None
        export_batch(batch_size=args.export_batch, scene_filter=scene_filter)
        return

    if args.import_batch:
        import_batch(args.import_batch)
        return

    if args.find_similar:
        results = find_similar_entries(args.find_similar)
        print(f"Found {len(results)} similar entries:")
        for scene, entry in results[:20]:
            print(f"  {scene}: {entry['text_original'][:80]}")
        return

    parser.print_help()


if __name__ == "__main__":
    main()
