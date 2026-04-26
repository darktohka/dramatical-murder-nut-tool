import json
import os

dir_path = os.path.dirname(os.path.abspath(__file__))
json_path = os.path.join(dir_path, 'translations_for_hungarian.json')

with open(json_path, encoding='utf-8') as f:
    data = json.load(f)

scenes = data['scenes']

def ts(sid, texts):
    entries = scenes[sid]
    assert len(entries) == len(texts), f'{sid}: expected {len(entries)}, got {len(texts)}'
    for i, entry in enumerate(entries):
        if isinstance(entry, str):
            scenes[sid][i] = texts[i]
        else:
            entry['text_translation'] = texts[i]

ts('dm3550scr', [
    "!",
    "Átható sikolyok szegeznek a helyemhez.",
    "Sikolyok, üvöltések, robbanások, fegyverropogás.",
    "Nem bírok megmozdulni a káosz közepette.",
    "A területet buja erdő veszi körül, és élénkpiros, nyaldosó lángok, amelyek sűrű, fekete füstöt okádnak.",
    "Az ég sötét, mégis olyan tisztán látok, mintha nappal lenne.",
    "Emberek rohangálnak rémülten. Néhányan menekülni próbálnak... mások üldözőbe veszik őket.",
    "Ez... Mink múltja.",
    "A még mindig vérző seb, amelyet Mink a szívében rejteget.",
    "...!",
    "A szívem hirtelen kihagy egy ütemet. A testem lángol.",
    "Olyan forró...",
    "Olyan forró...!",
    "...!",
    "Rákényszerítem magam, hogy a testemre nézzek. Nem égek. Ez olyan, mint a Rhyme, egy illúzió.",
    "De a fájdalom olyan valóságos! Alig kapok levegőt – éget a torkom, a tüdőm tele van füsttel.",
    "Gah... Ha...!",
    "Ez nem valóság, mondom magamnak. Olyan, mintha egy felvételt néznék.",
    "Tudom, de a fájdalom olyan erős. Átizzadtam. Alig bírom visszatartani a hányást.",
    "Mintha még nem lenne elég, a sikolyok egyre hangosabbak.",
    "Guh...!",
    "De mozognom kell.",
    "Meg kell találnom Minket...",
    "A karjaimat szorosan magam köré fonva, hogy védjem magam a láthatatlan lángoktól, lassan előre araszolok.",
    "Ez nem valóság.",
    "Ez mind a múltban történt.",
    "Továbbmegyek, ismételgetve magamban ezeket a szavakat, keresve Minket a jajveszékelők és haldoklók között.",
    "...Nincs ott.\r\nSehol sincs.",
    "Hol van?",
])

ts('dm3560scr', [
    "Ne! Hagyd abba! Kérlek!",
    "!",
    "Sikolyok mögöttem.",
    "Segítség! Segíííítség!",
])

ts('dm3560sl', [
    "",
    "",
    "",
    "",
])

ts('dm3570scr', [
    "Uwaaaaaaah!",
    "Ne! Ááááááá!",
    "...Ismét egy sikoltást hallok magam mögött.",
])

ts('dm3570sl', [
    "",
    "",
    "",
    "",
])

ts('dm3580scr', [
    "Uwaaah!",
    "Ííííí!",
    "Neeee!",
    "!",
    "Azok a hangok...!",
    "Megfordulok, és egy katonát látok, amint gyerekeket üldöz.",
    "Két fiú és egy lány. A kölykökre emlékeztetnek, akik mindig terrorizálnak a munkahelyemen.",
])

ts('dm3580sl', [
    "",
    "",
    "",
    "",
])

ts('dm3590scr', [
    "V-Valaki! Segítsen!",
    "!",
    "Amikor megfordulok, egy katonát látok, amint egy idős nőt üldöz.",
    "Azonnal Mamára gondolok...",
])

ts('dm3590sl', [
    "",
    "",
    "",
    "",
])

ts('dm3600scr', [
    "Állj! Tűnj el!",
    "!",
    "Amikor megfordulok, egy katonát látok, amint egy férfit üldöz.",
    "Mizukira emlékeztet...",
])

ts('dm3600sl', [
    "",
    "",
    "",
    "",
])

