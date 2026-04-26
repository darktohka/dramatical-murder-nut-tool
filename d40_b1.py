import json

with open('/home/user/DRAMAtical Murder/nut-tool/translations_for_hungarian.json') as f:
    data = json.load(f)

def ts(sid, texts):
    entries = data['scenes'][sid]
    assert len(entries) == len(texts), f'{sid}: expected {len(entries)} entries, got {len(texts)}'
    for e, t in zip(entries, texts):
        e['text_translation'] = t

ts('dm4010', [
    '...Francba!',
    'Lépteket hallok a sikátorban mögöttem.',
    'A zsaruk?!',
    'Gyorsítok, de aztán―',
    'Mester!',
    'Clear?!',
    'Hátranézek, és meglátom Cleart, ahogy utánam fut.',
    'Te meg mit...?!',
    'Kicsit lelassítok, hogy Clear utolérjen.',
    'A rendőrök még mindig követnek! Messzebb kell menekülnünk!',
    'Tudom!',
    'Tovább futunk.',
])

ts('dm4030', [
    '',
    '',
    '',
    '',
    '',
    '',
    '',
    '',
    '',
    '',
    '',
    '',
    '',
    'Haga úr',
    '',
    'Titkos út Platinum Jail-be',
    'Milyen messzire futottunk?',
    'Megállunk, és felmérjük a terepet.',
    '...Nh, haa, haa, haa...',
    'Haa, haa, most már rendben van. A rendőrök nem követnek tovább.',
    'Clear görnyedve liheg. A falnak dőlök, hogy kifújjam magam.',
    'Honnan... tudod... hogy már nem követnek?',
    'Hallanám a lépteiket, ha követnének.',
    'Tényleg...?',
    'Tényleg ilyen jó a hallása?',
    '...?',
    'Egy játék letöltése.',
    'Már megint?! Miért épp most...',
    'Egy játék?',
    'Úgy tűnik, magától játszódik.',
    'Mi a...',
    'Egy meghívó? Ez azt jelenti, bejuthatunk Platinum Jail-be?',
    'Úgy néz ki.',
    'Francba, ennek így sincs semmi értelme...',
    '...Nem. Várjunk csak.',
    'Ugyanezt kaptam, amikor Nagymamát elrabolták.',
    'Tényleg?',
    'Igen. Emlékszel? Az a dolog, amit arról az idős hölgyről meséltem, akit denevérek raboltak el.',
    'Igen. Említette.',
    'Miután megkaptam, Nagymamát tényleg elrabolták. Szóval azon gondolkodom, hogy ez is egy figyelmeztetés lehet.',
    'Nos, a lehetőséget mindenképp ki kell zárnunk. De a gyanússági szint az egekben van, ha engem kérdez.',
    'Igen...',
    'Azt sem tudom, ki küldi ezeket. Nagy eséllyel csapda.',
    'De egy barlang, egy kincsesláda, egy kulcs, egy ajtó...',
    'Mit jelenthet ez az egész?',
    'Ezúttal egy üzenet?',
    'Van egy kép csatolva. A Régi Lakónegyed térképe.',
    'Egy piros pont van a Platinum Jail-t körülvevő fal bal szélén.',
    'Találkoznunk kell Haga úrral. Induljunk.',
    'Rendben.',
    'Platinum Jail felé vesszük az irányt.',
])
