import json, re, os

with open('translations_for_hungarian.json', encoding='utf-8') as f:
    data = json.load(f)

SCRIPT = {'time', 'text', 'x', 'Center', 'y', 'add'}
META_RE = re.compile(r'^(\d+_\d+|hime\d+_(name|title)|dm[a-z0-9]+(/[a-z0-9]+)?[a-z]?_(name|title)|dm\d+/\w+)$')
VOICE_RE = re.compile(r'^<voice')

lines = []

for sid in sorted(data['scenes']):
    entries = data['scenes'][sid]
    if not entries:
        continue

    scene_lines = []
    for i, e in enumerate(entries):
        if isinstance(e, dict):
            orig = e.get('text_original', '').strip()
            trans = e.get('text_translation', '').strip()
            speaker = e.get('speaker_en', '') or ''
            if trans and orig != trans:
                if orig in SCRIPT or META_RE.match(orig) or VOICE_RE.match(orig):
                    continue
                scene_lines.append((i, speaker, orig, trans))

    if scene_lines:
        lines.append(f'=== {sid} ({len(scene_lines)} lines) ===')
        for i, sp, orig, trans in scene_lines:
            lines.append(f'Line #{i}')
            lines.append(orig)
            lines.append(trans)
            lines.append('')
        lines.append('')

output = '\n'.join(lines)

outpath = 'translations_export.txt'
with open(outpath, 'w', encoding='utf-8') as f:
    f.write(output)

print(f"Exported {outpath}")
print(f"Scenes: {sum(1 for l in lines if l.startswith('==='))}")
print(f"Total lines: {len(lines)}")
print(f"File size: {os.path.getsize(outpath):,} bytes")