ts('dm3601scr', [
    "Hagyd abba!",
    "Képtelen vagyok figyelmen kívül hagyni, odarohanok és egy rúgást helyezek el a katonán.",
    "Füstfelhőként tűnik el.",
    "Megmentettél!",
    "A férfi elfut.",
])

ts('dm3602scr', [
    "......",
    "Nem. Meg kell találnom Minket!",
    "Elfordulok, és továbbmegyek.",
])

ts('dm3611', [
    "...Ngh.",
    "Miután órákig tartó fájdalmon verekedtem át magam, a jelenet végre megváltozik.",
    "Egy raktáron megyek keresztül. Gyéren világított, és rozsda szaga van.",
    "Vastag láncok lógnak a mennyezetről, fémdobozok hevernek szerteszét.",
    "A végtelennek tűnő raktár végén van egy fal egy öreges ajtóval.",
    "Vajon Mink a túloldalon van?",
    "Lassan közelítek az ajtóhoz.",
    "A túloldalon egy kis, négyzet alakú szoba van. Egy ismerős alak áll bent.",
    "Mink!",
    "Megtaláltam...!",
    "Ahogy felé futok, Mink némán fordítja a fejét, hogy rám nézzen.",
    "......",
    "Jól vagy?",
    "Kijutunk innen.",
    "Igen!",
    "Rendben van, úgy tűnik. Hála istennek.",
    "Lehunyom a szemem, és arra koncentrálok, hogy elhagyjuk ezt a világot.",
])

ts('dm3612', [
    "Amikor kinyitom a szemem, visszatértünk Toue fehér szobájába. Mink mellettem áll.",
    "Sikerült...\r\nDe ez majdnem túl könnyű volt.",
    "Csak ezek az emlékek tartották fogva Minket?",
    "Azt hittem, láttam valami mélyebbet is...",
    "Bár aggódom Mink miatt, körülnézek a szobában.",
    "...Toue eltűnt.",
    "Hol van Toue? Utána kell mennünk.",
    "...Nem.",
    "Huh?",
    "Mink megragadja a vállam.",
    "Fontosabb dolgunk van.",
    "Rám néz. A szeme sötéten csillog.",
])

ts('dm3613', [
    "......",
    "...Már megint itt? Abban az erdőben Mink múltjából?!",
    "Hogyan...",
    "Már használtam a Scrap-et...",
    "......\r\n<p>\r\n...Nem.",
    "Nincs vége.",
    "Még mindig Mink fejében vagyok.",
    "A Scrap kísérletem... kudarcot vallott...",
    "A lángok vörösre festik Mink testét. A haja lobog a forró szélben, a kezei az arcomon.",
    "Nem tudom, átvészeljük-e ezt együtt.",
    "Szóval csak a legfontosabb részt viszem magammal belőled.",
    "...Mi...?",
    "Mink szemei mintha rajtam keresztül néznének.",
    "Látom a lángokat tükröződni bennük.",
    "Hirtelen rémület fog el, próbálok elmenekülni.",
    "...!",
    "De két kézzel megragadja a nyakam.",
    "Az emberi test legszentebb része... a fej.",
    "Az a rész, amely a lelket őrzi. Védd a fejet, és a démonok nem lophatják el a benne lévő lelket.",
    "Miről... beszélsz...",
    "Ugyanazt a szagot árasztod, mint én.",
    "A halál árnyékát... az élet pusztítását...",
    "!",
    "Helyes, hogy itt legyél a végén.",
    "Mink... Hé!",
    "El kell innen jutnom!",
    "A Scrap kudarcot vallott. Mind azért, mert megváltoztattam a múltat.",
    "Mert megmentettem azokat, akiknek meg kellett volna halniuk.",
    "A múlt a múlt. Senki sem változtathatja meg.",
    "Egy beavatkozónak, mint én... soha nem kellett volna közbeavatkoznia.",
    "Magammal viszlek. A... lelkedet.",
    "Mink szorosan magához ölel.",
    "Nem! Mink! Engedj el! Engedj el...!",
    "Mink...!",
])

ts('dm3614ed', [
    "Mostantól a szellemed biztonságban lesz...",
    "Örökké magammal tartom...",
    "Örökké...",
    "Örökké...",
])

