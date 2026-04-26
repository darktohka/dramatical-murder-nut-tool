import json

with open("translations_for_hungarian.json") as f:
    data = json.load(f)

processed = {}

# dm0350sl (4) - choice after Noiz break-in
sid = "dm0350sl"
entries = data["scenes"][sid]
t = ["10_1", "Visszavágok.", "10_2", "Ez a fickó tizenkét éves vagy mi?!"]
assert len(t) == len(entries), f"{sid}: {len(t)} != {len(entries)}"
for i, e in enumerate(entries):
    e["text_translation"] = t[i]
processed[sid] = len(t)

# dm0351 (5) - branch A: talk back to Noiz
sid = "dm0351"
entries = data["scenes"][sid]
t = [
    "Pont olyan, mint egy hisztis gyerek!",
    "Figyelj rám egy <I>percre</I> is?! Az igazat mondom!",
    "Ránézésre se rebbenek.",
    "Tényleg nem emlékszem, hogy megverődtem volna! És a Rhyme-ról sem tudok semmit. Szóval―",
    "De a földre lök, félbeszakítva a mondatomat.",
]
assert len(t) == len(entries), f"{sid}: {len(t)} != {len(entries)}"
for i, e in enumerate(entries):
    e["text_translation"] = t[i]
processed[sid] = len(t)

# dm0352 (5) - branch B: fight physically
sid = "dm0352"
entries = data["scenes"][sid]
t = [
    "Elég legyen!",
    "Befelé irányzott térddel próbálom ellökni.",
    "De egyensúlyomat vesztem. Egy kézzel blokkol.",
    "...Ah!",
    "Kirántja a lábam alólam, és a falon lecsúszva a padlóra kerülök.",
]
assert len(t) == len(entries), f"{sid}: {len(t)} != {len(entries)}"
for i, e in enumerate(entries):
    e["text_translation"] = t[i]
processed[sid] = len(t)

# dm0360 (13) - Noiz pins Aoba
sid = "dm0360"
entries = data["scenes"][sid]
t = [
    "Aú...",
    "Fájdalom lövell a hátamba, ahogy rám mászik.",
    "Hé! Mit képzelsz?!" ,
    "Kuss.",
    "Üres arccal megragadja a karom és kicsavarja.",
    "Au! Au! Au! Au!",
    "Csak egy kar kell a Rhyme-hoz.",
    "Gah!",
    "Ez a fickó...!",
    "Ha azt akarod, hogy abbahagyjam, akkor harcolj.",
    "A könyököm nyikorog, ahogy hátrafelé csavarja a karom.",
    "Nem akarok Rhyme-ban harcolni vele, és Ren-t sem akarom belekeverni.",
    "Mit tegyek?!",
]
assert len(t) == len(entries), f"{sid}: {len(t)} != {len(entries)}"
for i, e in enumerate(entries):
    e["text_translation"] = t[i]
processed[sid] = len(t)

# dm0360sl (4) - choice: stairs or roof
sid = "dm0360sl"
entries = data["scenes"][sid]
t = ["10_1", "Valakit hallok a lépcsőn.", "10_2", "Valamit hallok a tetőn."]
assert len(t) == len(entries), f"{sid}: {len(t)} != {len(entries)}"
for i, e in enumerate(entries):
    e["text_translation"] = t[i]
processed[sid] = len(t)

