import json

with open("translations_for_hungarian.json") as f:
    data = json.load(f)

all_scenes = {}
names = []

# dm0260sl
sid = "dm0260sl"
entries = data["scenes"][sid]
t = ["10_1", "Egyáltalán nem.", "10_2", "Nem igazán, de..."]
names.append(sid)
all_scenes[sid] = (entries, t)

# dm0261
sid = "dm0261"
entries = data["scenes"][sid]
t = [
    "Egyáltalán nem. Pont olyan, mint te.",
    "Elgondolkodjak, hogy megköszönjem ezt a megjegyzést?",
    "Meg kéne. Ez bók volt.",
    "Köszönöm.",
    "Ahahaha... Örömömre szolgál.",
]
names.append(sid)
all_scenes[sid] = (entries, t)

# dm0262
sid = "dm0262"
entries = data["scenes"][sid]
t = [
    "Nem, nem hiszem, hogy furcsa. Csak egy kicsit viccesnek találom.",
    "......",
    "Mi?",
    "Köszönöm ötmilliószor, bébi.",
    "......",
    "...Mi a franc volt ez?",
    "Megpróbáltam egy kicsit változtatni. Hogy tetszett?",
    "...Hih―Ahahaha!",
    "Aoba?",
    "Hahaha, bocsi. Maradj csak a megszokottnál, oké?",
]
names.append(sid)
all_scenes[sid] = (entries, t)

# dm0270
sid = "dm0270"
entries = data["scenes"][sid]
t = [
    "Újra a homlokomat Renéhez dörgölöm, aztán leteszem az ágyra.",
    "Ren sosem változik. Bármi történjék, mindig együtt leszünk.",
    "Azután lassan elpakolom a szerszámokat, miközben egész idő alatt Rennel csevegek.",
]
names.append(sid)
all_scenes[sid] = (entries, t)

# dm0280
sid = "dm0280"
entries = data["scenes"][sid]
t = [
    "Jó reggelt.",
    "Jó reggelt.",
    "Másnap szokás szerint megyek dolgozni. Haga úr leltároz, amikor beérek.",
    "Az első dolgom, hogy a táskámat a pult mögé teszem, leteszem Rent, majd odamegyek Haga úrhoz.",
    "Bocsánatot kell kérnem a tegnapiért.",
    "Főnök?",
    "Igen?",
    "Elnézést a tegnapi kiszállítás miatt.",
    "Huh? Ó. Az már...",
    "Az arca elsötétül, ami egy kicsit megijeszt.",
    "Lehet, hogy az ügyfél leordította a fejét, miután elvesztettem a csomagot?",
    "Ha ez történt, az teljesen az én hibám.",
    "Öhm, tényleg sajnálom. Szeretnék az ügyfélnek is bocsánatot kérni, ha lehet...",
    "Ó, hát, arról a dologról...",
    "Haga úr megigazítja a szemüvegét, aggódó arckifejezéssel.",
    "A vevő már kifizette azt a terméket, szóval meg kellett kérdeznem, visszatérítést vagy cserét szeretne-e. De nem tudtam elérni őket.",
    "Még a központot is próbáltam hívni, de semmi.",
    "Semmi?",
    "Igen, semmi sem működött. Mivel a számlázási és szállítási cím megegyezett, először ellenőriztem a címet, de a személynek ott más neve volt...",
    "És nem emlékezett rá, hogy rendelt volna tőlünk bármit.",
    "Szóval... átverés volt?",
    "Jó esély van rá. Nem értem, miért csinálná bárki is.",
    "Igaza van. Ha átverés, mit nyerne vele az illető?",
    "Már kifizette a terméket. Csak bukták volna a pénzt.",
    "Nem hiszem, hogy kellene mást tennünk... de valami nem stimmel.",
    "Ja...",
    "Abba a Rhyme harcba rángattak be az alatt a kiszállítás alatt. Lehet, hogy összefügg?",
    "A nyugtalanság légköre lebeg felettünk, de nincs több időnk válaszokat keresni.",
    "Jaj, ki kellene nyitnunk.",
    "Haga úr kisiet a boltból.",
    "Nem szeretem így hagyni, de Haga úr nyomozása nem járt sikerrel, és nekem sincsenek további nyomaim.",
    "Azt hiszem, jobb, ha munkához látok.",
    "Elhatározva, hogy elfelejtem, elfoglalom a helyem a pult mögött.",
]
names.append(sid)
all_scenes[sid] = (entries, t)

total = 0
for sid, (entries, t) in all_scenes.items():
    assert len(t) == len(entries), f"{sid}: {len(t)} != {len(entries)}"
    for i, e in enumerate(entries):
        e["text_translation"] = t[i]
    total += len(t)
    print(f"{sid}: {len(t)} entries")

