#!/usr/bin/env python3
"""
Build pipeline: apply translations → reassemble .nut → repack script.npk.

Chains:
  1. apply_translations.py  — merges translations into decoded JSONs
  2. nut-tool asm           — reassembles JSON → .nut binaries
  3. copy .nut files        — overwrites originals in script.npk-unpacked
  4. dotnet NPK3Tool.dll    — repacks script.npk

Usage:
  python3 build_translations.py                     # full build (no repack)
  python3 build_translations.py --repack            # full build + repack script.npk
  python3 build_translations.py --repack-only       # only repack (skip translate + assemble)
  python3 build_translations.py --skip-assemble     # apply translations but don't assemble
"""
import json
import os
import shutil
import subprocess
import sys
import argparse

BASE_DIR = os.path.dirname(__file__)
PROJECT_DIR = os.path.join(BASE_DIR, "..")

EN_LANG_DIR = os.path.join(PROJECT_DIR, "script.npk-unpacked", "media", "script", "lang", "en")
EN_JSON_DIR = os.path.join(PROJECT_DIR, "script.npk-unpacked", "media", "script", "lang", "en_json")
TRANSLATED_DIR = os.path.join(PROJECT_DIR, "script.npk-unpacked", "media", "script", "lang", "en_translated")
TRANSLATIONS_FILE = os.path.join(BASE_DIR, "translations_for_hungarian.json")
APPLY_SCRIPT = os.path.join(BASE_DIR, "apply_translations.py")
NUT_TOOL = os.path.join(BASE_DIR, "target", "release", "nut-tool")
MWARE_DIR = os.path.join(PROJECT_DIR, "mware")
NPK3TOOL_DLL = os.path.join(MWARE_DIR, "NPK3Tool.dll")
SCRIPT_NPK_DIR = os.path.join(PROJECT_DIR, "script.npk-unpacked")
SCRIPT_NPK_OUT = os.path.join(PROJECT_DIR, "script.npk")


def step_apply():
    print("=" * 60)
    print("STEP 1/4: Applying translations to decoded JSONs...")
    print("=" * 60)
    result = subprocess.run(
        [sys.executable, APPLY_SCRIPT],
        capture_output=True, text=True
    )
    print(result.stdout)
    if result.returncode != 0:
        print(f"  FAILED: {result.stderr}")
        return False
    return True


def step_assemble():
    print("=" * 60)
    print("STEP 2/4: Reassembling JSON → .nut binaries...")
    print("=" * 60)
    json_files = sorted(os.listdir(TRANSLATED_DIR))
    count = 0
    errors = []
    for fname in json_files:
        if not fname.endswith(".json"):
            continue
        scene_name = fname.replace(".json", "")
        json_path = os.path.join(TRANSLATED_DIR, fname)
        nut_out = os.path.join(TRANSLATED_DIR, f"{scene_name}.nut")
        result = subprocess.run(
            [NUT_TOOL, "asm", json_path, nut_out],
            capture_output=True, text=True
        )
        if result.returncode == 0:
            count += 1
        else:
            errors.append((scene_name, result.stderr.strip()))
    print(f"  Reassembled {count}/{len(json_files)} .nut files")
    if errors:
        print(f"  Errors ({len(errors)}):")
        for name, err in errors[:10]:
            print(f"    {name}: {err}")
    return len(errors) == 0


def step_deploy():
    print("=" * 60)
    print("STEP 3/4: Deploying .nut files to script.npk-unpacked...")
    print("=" * 60)
    count = 0
    for fname in os.listdir(TRANSLATED_DIR):
        if not fname.endswith(".nut"):
            continue
        src = os.path.join(TRANSLATED_DIR, fname)
        dst = os.path.join(EN_LANG_DIR, fname)
        shutil.copy2(src, dst)
        count += 1
    print(f"  Deployed {count} .nut files to {EN_LANG_DIR}")
    return True


def step_repack():
    print("=" * 60)
    print("STEP 4/4: Repacking script.npk via NPK3Tool...")
    print("=" * 60)
    if not os.path.exists(NPK3TOOL_DLL):
        print(f"  ERROR: NPK3Tool.dll not found at {NPK3TOOL_DLL}")
        return False

    # Backup current script.npk
    if os.path.exists(SCRIPT_NPK_OUT):
        backup = f"{SCRIPT_NPK_OUT}.bak"
        shutil.copy2(SCRIPT_NPK_OUT, backup)
        print(f"  Backed up existing script.npk → script.npk.bak")

    result = subprocess.run(
        ["dotnet", NPK3TOOL_DLL, "-GM", "9", "-r", SCRIPT_NPK_DIR, SCRIPT_NPK_OUT],
        capture_output=True, text=True, cwd=MWARE_DIR
    )
    print(result.stdout)
    if result.returncode != 0:
        print(f"  REPACK FAILED: {result.stderr}")
        return False

    size = os.path.getsize(SCRIPT_NPK_OUT)
    print(f"  script.npk repacked: {size} bytes")
    return True


def main():
    parser = argparse.ArgumentParser(
        description="Build pipeline: apply translations → assemble → repack script.npk"
    )
    parser.add_argument("--repack", action="store_true",
                        help="Full build including script.npk repack")
    parser.add_argument("--repack-only", action="store_true",
                        help="Only repack script.npk (skip translate + assemble)")
    parser.add_argument("--skip-assemble", action="store_true",
                        help="Apply translations but don't assemble .nut files")
    args = parser.parse_args()

    os.chdir(PROJECT_DIR)

    if args.repack_only:
        success = step_repack()
        sys.exit(0 if success else 1)

    if not step_apply():
        sys.exit(1)

    if not args.skip_assemble:
        if not step_assemble():
            print("  WARNING: Some files failed to assemble, continuing...")

        if not step_deploy():
            sys.exit(1)

    if args.repack:
        if not step_repack():
            sys.exit(1)

    print("\n✓ Build complete!")


if __name__ == "__main__":
    main()