# dm0361_vs (31) - branch A: Koujaku bursts in, Clear at window
sid = "dm0361_vs"
entries = data["scenes"][sid]
t = [
    "Hangot hallok a lépcső felől.",
    "De nincs időm kitalálni, mi lehet az.",
    "...Ah...!",
    "Aoba!",
    "?!",
    "Az ajtó hirtelen kinyílik, és Koujaku ront be.",
    "Koujaku! Miért―",
    "Küldtem egy üzenetet, nem? De hagyjuk! Ne merészeld Aobához nyúlni, seggfej!",
    "Koujaku morogva megragadja a szőke fickót.",
    "Tch.",
    "A földre zuhannak, birkózva.",
    "A karom szabad, de ez már nem sokat számít.",
    "Hé, hagyjátok abba!",
    "...Ah!",
    "Baszd meg!",
    "Ngh...!",
    "...Guh!",
    "Hé!",
    "Mindenhová gurulnak. Hiába próbálnám megállítani őket.",
    "A férfi kivédi Koujaku egyik támadását, majd a rése kihasználva megragadja a vállát, és térdeppel céloz a gyomrára.",
    "Koujaku a karjával blokkolja az ütést, és egy fejessel válaszol.",
    "Ngh!",
    "Lassítja, de azonnal újabb térdepet küld Koujaku gyomrára.",
    "...Ah, te kis szarházi!",
    "Koujaku épp a megfelelő pillanatban húzódik hátra. A másik fickó térdepe csak a kimonója szélét súrolja.",
    "Koujaku ökölbe szorított kézzel rántja hátra a karját. Már a végsőkig eljutott.",
    "...Aztán zaj hallatszik az ablak felől.",
    "Mindenki felé fordul.",
    "Mestereeeeeeeeem...",
    "......",
    "Te?!",
]
assert len(t) == len(entries), f"{sid}: {len(t)} != {len(entries)}"
for i, e in enumerate(entries):
    e["text_translation"] = t[i]
processed[sid] = len(t)

# dm0362_vs (75) - branch B: Clear from balcony, then Koujaku
sid = "dm0362_vs"
entries = data["scenes"][sid]
t = [
    "Nehéz dübörgést hallok a fejem fölül.",
    "De nincs időm kitalálni, mi lehet az.",
    "Aú...!",
    "Összeszorítom a fogam, ahogy éles fájdalom lövell a kicsavart karomban.",
    "...?",
    "Kérem, engedje el a mesterem.",
    "!",
    "Egy másik hang szólal meg.",
    "Arra fordulok...",
    "Te...",
    "Jó estét, Mester.",
    "Valahogy a gázálarcos fickó itt van.",
    "......",
    "A szőke férfi óvatosan feláll, távolságot tartva az új jövevénytől.",
    "Megdörzsölöm a fájó karom, és felkelek.",
    "Honnan jöttél?",
    "Az erkélyről. Mester, ő egy barátja?",
    "Nem... Huh? Úgy érted...",
    "Az erkélyre nézek...",
    "A tolóajtó tárva-nyitva van.",
    "És a zárat <I>kiszakították.</I>",
    "Mit csináltál?!",
    "Az ajtó zárva volt, úgyhogy kinyitottam.",
    "Nem erre gondoltam!",
    "Mester?",
    "Igen. Mester a mesterem.",
    "...Szórakozol velem?",
    "A betolakodó a gázálarcos férfira néz, majd rám.",
    "Hé, nekem fogalmam sincs, mi folyik itt.",
    "Ember, mekkora katasztrófa...",
    "......",
    "Mekkora egy rohadt vicc.",
    "...Ne mondd, hogy tényleg mérges lesz.",
    "A gázálarcos férfi felé fordul. Érzem a dühöt, ami a hátából árad.",
    "Hé!",
    "Meg kell állítanom őket. Ki fogja feltakarítani?!",
    "Aoba!",
    "Huh?!",
    "Az ajtó hirtelen kinyílik, és Koujaku ront be.",
    "Jól vagy?!",
    "Koujaku?! Miért―",
    "Küldtem egy üzenetet, emlékszel? Aztán láttam egy fura gázálarcos alakot bemászni az erkélyről.",
    "Szóval rohantam, ahogy csak bírtam.",
    "Úgy látszik, hozott egy barátot is.",
    "Koujaku rájuk mered.",
    "Ami engem illet, ti <I>mindketten</I> az utamba álltok.",
    "Szóval nem vagy a barátja?",
    "Nem éppen.",
    "A kapcsolatunk még nem nevezhető barátinak.",
    "Akárhogy is, jobb, ha most azonnal leléptek, mielőtt kirúglak benneteket.",
    "Igen? És hogy csinálnád?",
    "Mit gondolsz?",
    "Szeretném látni.",
    "Vigyorog.",
    "Nagy fegyvered van. Túlkompenzálsz?",
    "......",
    "Nem dől be ilyen nyilvánvaló csaléteknek, ugye? Úgy értem, nincs rá esély... ugye?",
    "A szívem hevesen ver, ahogy Koujaku recsegteti az ujjait.",
    "Ó... Ó, baszki.",
    "Nagy a pofád. Mi lenne, ha végleg befognám?",
    "Hé, várjatok egy percet!",
    "Koujaku a szőke fickó gallérja után kap.",
    "Hah!",
    "Ügyesen kivédi Koujaku támadását, lesüllyeszti a csípőjét és egy ütést küld.",
    "Koujaku épp azelőtt mozdul, hogy a férfi ökle az arcát érné, hajszálnyival kikerülve a csapást.",
    "...Várjatok, miért nézem csak?!",
    "Mondtam, hagyjátok abba! Ez az én szobám!",
    "Tényleg erősek!",
    "Ez a baj!",
    "Nem tudom, mi a helyzet a szőke fickóval, de Koujaku normál esetben roppant türelmes. De ha valami kihozza a sodrából, nincs megállás.",
    "Magazinok, szemét meg bric-à-brac repülnek vagy roppannak össze a lábuk alatt, ahogy dulakodnak.",
    "Aaaaaah...",
    "Nem érdekel a többi szar! Csak kérlek, hagyjátok békén a számítógépem!",
    "Az isten szerelmére, nem hagyjátok abba―",
    "Ekkor hallok valakit dühösen feljönni a lépcsőn.",
]
assert len(t) == len(entries), f"{sid}: {len(t)} != {len(entries)}"
for i, e in enumerate(entries):
    e["text_translation"] = t[i]
