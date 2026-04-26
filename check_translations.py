import json, re

with open('translations_for_hungarian.json', encoding='utf-8') as f:
    data = json.load(f)

SCRIPT = {'time', 'text', 'x', 'Center', 'y', 'add'}
META_RE = re.compile(r'^(\d+_\d+|hime\d+_(name|title)|dm[a-z0-9]+(/[a-z0-9]+)?[a-z]?_(name|title)|dm\d+/\w+)$')
VOICE_RE = re.compile(r'^<voice')

# Check that triggered dm4200-style breakage: scenes translated by k_b8.py
# k_b8.py translated: dm4200-dm4210 (already fixed) - look for nearby scenes too
# The issue was translation not matching original at all.
# Let me check for TRANSLATION LENGTH vs ORIGINAL LENGTH gross mismatch
# as a heuristic for "wrong scene" translations.

issues = []

for sid in sorted(data['scenes']):
    entries = data['scenes'][sid]
    for i, e in enumerate(entries):
        if not isinstance(e, dict):
            continue
        orig = e.get('text_original', '').strip()
        trans = e.get('text_translation', '').strip()
        if not trans or not orig:
            continue
        if orig in SCRIPT or META_RE.match(orig) or VOICE_RE.match(orig):
            continue
        if orig == trans:
            continue

        # Check for HTML/tag mismatch
        orig_tags = set(re.findall(r'<[^>]+>', orig))
        trans_tags = set(re.findall(r'<[^>]+>', trans))
        if orig_tags != trans_tags:
            missing = orig_tags - trans_tags
            extra = trans_tags - orig_tags
            if missing or extra:
                issues.append((sid, i, 'TAG MISMATCH', orig[:60], trans[:60], f'missing={missing} extra={extra}'))

# Check for entries where translation is MUCH longer than original (possible concatenated text)
for sid in sorted(data['scenes']):
    entries = data['scenes'][sid]
    for i, e in enumerate(entries):
        if not isinstance(e, dict):
            continue
        orig = e.get('text_original', '').strip()
        trans = e.get('text_translation', '').strip()
        if not trans or not orig:
            continue
        if orig in SCRIPT or META_RE.match(orig) or VOICE_RE.match(orig):
            continue
        if orig == trans:
            continue
        if len(orig) > 5 and len(trans) > 5:
            ratio = len(trans) / len(orig)
            if ratio > 4.0:
                issues.append((sid, i, f'TOO LONG ({len(orig)}->{len(trans)}, {ratio:.1f}x)', orig[:80], trans[:80], ''))
            elif ratio < 0.25:
                issues.append((sid, i, f'TOO SHORT ({len(orig)}->{len(trans)}, {ratio:.1f}x)', orig[:80], trans[:80], ''))

# Check for English HTML/voice tags left in translation
for sid in sorted(data['scenes']):
    entries = data['scenes'][sid]
    for i, e in enumerate(entries):
        if not isinstance(e, dict):
            continue
        trans = e.get('text_translation', '').strip()
        if not trans:
            continue
        if '<voice' in trans or '<p>' in trans.lower() and '<p>' not in trans:
            pass  # Already handled by tag check

# Group by scene and show
from collections import defaultdict
by_scene = defaultdict(list)
for sid, idx, reason, orig, trans, extra in issues:
    by_scene[sid].append((idx, reason, orig, trans, extra))

print(f'Total issues: {len(issues)}')
print(f'Affected scenes: {len(by_scene)}')
print()

# Show non-tag issues first (potential wrong-scene content)
print('=== LENGTH MISMATCH ISSUES ===')
for sid in sorted(by_scene):
    items = by_scene[sid]
    for idx, reason, orig, trans, extra in items:
        if 'TAG' not in reason:
            print(f'{sid}[{idx}]: {reason}')
            print(f'  orig={orig}')
            print(f'  trans={trans}')
            if extra:
                print(f'  {extra}')
            print()

print('=== TAG MISMATCH ISSUES ===')
for sid in sorted(by_scene):
    items = by_scene[sid]
    for idx, reason, orig, trans, extra in items:
        if 'TAG' in reason:
            print(f'{sid}[{idx}]: {reason}')
            print(f'  orig={orig}')
            print(f'  trans={trans}')
            if extra:
                print(f'  extra={extra}')
            print()