# dm0290
sid = "dm0290"
entries = data["scenes"][sid]
t = [
    "A délelőtt eseménytelenül telik. Az ebédszünet után kezdem a délutáni műszakot.",
    "Haga úr elment, egyedül hagytak a boltban.",
    "Igen... Igen. Hát, várjuk, hogy újra jelentkezzen.",
    "Kifújok egyet, miután letettem a telefont egy ügyféllel.",
    "A szokásos hangtrükk bevált ezen a fickón, szóval sikerült eladnom neki egy csomó szart.",
    "Kicsit bosszantó volt, mondjuk. Már hívott korábban, és tényleg nem akarta lerakni.",
    "Még mindig rázom le az undort, amikor megszólal a csengő.",
    "Egy ügyfél?",
    "Abbahagyom a pultnak dőlést és felállok.",
    "Sziasztok!",
    "Játszani jöööttünk!",
    "Hmpf.",
    "...Ó, ti vagytok.",
    "Csak a gonosz hármas.",
    "Túlzott sóhajt hallatok, és visszadőlök a pultnak.",
    "Semmi jó nem sül el abból, ha felbukkannak.",
    "Nem kell semmi balhé. Tűnés innen.",
    "Annyira idegesítő vagy.",
    "Idegesíííítőőő.",
    "Fogd be a hülye pofád, oké?",
    "......",
    "Ezek a hülye kölykök...",
    "Azonnal megtalálják Junkert, és kergetőzni kezdenek vele.",
    "Ott van!",
    "Várjááá!",
    "Kapjátok el!",
    "T-Takarítás!!!",
    "Junker menekül, ahogy csak tud.\r\n<p>\r\nÜgyes egy Allmate, és meglepően mozgékony is, szóval nem könnyű elkapni, de ez csak...",
    "Hé! Hé! Hé! Nem szaladgálunk!",
    "Elkaplak!",
    "Várj!",
    "Kapjátok el már!",
    "Gyeerüüünk már!!!",
    "T-Takarítás! Takaríííítás!!!",
    "Állj, az a polc billeg...",
    "És az a kartondoboz tuti le fog esni...",
    "......",
    "Valószínűleg fel kéne állnom és megállítani...",
    "...De a gondolat egy kicsit későn érkezik.",
    "Áááhh!!",
    "Ne mááár! Valami eltörööött!",
    "Eltört!",
    "És ez kinek a hibája?!",
    "Ti kölykök!",
    "Váá! Aoba mérges!",
    "Mérgegeges!",
    "Utálom a hirtelen haragú férfiakat!",
    "Pofa be! ...Te! Hé! Te is!",
    "Megragadom mindhármukat a gallérjuknál és kidobom őket a boltból.",
    "Uvá!",
    "Au!",
    "Gonosz! Gonosz vagy!",
    "Ó, csak fogd már be! Vagy megmutatom, milyen gonosz tud lenni egy felnőtt!",
    "Csípőre teszem a kezem, próbálva egy ijesztő tanárt imitálni.",
    "Csak a hülyeséget játsszátok! Miért nem gondolkodtok el azon, mit tettetek? Aztán irány haza.",
    "Uh, annyira idegesítő vagy! Pofa be, hülye!",
    "Hülye Aoba!",
    "Annyira szánalmas vagy, te vénember!",
    "......",
    "...Ti kis...",
    "TŰNÉS INNEN!",
    "<voice name='キオ' class='キオ' src='voice/dm02/9000420b10'>\r\n\"Waaaaaaaaaaah!!!\"",
    "640_1",
    "\"Waaaaaaaaaaah!!!\"",
    "640_2",
    "A kölykök elinalnak.",
]
assert len(t) == len(entries), f"{sid}: {len(t)} != {len(entries)}"
for i, e in enumerate(entries):
    e["text_translation"] = t[i]
total += len(t)
print(f"{sid}: {len(t)} entries")