processed[sid] = len(t)

# dm0370 (6) - Granny yells
sid = "dm0370"
entries = data["scenes"][sid]
t = [
    "MÁR PEDIG ELÉG VAN A ROHADT ZAJBÓL! CSEND LEGYEN!",
    "Az ajtó kivágódik, és Nagyi üvöltése dübörög át a szobán.",
    "Mind a négyen megtorpanunk, az ajtó felé fordulva kuporodva.",
    "Ti kis kölkök...",
    "Ahogy szemügyre veszi a romokat, a szeme haragtól izzik, és egy vastag ér lüktet a homlokán.",
    "Mind! Lementek! Azonnal!",
]
assert len(t) == len(entries), f"{sid}: {len(t)} != {len(entries)}"
for i, e in enumerate(entries):
    e["text_translation"] = t[i]
processed[sid] = len(t)

# dm0380 (172) - Aftermath: donuts, Mizuki conversation, Noiz/Clear leave, cleanup
sid = "dm0380"
entries = data["scenes"][sid]
t = [
    "......",
    "......",
    "Aú...",
    "Néhány perccel később csendben ülünk az ebédlőasztalnál.",
    "A fejem lüktet, ahol Nagyi eltalált.",
    "Persze, nem csak nekem van friss púpom.",
    "Mindannyiunknak adott egy adag ökölpudingot, mondván, mindannyian egyformán hibásak vagyunk.",
    "Egy kicsit féltem, hogy a szőke fickó visszaüt, de csak állt és duzzogott.",
    "Miért? Mert egy törékeny öregasszony? Bár a 'törékeny' nem a legjobb szó rá...",
    "Amikor Nagyi megkérdezte, hogy történt ez az egész, bevallottam, hogy megint nyitva hagytam a bejárati ajtót.",
    "Az újabb púpot eredményezett.",
    "<I>Soha</I> többé nem felejtem el bezárni a bejárati ajtót.",
    "Most, hogy belegondolok, a gázálarcos srác azt mondta, Clear a neve.",
    "Épp olyan gyanús, mint a szőke srác...",
    "Aoba, gyere ide!",
    "Megyek.",
    "Felállok, megdörzsölöm a púpom a fejemen, és bemegyek a konyhába.",
    "Nagyi egy kosár frissen sült fánkot tart. Mintha édes illatot éreztem volna.",
    "Vidd ezeket az asztalra. Mindenki jól van a teával, ugye?",
    "Ja. Ja, amúgy, Nagyi...",
    "Mi az?",
    "Fel szabadna kelned? Hogy van a hátad?",
    "Talpon vagyok, nem? Ne kérdezz hülyeségeket, és csinálj már valamit.",
    "Leteszem a fánkos kosarat az asztalra, majd teát töltök mindenkinek és visszaülök a helyemre.",
    "Nagyi röviddel ezután csatlakozik hozzánk.",
    "Nehéz haragosnak maradni teli gyomorral, szóval egyetek.",
    "Éreztem, hogy valami finom illatozik! Tudja, mennyire szeretem a fánkját, Tae asszony.",
    "Csak egyél, és kész.",
    "Koujaku egyenesen a kosárhoz nyúl.",
    "A szőke fickó és Clear viszont csak zavartan bámulják a fánkokat.",
    "Egyetek, vagy ne. Döntsetek.",
    "Clear nem tud enni a maszk levétele nélkül, a szőke srác pedig nem tűnik érdeklődőnek.",
    "Vagy legalábbis gondoltam. Meglepő módon, a mogorva kifejezése ellenére, a betolakodó egy fánk után nyúl.",
    "Édes.",
    "Persze, hogy az. Milyen más fánk létezik?",
    "De édes.",
    "Ha nem szereted, ne edd meg.",
    "......",
    "Nagyi felhorkant, a férfi tovább majszolja a fánkját. Egyáltalán nem tudom kiolvasni.",
    "Clear felé fordulok. Még mindig mozdulatlanul ül.",
    "Nem kérsz egyet? Nagyi fánkja isteni.",
    "De igen.",
    "Akkor jobb, ha sietsz?",
    "Igen, kérek.",
    "Clear teljesen mozdulatlan marad.",
    "Le kell vennie a maszkot az evéshez, de vajon megteszi?",
    "Clear-t figyelem a teáscsészém pereme fölött, kíváncsián, mi fog történni.",
    "...Huh?",
    "Egy fánk hiányzik Clear oldaláról a kosárból.",
    "És... úgy tűnik, a maszkja fel-le mozog.",
    "Te... Most ettél meg egyet?",
    "Igen. Finom.",
    "...Tényleg egy varázsló vagy.",
    "Hogy ette meg a gázmaszkkal? Hogyan?",
    "...Felejtsd el.",
    "Fogok egy fánkot, és én is enni kezdek.",
    "Nagyi fánkja hidegen is finom, de frissen olyan lágy, pelyhes édessége van, ami betölti az egész szájat.",
    "Koujaku már végzett, és felkelt a helyéről, mire elkezdek enni.",
    "Mielőtt kimegy a folyosóra, visszafordul és int nekem.",
    "Magamra mutatok―<I>rám?</I>―és Koujaku bólint.",
    "Mi az?",
    "Otthagyom a félbeharapott fánkom az asztalon, és kimegyek a folyosóra.",
    "...Fú. Ember, hát ez őrület volt.",
    "Gondolom, Koujaku ki akart szabadulni a bizarr légkörből.",
    "Ja, azt elmondhatod.",
    "Amúgy, Mizuki. Elérted?",
    "Ja, felhívtam. Azt mondta, jól van... de fura hangja volt.",
    "Tényleg?",
    "Történt valami?",
    "Hát, emlékszel, amikor üzentem, hogy Mizuki furcsán viselkedik? Az igazság az, hogy a bandámnak volt egy kis nézeteltérése néhány Dry Juice-os sráccal.",
    "Mizuki ott volt akkor. Normális esetben közbelépett volna, hogy rendezze a dolgot, nem?",
    "Ezúttal csak állt és nézte―kábult arckifejezéssel. <I>Nekem</I> kellett közbelépnem.",
    "Furcsának találtam, szóval megkérdeztem, jól van-e. De csak annyit mondott, hogy hagyjam békén.",
    "Mizuki ezt mondta?",
    "Ja. Nem úgy nézett ki, mint önmaga. Mintha valami nagyon nyomasztaná.",
    "......",
    "Van ötleted, mi lehet az? Aggódott valami miatt mostanában?",
    "...Legutóbb, amikor a boltjában jártam, említette az eltűnéseket.",
    "Ja, a Rib bandák eltűnése.",
    "Úgy tűnt, nagyon nyomasztja.",
    "Sokat hallottam a városban...",
    "Morphine! Morphine!",
    "!",
    "Huh?!",
    "Valamit érzek a hátamnál, majd valami a földre esik.",
    "Ez... az egyik az övé!",
    "Az egyik kocka, ami a nyúl fickó övén lógott. A kabátom kapucnijába volt dugva egész idő alatt?!",
    "A kocka beugrik a nappaliba.",
    "Az a seggfej!",
    "...!",
    "Koujaku a kocka után ered.",
    "Hé, te kis szarházi. Most hallgatóztál, ugye?",
    "Mintha olyan titkokról beszéltél volna, amiket érdemes lenne titkolni.",
    "Baszd meg!",
    "Mint ez az eltűnéses szarság. Már senki sem csinálja a Rib-et. Biztos, hogy nem csak egy szomorú kísérlet életben tartani?",
    "Mi a fasz?!",
    "Koujaku hangja remeg a haragtól.",
    "Ez nem vicc, seggfej. Tényleg vannak emberek, akik nem jöttek vissza.",
    "Leszarom. Ha ennyire félsz, talán abba kéne hagynod.",
    "Te rohadék...",
    "Koujaku előrelép. A férfi jeges pillantást vet vissza.",
    "Mi a neved, okostojás?",
    "Te kezdd. Illik, nem?",
    "Mi a faszt képzelsz magadról, hogy az illendőségről beszélsz?",
    "Akkor felejtsd el.",
    "Várjatok. Nem kell elfajulnia. Az ő neve Koujaku. És tiéd?",
    "...Noiz.",
    "Utálom a kis okostojásokat, mint te.",
    "Nem igazán érdekel, mit gondolsz.",
    "Te meg...",
    "Elég.",
    "Nagyi megtöri a csendet, egyetlen szóval véget vetve a küzdelmüknek.",
    "Ha harcolni akartok, vigyétek ki. Elegem van a veszekedésetekből.",
    "...Bocsánat, Tae asszony.",
    "......",
    "Noiz Koujaku-ra pillant, majd szó nélkül feláll.",
    "Hé, hova mész?",
    "Hazamegyek.",
    "Kivonul a szobából.",
    "Ha végeztetek az evéssel, ti is húzzatok el.",
    "Clear feláll és meghajol előttünk.",
    "Köszönöm szépen. Viszlát, Mester.",
    "Hé, várj egy percet.",
    "Clear után megyek a folyosóra.",
    "Igen, parancsoljon?",
    "Nem tudom, lesz-e következő alkalom, de ha lesz, gyere be normálisan.",
    "Normálisan?",
    "Ne az égből zuhanj, vagy az erkélyen gyere át. Gyere be a bejárati ajtón, oké?",
    "Miért nem jöhetek az égből vagy az erkélyen?",
    "Mert furcsa, oké? És szívrohamot fogsz okozni.",
    "Szívroham... Értem. Azt hiszem, megértem.",
    "Clear a mellkasához érint.",
    "Öhm... Ja, azt hiszem...",
    "Mindig olyan sokat tanulok magával, Mester. Köszönöm szépen.",
    "...Oké.",
    "Legközelebb találkozunk.",
    "Persze...",
    "Clear újra meghajol, majd távozik a bejárati ajtón.",
    "Mi a helyzet ezzel a gázmaszkkal?",
    "Mi a fenét tudom én...",
    "Azt hittem, ismered?",
    "Nem igazán. Legalábbis nem hiszem.",
    "Nem <I>hiszed</I>?",
    "Miután megnéz, Koujaku kínosan dörzsöli a tarkóját.",
    "Bocsi az előbbiért. Csak elszakadt a cérna. Mondd meg Tae asszonynak, hogy sajnálom, oké?",
    "Már bocsánatot kértél. Szerintem rendben van.",
    "És sajnálom, hogy így elborult az agyam a szobádban.",
    "Hát, nem a te hibád volt. De rég láttalak ilyen mérgesnek.",
    "Koujaku felsóhajt, kissé kifulladva.",
    "Tudod, most esett le... Ő egy Rhyme bandában van.",
    "Tényleg?",
    "Ja. Azt hiszem, a Ruff Rabbits. Emlékszem, láttam, amikor összetűzésbe keveredtünk néhány tagjukkal.",
    "Tudta, hogy Rib-ben vagyok, szóval valószínűleg ugyanaz a fickó. Ember, most <I>tényleg</I> kiborultam.",
    "A Rhyme-nak is vannak bandái? Ezt nem tudtam.",
    "Azt hiszem, csak mostanában kezdték el szervezni őket. Főleg információmegosztásra, hallottam. Csak nem fér a fejembe.",
    "Sok Ribsteez családként tekint a bandájára, de a Rhyme szerintem más.",
    "Száraz, hatékony―ilyen benyomást kelt Noiz.",
    "Na, elég belőle. Megteszem, amit tudok, hogy segítsek Mizukin. És szólj, ha bármit megtudsz.",
    "Megbeszéltük.",
    "Később.",
    "Koujaku felemeli a kezét búcsúzóul, majd kilép a bejárati ajtón.",
    "...Fú.",
    "Kimerülten visszamegyek a szobámba. Olyan sok minden történt ma.",
    "Ja, igaz. Elfelejtettem elmondani Koujakunak, hogy Noiz kényszerített bele abba a Rhyme meccsbe.",
    "Inkább nem is mondom el. Csak újabb okot adna neki a balhéra.",
    "Csodálkozva, hogy hogyan lett ekkora káosz, kinyitom az ajtót... és hirtelen még fáradtabbnak érzem magam.",
    "Szent ég, mekkora rendetlenség a szobám...",
    "A francba...",
    "Ha eszembe jut Noiz pökhendi stílusa, újra feldühödöm.",
    "Úgy döntök, csak felszedek néhány dolgot a padlóról, mielőtt az ágyra vetem magam.",
    "A többit holnap elintézem. Ma túl fáradt vagyok.",
    "Felsóhajtok, és becsukom a szemem.",
]
assert len(t) == len(entries), f"{sid}: {len(t)} != {len(entries)}"
for i, e in enumerate(entries):
    e["text_translation"] = t[i]