ts('dm3620scr', [
    "...Ugh.",
    "Nem változtathatod meg a múltat.",
    "Mindez már megtörtént.",
    "Arra kényszerítve magam, hogy figyelmen kívül hagyjam a bűntudatot, lehunyom a szemem, és hátat fordítok a hangoknak.",
    "Ahogy küzdök a perzselő hőség ellen, hangot hallok előttem.",
    "...Egy szívverés?<k>\r\nVagy a hullámok zúgása?",
    "A gyengéd hang visszhangzik a téren, lassan elnyomva a körülöttem lévő pokoli zajt.",
    "Még a hőség is mintha enyhülne, bár lehet, hogy csak képzelem.",
    "Bárhogy is legyen, erőt ad, hogy folytassam.",
    "Továbbmegyek, keresve Minket.",
])

ts('dm3630scr', [
    "Ahogy haladok előre, a táj lassan megváltozik körülöttem.",
    "Az erdő eltűnik, és nemsokára egy hatalmas raktáron át sétálok.",
    "A mennyezet, a falak és a padló mind rozsdásak.",
    "Nehéz láncok törött darabjai lógnak a mennyezetről, fémdobozok hevernek szerteszét. Nyomasztó.",
    "Néha hallom a víz csöpögését. Nincs más hang ebben a hatalmas, üres térben.",
    "Bármilyen messzire megyek is, végtelennek tűnik. Még a falat sem látom előttem.",
    "A korábbi hőség teljesen eltűnt, de most egy növekvő fáradtságot érzek a lábamban.",
    "Tudom, hogy csak a képzeletemben létezik, de a lábam olyan nehéz, mint a kő. Minden lépés egyre nehezebb, mintha sűrű sárban gázolnék.",
    "Ugh...",
    "A lábam csattanása a fém padlón végigvisszhangzik az egész testemben.",
    "Mintha maga a tér próbálna távol tartani.",
    '"Maradj távol" – érzem, mintha egy hangot hallanék.',
    "De nem adhatom fel. Mennem kell tovább.",
    "A hang újra megszólal, ezúttal egy gutturális suttogásként.",
    "A szavak idegen nyelven vannak. Nem tudom, mit mondanak, de nyugtalansággal töltenek el.",
    "...!",
    "Rosszul vagyok. A suttogások az idegeimre mennek, és a lábam súlya sem segít.",
    "Hirtelen egy varjú rikoltása hasít a fülembe. Hallom a szárnyak csapkodását, de sehol egy madár.",
    "Meddig tart még ez a hely? Ahogy továbbmegyek, ajtók kezdenek megjelenni az oldalakon.",
    "De mindegyik rozsdás és leláncolt.",
    "Minden lépéssel... nő a kétségbeesésem.",
    "Haa, haa, haa...",
    "De továbbmegyek, és amikor már biztos vagyok benne, hogy nem bírok egy lépést sem...",
    "Egy fal állja végre az utam. Közvetlenül előttem egy ajtó.",
    "Haa, haa... Ngh...",
    "A kezeimet az ajtóra teszem, lihegve kapkodok levegőt. Minknek... a túloldalon kell lennie.",
    "Miután abbahagytam a zihálást, kinyitom az ajtót.",
])

