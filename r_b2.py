#!/usr/bin/env python3
import json

DATA_PATH = '/home/user/DRAMAtical Murder/nut-tool/translations_for_hungarian.json'
data = json.load(open(DATA_PATH, 'r', encoding='utf-8'))

# Import translations
exec(open('/home/user/DRAMAtical Murder/nut-tool/r_b2_translations.py', encoding='utf-8').read())

CHOICE_SL = {'dm5240sl','dm5380sl','dm5390sl','dm5400sl'}
FULLY_DONE = {'dm5310','dm5320','dm5330','dm5350','dm5370','dm5412ed','dm5490_vs','dm5521','dm5522ed','dm5530scr','dm5540_vs','dm5550','dm5570'}

SCENE_IDS = [
    'dm5200','dm5210','dm5220','dm5230','dm5240','dm5240sl','dm5241','dm5242',
    'dm5300','dm5310','dm5320','dm5330','dm5340','dm5350','dm5360','dm5370',
    'dm5380','dm5380sl','dm5381','dm5382','dm5390','dm5390sl','dm5391','dm5392',
    'dm5400sl','dm5401','dm5402','dm5411','dm5412ed','dm5420','dm5430',
    'dm5440_vs','dm5450_vs','dm5460','dm5470_vs','dm5480_vs','dm5490_vs',
    'dm5500scr','dm5510sl','dm5521','dm5522ed','dm5530scr',
    'dm5540_vs','dm5550','dm5560','dm5570','dm5580'
]

applied = 0
cleared = 0
missing = []

for sid in SCENE_IDS:
    if sid not in data['scenes']:
        continue
    if sid in FULLY_DONE:
        continue
    for e in data['scenes'][sid]:
        if sid in CHOICE_SL and e['type'] == 'string':
            e['text_translation'] = ''
            cleared += 1
            continue
        if e['type'] not in ('narrative', 'dialogue'):
            continue
        if e.get('text_translation', '').strip():
            continue
        orig = e['text_original']
        if orig in TRANS:
            e['text_translation'] = TRANS[orig]
            applied += 1
        else:
            missing.append(f'{sid}: {orig[:60]}')

json.dump(data, open(DATA_PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print(f'Applied: {applied}, Cleared choice labels: {cleared}')
if missing:
    print(f'Missing ({len(missing)}):')
    for m in missing[:20]:
        print(f'  {m}')
else:
    print('All translations complete!')