processed[sid] = len(t)

# dm0384 (5) - broken balcony door
sid = "dm0384"
entries = data["scenes"][sid]
t = [
    "...Hm?",
    "Egy fuvallat kinyitja a szemem. Átnézek, és észreveszek egy hatalmas lyukat az erkélyajtón.",
    "Az az idióta...",
    "...Leszarom. Nem akarok felkelni.",
    "Majd később megcsinálom...",
]
assert len(t) == len(entries), f"{sid}: {len(t)} != {len(entries)}"
for i, e in enumerate(entries):
    e["text_translation"] = t[i]
processed[sid] = len(t)

# dm0390 (84) - Next day: kids attack, Noiz shows up, kisses Mio's hand
sid = "dm0390"
entries = data["scenes"][sid]
t = [
    "Másnap olyan fáradt vagyok, hogy alig érek be időben a munkába.",
    "Haga úr rögtön nyitás után elmegy, rám és Junker-re hagyva a boltot.",
    "Lassú a forgalom, szóval van elég időm gondolkodni a tegnapi eseményeken.",
    "Noiz és Clear.\r\nMég mindig nem tudom, mi a helyzet velük...",
    "Bár őszintén szólva, a ház kicsit üresebbnek tűnt, miután mind elmentek.",
    "Olyan, mintha jó lenne, ha néha történne valami izgalmas...",
    "Hum-Drum Junk. Miben segíthetek?",
    "......",
    "Halló?",
    "......",
    "A hívó szó nélkül leteszi.",
    "Mi volt ez? Valami átverés?",
    "Kamikazeeeeee!",
    "Kamikaze támaaaaadás!",
    "Ez a hely annyira béna!",
    "Az ajtó kinyílik, és egy rakás idegesítő hang tör be a boltba.",
    "Ti kölkök megint?!",
    "Ó, Aoba!",
    "Aobaaa!",
    "A képed ugyanolyan hülye, mint mindig!",
    "Nincs egyetlen aranyos csontocska sem a nyeszlett kis testükben...",
    "Ó! Célpont érzékelve!",
    "Bezárás!",
    "Most a figyelmük Junkerre terelődött.",
    "T-Takarííííííítás!!!",
    "Junker csikorogva megáll, és mögém próbál bújni.",
    "Várjatok. Nem így én leszek az új célpont?",
    "Várjatok! Várjatok!",
    "Várjatok csak!",
    "Fagy!",
    "Ah! Hé, ne másszatok rám!",
    "Míg a kis ördögökkel küzdök, hallom, hogy az ajtó újra kinyílik.",
    "Vevőre számítva felnézek, és látom―",
    "Noiz?!",
    "Szevasz.",
    "Mi a francot keres ő itt?!",
    "Noiz kíváncsian nézelődik a boltban, ahogy közeledik.",
    "A kisördögök elengednek, hogy megnézzék Noiz-t.",
    "Hé, várjatok egy percet! Mióta van nektek vevőtök?",
    "Egy vevő! Egy igazi vevő!",
    "Célpont váltás! Támadjátok a vevőt!",
    "F-Fogjátok már le, srácok!",
    "Mielőtt megállíthatnám őket, a kölkök Noiz-re támadnak.",
    "Francba, tuti hogy―!",
    "<voice name='キオ' class='キオ' src='voice/dm03/9000250b10'>\r\n\"Hűha!\"",
    "490_1",
    "\"Hűha!\"",
    "...Fú. Csak kitért előlük.",
    "Kio és Nao előrebuknak. És Mio...",
    "H-Hé! Engedj el!",
    "Noiz elkapta, mielőtt beleütközött volna, és felemeli, mint egy kiscicát.",
    "Engedj el! Mit képzelsz?!",
    "Mio Noiz mellét veri, hatástalanul. Ő csak bámul rá.",
    "A látvány kissé szürreális.",
    "Aztán, ahogy hitetlenkedve figyelem, Noiz valami teljesen váratlan dolgot tesz.",
    "Megfogja Mio kezét, az ajkához emeli, és megcsókolja.",
    "...Hűha.",
    "Mi...",
    "Mio még nálam is sokkoltabb. Mármint, persze, hogy az.",
    "Az arca élénkpiros lesz, és remegni kezd.",
    "M-Mi-Mi-",
    "Az erőszak nem vonzó tulajdonság egy lánynál.",
    "Mit lehet ilyenkor mondani...",
    "E-E-Engedj...",
    "Mio szája egy pillanatra céltalanul tátog, de aztán szorosan becsukja a szemét, vesz egy mély levegőt...",
    "Engedj el! Te lyukas perverz!",
    "Lyukas perverz?",
    "Noiz reakció nélkül leteszi Mio-t.",
    "Ő azonnal eliramodik, és miután biztonságos távolságba kerül, ujjal mutogat a férfi felé.",
    "Mi lesz, ha elkezdesz vérezni azokkal a lyukakkal az arcodon?!",
    "Mi?! Vér van?!",
    "Vér?!",
    "Kio és Nao a földön feküdtek, sérülteket színlelve az esésük után, de nővérük szavára azonnal felpattannak.",
    "Szerencsére úgy tűnik, a bátyjai nem vették észre Noiz kis előadását. Ez megnyugtató.",
    "Mit tettél Mio-val?!",
    "Mit tettéééél?!",
    "Semmit.",
    "Hagyjátok abba, ti ketten!",
    "Mio gyorsan lerázza őket. Az arca még mindig élénkpiros.",
    "D-De...",
    "Fussunk el!",
    "De még nem győztük le!",
    "Nem kell!",
    "Mio kirohan a boltból, sikoltozva. A testvérei gyorsan követik.",
]
assert len(t) == len(entries), f"{sid}: {len(t)} != {len(entries)}"
for i, e in enumerate(entries):
    e["text_translation"] = t[i]
processed[sid] = len(t)

for sid, cnt in processed.items():
    print(f"{sid}: {cnt} entries")
total = sum(processed.values())

with open("translations_for_hungarian.json", "w") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print(f"Translated {total} total entries")