ts('dm3640scr', [
    "A túloldalon egy négyzet alakú szoba van.",
    "Ugyanolyan rozsdás, mint a raktár, de van egy alak a közepén, nagyjából ember méretű.",
    "Rájövök, hogy az alakot vastag, erős láncok kötik össze.",
    "A sötétben közelítek az alakhoz, és bekukucskálok a láncok közötti egyik résen.",
    "Amikor meglátom, mi van ott... elakad a lélegzetem.",
    "Mink...!",
    "A láncok alatt egy fém szék van. Mink ül benne... nem, hozzá van kötözve.",
    "Le van hajtva a feje, így nem látom az arcát, de kétlem, hogy akár egy ujját is meg tudná mozdítani.",
    "Le kell szednem azokat a láncokat.",
    "?!",
    "Abban a pillanatban, hogy az ujjaim hozzáérnek a láncokhoz, egy zsibbasztó sokkot érzek, szikrák repkednek a levegőben. Gyorsan visszahúzom a kezem.",
    "Basszus!",
    "Még egyszer...!",
    "!",
    "A sokk ismét visszalök. Ez nem fog menni.",
    "Mit tehetek?",
    "......",
    "Egy gondolat jut eszembe.",
    "Elutasít <I>engem.</i>",
    "Mink fejében vagyok. Ő irányít mindent.",
    "Ez a Mink, tetőtől talpig láncokba kötve, az, amit Mink \"esszenciájának\" nevezhetnénk.",
    "Ezek a láncok... Mink <i>csapdában</i> hiszi magát.",
    "Szóval először... el kell pusztítanom ezt a hitet.",
    "Ismét felé nyúlok.",
    "Mink... Meg tudsz mozdulni. Siess, gyere ki onnan.",
    "A hangom hallatán a lánc a kezem alatt összeomlik.",
    "Egy nagyobb láncért nyúlok beljebb.",
    "...?!",
    "Ezúttal, amikor hozzáérek a lánchoz, egy füstfelhő lövell ki. Rántok egyet a kezemen.",
    "Az ujjaim vörösesbarnára színeződtek ott, ahol a lánchoz értem.",
    "Egy szempillantás alatt a folt átterjed a kezemen, és elkezd felfelé kúszni a karomon.",
    "Rozsda. Ugyanaz a rozsda, amely beborítja ennek a térnek minden centiméterét.",
    "Felsikoltok, kétségbeesetten rázva a kezem.",
    "Forrónak érződik, mintha égne, de ugyanakkor hideg is.",
    "Mink... Ennyire ki akarsz zárni?!",
    "...A francba...!",
    "Összeszedem a bátorságom, és a másik kezemmel nyúlok.",
    "Ismét egy füstfelhő gomolyog elő, rozsdával borítva be. Ugyanakkor még több lánc ereszkedik le a mennyezetről.",
    "A láncok belém csapódnak rozsdás karjaimba, miközben Mink teste köré tekerednek.",
    "!",
    "És a karjaim... üvegszerűen összetörnek.",
    "Majdnem elájulok a fájdalomtól.",
    "Megroggyan a térdem. A verejték elhomályosítja a látásom.",
    "Tudom, hogy nem valóságos... de ez túl sok. Túl sok!",
    "...Hnngh...!",
    "Mink egyetlen izma sem rándult.",
    "Miért... \r\nMiért taszítasz el?",
    "Nem...",
    "Nem adom fel. Most nem...!",
    "Taszíts el, amennyire akarsz...\r\nEl foglak pusztítani!",
    "Ugh... Ugaaaah...!",
    "A fájdalommal küzdve feltápászkodom.",
    "A karjaim eltűntek. Szóval csak annyit tehetek, hogy―",
    "Az állkapcsommal megragadom az egyik láncot.",
    "Hátrahőkölök, próbálom letépni.",
    "...Ngh.",
    "Több lánc csapódik felém.",
    "Nincs remény?!",
    "Mink...!",
    "Ebben a pillanatban Mink egy kicsit felemeli a fejét.",
    "És akkor―",
    "Kinyitja a szemét, és egyenesen rám néz.",
    "...!",
])

with open(json_path, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

# Verification
sids = ['dm3550scr','dm3560scr','dm3560sl','dm3570scr','dm3570sl','dm3580scr','dm3580sl','dm3590scr','dm3590sl','dm3600scr','dm3600sl','dm3601scr','dm3602scr','dm3611','dm3612','dm3613','dm3614ed','dm3620scr','dm3630scr','dm3640scr']
total_expected = 0
total_translated = 0
print('=== VERIFICATION ===')
for sid in sids:
    ents = scenes[sid]
    expected = len(ents)
    total_expected += expected
    translated = sum(1 for e in ents if isinstance(e, dict) and e.get('text_translation') and e['text_translation'] != e['text_original'])
    total_translated += translated
    all_done = all(isinstance(e, dict) and e.get('text_translation') for e in ents)
    status = 'OK' if all_done else f'{translated}/{expected}'
    print(f'{sid}: {expected} entries [{status}]')

print(f'\nTotal scenes: {len(sids)}')
print(f'Total entries: {total_expected}')
print(f'Translated: {total_translated}')
