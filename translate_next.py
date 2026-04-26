import json

with open("translations_for_hungarian.json") as f:
    data = json.load(f)

processed = {}

# dm0310 (14)
sid = "dm0310"
entries = data["scenes"][sid]
t = [
    "Viszlát.",
    "Kinyitja az esernyőt, megpördül, és elsétál.",
    "...Mi a franc?",
    "Nézem, ahogy megy, fejemet csóválva.",
    "...Csak visszamegyek.",
    "Olyan érzés, mintha egy csintalan szellemmel találkoztam volna.",
    "...Tegyünk úgy, mintha meg sem történt.",
    "Amikor visszaérek, Junkert teljesen kiakadva találom.",
    "Takarítás... Takarítás...?",
    "...Igaz. Teljesen elfelejtettem.",
    "Előveszem a portörlőt a pult alól és nekilátok.",
    "Egyedül... De ez jobb is. Ha a kölykök visszajönnek, nem akarok itt lenni.",
    "Tényleg sikerült mindent tönkretenniük...",
    "Miután befejeztem a rendrakást, bezárom a boltot és hazamegyek.",
]
assert len(t) == len(entries)
for i, e in enumerate(entries):
    e["text_translation"] = t[i]
processed[sid] = len(t)

# dm0320 (89)
sid = "dm0320"
entries = data["scenes"][sid]
t = [
    "Azon az estén, miután végeztem a munkával, elmegyek Mizukihoz egy csomaggal.",
    "Most kaptunk egy rendelést Mizuki boltjába, szóval gondoltam, kihasználom az alkalmat, hogy benézzek.",
    "Mizuki boltja, a Black Needle, közvetlenül a Hum-Drum Lomizdától északra van.",
    "Tetoválószalonként indult, de miután a várótermet bárrá alakította, egyfajta társasági hellyé is vált.",
    "A tetoválások elég népszerűek a városban, mind divatként, mind a Rib hovatartozás jelzéseként, szóval Mizuki boltja jól megy.",
    "Persze Mizuki az egyik művész, szóval ha kérném, megcsinálná. De nem érdekel az ilyesmi.",
    "A nap kezd lenyugodni, mire a Black Needle-hez érek.",
    "Ez Dry Juice terület. A banda tagjai tarkítják a környéket.",
    "Néhányukat megismertem Mizukin keresztül, szóval általában nincs gondom az átjutással.",
    "Hé, Aoba.",
    "Szevasz.",
    "A fickó, aki rám köszönt, a bandatetoválásával a kanapén heverészve cigizik.",
    "Mizu itt van?",
    "Ja. A szokásos helyén.",
    "Köszi.",
    "Bemegyek a bárba.",
    "Zene és a koccintó poharak hangja fogad. Mizuki a pult mögött ül, és poharakat pucol, pont mint általában.",
    "Szevasz.",
    "Mizu?",
    "Ó, Aoba. Mi szél hozott?",
    "Van itt egy csomag számodra.",
    "Ja, kaptam egy értesítést. Köszi, hogy elhoztad, öreg. Tedd csak oda.",
    "Mizuki az állával a pult végére mutat.",
    "Leteszem a csomagot, és leülök egy székre.",
    "Hogy érzed magad? Azt mondták, a srácaim tegnap este láttak kóvályogni a környéken.",
    "Ó, az. Hallottam, hogy a te területed felé vettem az irányt, miután összeestem.",
    "Ja. Alig álltál a lábaidon. Komolyan. Mondták, hogy egy fura fickó is veled volt.",
    "Gázálarcos?",
    "Ja, pont az. Ki volt az?",
    "Fogalmam sincs. Ma találkoztam először.",
    "Ma? Azt mondták, aznap este a vállán cipelt.",
    "Tudom, és azt mondja, a mestere vagyok vagy mi. Teljesen hülyének néz.",
    "Haha. Hangzik, mint amikor először találkoztunk.",
    "Ja, tényleg?",
    "Csak viccelek. Szóval, még mindig kevered a balhét, mi?",
    "Nem én keresem. Csak megtalál.",
    "Ahogy mondod. Akárhogy is, örülök, hogy jól vagy.",
    "Ja. Köszi.",
    "Aztán, az erős Rhyme körökben egyre nagyobb híre van az elrablásoknak.",
    "Igen, az a fickó is mondott valami ilyesmit.",
    "Ki?",
    "Koujaku. Ő volt az, aki a 'ganking' szót használta.",
    "Olyan okos az a kölyök. Szóval a Rib akciók már Rhyme-ra is átterjedtek.",
    "Ne is mondd. És ha már itt tartunk, a Rhyme az igazi probléma. Semmit sem tehetsz ellene pénz nélkül.",
    "A felszereléshez a Toue vállalat által gyártott cuccok kellenek. Az Allmate-okat sehol máshol nem árulják.",
    "És ha drága cuccok kellenek a győzelemhez, akkor a gazdagok nyernek. A többiek meg szívnak.",
    "Ráadásul Rhyme megsérülhetsz vagy meghalhatsz. De az emberek még mindig akarják?",
    "Ha a szegények szívnak, a dühük nő. Szerintem ez az, amit a Rhyme ad nekik-- egy kiút a haragjuknak.",
    "Hm.",
    "Többé-kevésbé értem.",
    "Én is, de az nem jelenti, hogy szeretem. De...",
    "Koujaku fickó viszont szereti a direkt megoldásokat. Azt hiszem, ez egy olyan kor, amikor az embereknek jobban meg kell érteniük a Rhyme-ot ahhoz, hogy boldoguljanak.",
    "Mizu, egy kicsit túl sokat gondolkozol ezen, nem?",
    "Tudom. Csak aggódom, érted? Imádom a bandám, a városunkat, és magamat is.",
    "Ráadásul Rhyme megsérülhetsz vagy meghalhatsz. De az emberek még mindig akarják?",
    "Hát persze. Én választottam ezt az életet. De nem akarom meghalni. Sem elveszíteni, amim van.",
    "Mizu komoly hangulata egy csésze kávét kíván.",
    "Inkább valami erősebbet, de megy a kávé is. Van kedved hozzá?",
    "Ja, persze.",
    "Mizu feláll és elindul a kávéfőző felé.",
    "Ahogy főzi a kávét, Mizuki hátat fordít nekem, és a szokásosnál komolyabb hangon szólal meg.",
    "Azt mondod, a tegnapi elrablás gyanús volt?",
    "Szerintem biztos, hogy valami összefüggés van azzal a hamis kiszállítással.",
    "Az mit jelent?",
    "A kiszállítás, ami miatt elraboltak. Teljesen kamu volt. A feltüntetett cím nem létezett, Haga úr nem tudta elérni a vevőt.",
    "Szóval csapda volt.",
    "Pontosan. És ezt a gázálarcos fickó, aki a segítségemre sietett, a mesterének hív. Miért?",
    "Ki az a gázálarcos? Ismerős?",
    "Nem, ma találkoztam először. Azt mondta, a hangom alapján talált rám, mert ismerős volt neki, vagy mi.",
    "A hangod? Ez ijesztő.",
    "Igazán?",
    "Az, hogy valaki ismeri a hangod, azt jelenti, hogy már hallotta korábban. És ha valaki, akit nem ismersz, tudja, hogy nézel ki vagy milyen a hangod...",
    "Ijesztő, nem?",
    "...",
    "De, és főleg, ha ez a valaki el akar fogni, mint ma, az nagyon is lehetséges.",
    "Igen... Ebben van valami.",
    "Nem akarlak megijeszteni, de szerintem valaki vadászik rád. Viselkedj óvatosan, oké?",
    "Tudom.",
    "Komolyan. Ha bármi gyanúsat látsz, szólj. És várom a új séródat a Black Needle-ben.",
    "Haha. Semmi szín alatt.",
    "De azért estére hívd fel a figyelmet magadra, te isteni hang.",
    "Ne is emlékeztess. Olyan kínos volt. Nyugtalanító, hogy a hangom ilyen messzire elhallatszik.",
    "Így van. Azt mondta a gázálarcos, pont a hangom alapján talált rám. És ha valaki, aki bántani akar, ugyanezt tenné?",
    "Aggódom, érted?",
    "Ja... köszi.",
    "Mizu felém tol egy csésze kávét.",
    "Köszönöm.",
    "Tae asszony, ő―",
    "Mi van Nagyi-val?!",
]
assert len(t) == len(entries), f"{sid}: {len(t)} != {len(entries)}"
for i, e in enumerate(entries):
    e["text_translation"] = t[i]
processed[sid] = len(t)

# dm0330 already translated, skipping
# sid = "dm0330"
# entries = data["scenes"][sid]
# processed[sid] = sum(1 for e in entries if e.get("text_translation"))

# dm0340 already translated, skipping
# sid = "dm0340"
# entries = data["scenes"][sid]
# processed[sid] = sum(1 for e in entries if e.get("text_translation"))

# dm0350 already translated (0/102 untranslated), skipping
# Entries in script only had 36 but scene has 102 - was done by previous script
# sid = "dm0350"
# entries = data["scenes"][sid]
# processed[sid] = sum(1 for e in entries if e.get("text_translation"))

for sid, cnt in processed.items():
    print(f"{sid}: {cnt} entries")
total = sum(processed.values())

with open("translations_for_hungarian.json", "w") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print(f"Translated {total} total entries")