# dm0300
sid = "dm0300"
entries = data["scenes"][sid]
t = [
    "Francba. Ez elég éretlen volt, még tőlem is...",
    "Azok a kölykök tényleg kihoznak a sodromból, tudod?",
    "Azt hiszem, jobb lesz kitakarítani a kupit, amit hagytak...",
    "Tyű...",
    "...Hm?",
    "Mintha hallottam volna valamit az előbb...",
    "Hűhűha?!",
    "V-Valami leesett az égből!",
    "......",
    "Egy férfinak tűnik.",
    "De... egy férfi az égből?",
    "Arca lefelé fekszik a járdán.",
    "Nem... halott, ugye?",
    "U-Ughh...",
    "!",
    "A férfi felkel, nyögve.",
    "Fú. Él...",
    "A megkönnyebbülésem azonban rövid életű. Amikor a férfi felnéz, megdermedek.",
    "Nincs arca!<k>\r\n<?>",
    "Nem, várj. Az egy gázálarc.",
    "...Hát, ez váratlan volt.",
    "A férfi körülnéz, a haját túrva.",
    "Jónak tűnik... de elég keményen csapódhatott a földnek.",
    "És miért visel gázálarcot?",
    "Felém fordul.",
    "......",
    "Pislogok, és visszafojtom a lélegzetem, remélve, hogy figyelmen kívül hagy és elmegy.",
    "Nincs ilyen szerencsém. Egyenesen odasétál hozzám.",
    "Mester, örülök, hogy jól van.",
    "...Huh?",
    "Mester?",
    "Követtem a hangját.",
    "Mi a fenéről beszél?",
    "Valami baj van?",
    "Öhm... Azt hiszem, összetéveszt valakivel.",
    "Valaki mással?",
    "Nem tudom, ki az a 'Mester', de nem én vagyok az.",
    "De igen, ön a mesterem, Mester.",
    "Mint mondtam, téved. Még sosem láttam maga előtt.",
    "Az nem igaz. Én vagyok Clear. Tegnap én hoztam vissza ide.",
    "Maga hozott ide?",
    "Tegnap... Most, hogy belegondolok, itt ébredtem fel, miután berángattak abba a Rhyme harcba.",
    "Várj... Maga volt az, aki berángatott a Rhyme-ba?",
    "Nem láttam a nyúlfős fickó arcát, és szerintem hasonló ruhát viselt.",
    "Nem, nem én voltam. De azt hittem, maga a mesterem, Mester, szóval idehoztam.",
    "...Ördögi kör.",
    "Hallottam a hangját tegnap, Mester.",
    "'Halál és pusztítás.'",
    "...Mi?",
    "Ez ismerősen hangzik...",
    "Hol hallotta-- Gah?!",
    "Hirtelen megcsípi az arcomat.",
    "Au! Ou! Az fáj!",
    "Mester, ma kicsit másnak tűnik. Lazábbnak talán? Nehéz leírni.",
    "A gázálarcos fickó megrázza a fejét egy sóhajjal.",
    "Mi van ezzel a fickóval?!",
    "Engedjen el!",
    "Rendben.",
    "Francba, ez fájt...\r\nMi a baj ezzel a fickóval?!",
    "Értetlenül biccenti a fejét, ahogy a könnyeimen át dörzsölöm az arcomat.",
    "Csak hogy megerősítsem, maga a mesterem, ugye?",
    "Mondtam, hogy nem!",
    "Szerintem maga az.",
    "......",
    "Néhány mély lélegzetet veszek, próbálva lehűteni a fejem.",
    "Nyugi. Csak fel akar húzni.",
    "Úgy döntök, fordítok a helyzeten. Lehet, hogy hülyét játszik, de talán megmutatja az igazi színét, ha eléggé felbaszom.",
    "Ha ő volt a tegnapi nyúlfős fickó, minden szándékom megvan, hogy visszafizessek.",
    "...Hé!",
    "Egy rúgást indítok a seggébe.",
    "Áhh!",
    "Hátrahőköl, a seggét szorongatva.",
    "...Huh?",
    "Térdre ereszkedik, jajgatva.",
    "Kérlek, Mester... Már repedt... Nem bír tovább...",
    "......",
    "...Ja. Semmi esély, hogy ő az a fickó.",
    "Túl kéne esnem ezen, és elintézni, hogy elmenjen.",
    "Akárhogy is, nem vagyok a mestere, és van munkám. Szia.",
    "Mi van velem?",
    "Menjen haza!",
    "Értettem.",
    "Engedelmesen bólint, és elkezd a zsebeiben kotorászni.",
    "Lassan, lassan előhúz...",
    "...egy bakelitesernyőt.\r\nHogy a francban fért bele?!",
]
assert len(t) == len(entries), f"{sid}: {len(t)} != {len(entries)}"
for i, e in enumerate(entries):
    e["text_translation"] = t[i]
total += len(t)
print(f"{sid}: {len(t)} entries")

# dm0300sl
sid = "dm0300sl"
entries = data["scenes"][sid]
t = ["10_1", "Miért az esernyő?", "10_2", "Bűvész vagy?"]
assert len(t) == len(entries)
for i, e in enumerate(entries):
    e["text_translation"] = t[i]
total += len(t)
print(f"{sid}: {len(t)} entries")

# dm0301
sid = "dm0301"
entries = data["scenes"][sid]
t = ["Bűvész vagy?", "Nem. Mondtam, a nevem Clear. Ki ez a Bűvész?", "...Felejtsd el."]
assert len(t) == len(entries)
for i, e in enumerate(entries):
    e["text_translation"] = t[i]
total += len(t)
print(f"{sid}: {len(t)} entries")

# dm0302
sid = "dm0302"
entries = data["scenes"][sid]
t = ["Mi van az esernyővel?", "Hogy érti?", "Úgy értem, egy esernyőt tart.", "Ó, igen. Mi van vele?", "Nem esik az eső. Miért vette elő?", "Azt hiszem, legközelebb kipróbálom. Nagyon köszönöm.", "......"]
assert len(t) == len(entries)
for i, e in enumerate(entries):
    e["text_translation"] = t[i]
total += len(t)
print(f"{sid}: {len(t)} entries")

with open("translations_for_hungarian.json", "w") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print(f"\nTranslated {total} total entries")
