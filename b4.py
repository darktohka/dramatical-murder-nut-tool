#!/usr/bin/env python3
import json
with open("translations_for_hungarian.json") as f:
    data = json.load(f)

def ts(sid, t):
    entries = data["scenes"][sid]
    assert len(t) == len(entries), f"{sid}: {len(t)} != {len(entries)}"
    for i, e in enumerate(entries):
        e["text_translation"] = t[i]

# ============================================================
# Clear Route (dm10xx-dm15xx)
# ============================================================

# dm1010: Aoba and Koujaku running from police, choose same direction
ts("dm1010", [
    "Aoba!",
    "Koujaku és én véletlenül ugyanabba az irányba tartunk.",
    "Csak fuss tovább!",
    "Értettem!",
    "Futunk, sikátorokon át cikázva, véletlenszerű kanyarokat véve. Nincs időnk gondolkodni, merre megyünk.",
])

# dm1030: Catch breath, receive game, Haga's secret passage
ts("dm1030", [
    "", # hime0240_name
    "Kígyó a Paradicsomban",
    "", # hime0240_title
    "Kérlek, ments meg",
    "", # hime0250_name
    "", # hime0250_title
    "", # hime0270_name
    "", # hime0270_title
    "", # hime0280_name
    "", # hime0280_title
    "", # hime0290_name
    "", # hime0290_title
    "", # dm0480a_name
    "", # dm0480a_title
    "", # dm1030a_name
    "Haga úr",
    "", # dm1030a_title
    "Titkos út Platinum Jailhez",
    "Meddig futottunk?",
    "Végre megállunk, hogy körülnézzünk.",
    "Nem hallok már lépteket magunk mögött. Leráztuk őket?",
    "Hah, haa, haa...",
    "Hah, hah, haa...",
    "Koujaku és én találunk egy falat, amihez támaszkodhatunk, és kifújjuk magunkat. Úgy érzem, mindjárt szétrobban a tüdőm.",
    "...Mi?",
    "Ahogy kezdem úgy érezni, hogy újra kapok levegőt, a Coilom jelez.",
    "Ez egy játék.",
    "Még egyszer?! És miért pont most?!",
    "Koujaku Coilja is csörög.",
    "...Huh. Nekem is jött valami.",
    "Nem ugyanaz, ami Aobának is jött?",
    "Mi a...?!",
    "Úgy néz ki, autólejátszásra van állítva.",
    "Mi van?!",
    "Miféle játék az ilyen, ahol semmit sem lehet csinálni?",
    "Ez az első alkalom, hogy megkaptad?",
    "Ja. Még sosem láttam.",
    "Mondtam, emlékszel? Hogy kaptam valami fura játékot, ami magától játszott.",
    "Ó, erre gondoltál?",
    "Szóval, szerinted bejuthatunk Platinum Jailbe a végén lévő meghívóval?",
    "Meghívó? Az enyémben nem volt ilyesmi.",
    "Nézd csak.",
    "Megmutatom Koujakunak a meghívót.",
    "Hát, ezt írja.",
    "Neked nem jött?",
    "Még több értelmetlen szarság ebből a 'játékból'...",
    "...Bár, igazából...",
    "Nem tudok szabadulni a gondolattól, hogy ez a játék megjósolta Nagyi elrablását.",
    "Csak a képzeleted játszik veled.",
    "Ja, de közvetlenül azután, hogy megkaptam a játékot, nagyjából ugyanaz történt a valóságban is.",
    "...Rendben. Szóval szerinted mit próbál mondani ezúttal?",
    "Egy barlang, egy kincsesláda, egy kulcs és egy ajtó...",
    "Na, felejtsd el a játékot egyelőre. Az a meghívó viszont lehet, hogy valódi. Lehet, hogy tényleg bejutsz vele Platinum Jailbe.",
    "A Coilom újra jelez. Ezúttal egy üzenet.",
    "Van egy kép hozzácsatolva. A Régi Lakónegyed térképe.",
    "Egy hely pirossal van jelölve a Platinum Jailt körülvevő fal bal szélén.",
    "Találkoznunk kell Haga úrral. Induljunk.",
    "Mögötted.",
    "Észak felé vesszük az irányt.",
])

# dm1050: Underground tunnel to Platinum Jail
ts("dm1050", [
    "A hely, amit Haga úr megjelölt, egy földalatti járat bejáratának bizonyul az északi negyed szélén. Egy halom letört barikád gyűlt össze előtte.",
    "Haga urat ott találjuk. Ad egy módosított sokkolót önvédelemre.",
    "Szerinte a földalatti járatot az építőanyagok szállítására használták Platinum Jail építésekor.",
    "Az eredeti terv szerint Platinum Jail az egész szigetre kiterjedt volna, ezért a szállítási útvonal a Régi Lakónegyedig nyúlik.",
    "Amikor azokat a terveket leállították, csak ez a darab infrastruktúra maradt.",
    "Bár nagyrészt elfeledték, ez az út közvetlenül Platinum Jail kapujához vezet.",
    "Félretoljuk a barikádokat, és lemegyünk a rozoga lépcsőn.",
    "Az alagút koromsötét, és végtelennek tűnik.",
    "A végén lépcsőt találunk. A tetején... pedig egy olyan helyet, amilyet még sosem láttam.",
    "Egy óriási fehér kapu magasodik előttünk.",
    "Szóval ez Platinum Jail kapuja...",
    "...Tényleg tovább kellene mennünk?",
    "Biztos csapda, nem?",
    "A fejemben kavargó kételyek ellenére továbbmegyünk.",
])

# dm1070: Enter Platinum Jail, guide panda, Flame Willow
ts("dm1070", [
    "!",
    "Ahogy a kapu kinyílik, vidám zene és petárdák ropogása fogad minket.",
    "Mi a...?",
    "Üdvözöljük Platinum Jailben, Japán legnagyobb vidámparkjában, ahol a szerelem és az álmok valóra válnak!",
    "Egy fura kinézetű panda – aranyos akart lenni? – battyog ki elénk.",
    "Öt fehér ajtót látok mögötte.",
    "Csak a kiválasztottak léphetnek be a paradicsomba! Kérem, élvezze a tartózkodását!",
    "Paradicsom?",
    "Hát ez aztán nem gyanús.",
    "Egy cseppet sem zavarva a lelkesedésünk hiányán, a panda vidáman megnyom egy gombot a falon.",
    "Na hát, merre is tartanának önök ketten? Pörgessük meg a móka kerekét!",
    "Ó, igen! Flame Willow lesz! Erre tessék, kérem!",
    "A panda a bal szélső ajtóhoz megy, és táncolni kezd körülötte.",
    "A Flame Willow a szenvedélyes, izgalmakat kedvelő embereké! Ó, majd' kiugrik a szívük!",
    "Kezdődjön a móka!",
    "Ember, mi van ezzel a pandával? Nem értem.",
    "Jobb, ha résen vagyunk.",
    "Ja.",
    "Ez szinte biztos, hogy csapda, de már túl messzire jöttünk ahhoz, hogy visszaforduljunk.",
    "Kérem, helyezze a jegyét vagy meghívóját az ajtó melletti hitelesítő képernyőre!",
    "Meghívó? Erre gondolsz?",
    "Kinyitom a meghívót a Coilomon, és a képernyőhöz lépek.",
    "Platinum ID megerősítve. Üdvözöljük Platinum Jailben, Seragaki úr és kísérője. A beléptetés megkezdődött.",
    "Kísérői azonosító kiállítása. Kérem, helyezze kísérője Coilját a képernyőre.",
    "Koujaku a Coilját a képernyőhöz érinti.",
    "Megerősítve. Kísérői azonosító csatolva. Minden jogosultság a Platinum Jail ID-t illeti.",
    "Kérem, legyen óvatos, mivel a kísérői azonosító bizonyos tekintetben korlátozottabb jogokkal rendelkezik.",
    "További részletekért kérjük, tekintse meg a meghívókártya támogatási szakaszát. Élvezze a parkban töltött idejét.",
])

# dm1080: Explore Flame Willow, women with spider tattoo, Koujaku leaves
ts("dm1080", [
    "", # hime0250_name
    "Kígyó a Paradicsomban",
    "", # hime0250_title
    "Kérlek, Ments Meg",
    "", # hime0270_name
    "", # hime0270_title
    "", # hime0280_name
    "", # hime0280_title
    "", # hime0290_name
    "", # hime0290_title
    "", # dm0480a_name
    "", # dm0480a_title
    "", # dm1030a_name
    "Haga úr",
    "", # dm1030a_title
    "Titkos út Platinum Jailhez",
    "", # dm1080a_name
    "Koujaku",
    "", # dm1080a_title
    "(Nincs tárgy)",
    "Átmegyünk az ajtón, és egy vörös világban találjuk magunkat.",
    "Nem igazán tudom, hogyan írjam le... Az épületeknek régi japán hangulatuk van, de közben kicsit modernek is.",
    "És az eget csillagok ezrei borítják. Ilyet sose látnál a Régi Lakónegyedben.",
    "Platinum Jailben mind az időjárás, mind a napszak mesterséges. Azt hallottam, szinte mindig éjszaka van odabent.",
    "Az ötlet állítólag az, hogy mindennap bulihangulatot teremtsen, vagy hogy kikapcsolódást nyújtson, vagy ilyesmi...",
    "De a legszembetűnőbb dolog az égen a torony – Platinum Jail jelképe.",
    "Szóval ez az Oval Tower...",
    "Hallottam a pletykákat, de most látom először.",
    "Van benne valami nyugtalanító... mintha figyelné, mit csinálok.",
    "Flame Willow, huh...",
    "Koujaku felpillant a táblára, aztán körülnéz a környéken.",
    "Rossz érzésem van ezzel a hellyel kapcsolatban. Előbb kéne tájékozódnunk.",
    "Jó ötlet.",
    "Emleget a meghívó valamit a területről?",
    "Hadd nézzem.",
    "Kinyitom a meghívóhoz csatolt térképet.",
    "Platinum Jail térképe... Mit jelöl ez a jelzés?",
    "Biztos az a létesítmény, ahol megszállunk.",
    "Miért nem ott kezdjük?",
    "Jól hangzik. Ren, mutasd az utat...",
    "Te jó ég!",
    "Hangot hallva magam mögött, megfordulok, és két nőt látok ott állni.",
    "Bár a ruháik hangosak és csicsásak, az arckifejezésük és modoruk eleganciát árul el.",
    "Platinum Jail vendégei, ugye. Feltételezem, örökösnők vagy ilyesmi.",
    "Csodálatos ruhát viselsz.",
    "Az egyik nő intenzíven bámulja Koujakut. Úgy tűnik, nem ismeri.",
    "Ó, köszönöm.",
    "És milyen imádnivaló kis madár barátod van!",
    "Beninek hívják.",
    "Szeva.",
    "Ti ketten új vagytok itt?",
    "Újak vagyunk az egészben.",
    "Gondoltam! Olyan tanácstalannak tűntetek, szegénykék.",
    "Ja, hát mi―",
    "Koujaku mosolya hirtelen megfagy. A szeme az egyik nőre szegeződik.",
    "Egy nagy fekete pók tetoválás van a nyakán.",
    "Egy kisebb – de háromdimenziós – arany pók ül a tetején. Nyilván az Allmate-ja.",
    "Van valami az arcomon?",
    "A nő kíváncsian néz Koujakura. Ő azonnal visszaparancsolja a mosolyt az ajkára.",
    "Ó, bocsánat. Csak nem tudtam levenni rólad a szemem.",
    "Jaj nekem!",
    "Tetszik, amit látsz?",
    "Hát, egy nagyon szép hölgy vagy.",
    "Hehehe.",
    "Kedvellek.",
    "A nők vidáman kuncognak.",
    "Épp egy buliba tartottunk. Bár nem is tudom, lehet-e annak nevezni. Inkább egy hely, ahol lehet lazítani és beszélgetni.",
    "Csatlakozhattok, ha akartok.",
    "......",
    "Koujaku elhallgat. Le fogja őket rázni.",
    "...Legalábbis ezt hittem, de a csend csak folytatódik.",
    "Hé, na ne. Nem gondolod ezt komolyan, ugye?",
    "Tudom, hogy nőcsábász vagy, de van idő és hely, ember...",
    "Ez a paradicsom, és mi vagyunk a kiválasztottak. Nem kell ennyire óvatosnak lenni. Olyanok vagyunk, mint egy család. Lazulj el.",
    "...Ha így fogod fel, hogyan mondhatnék nemet?",
    "...Mi?!",
    "Nem hiszek a fülemnek.",
    "Hé, Koujaku!",
    "Koujaku a fülemhez hajol.",
    "Használhatom ezt az alkalmat információgyűjtésre. Működj együtt velem.",
    "Nem erről van szó...",
    "Ne aggód. Úgy néz ki, a Coiljaink működnek itt. Látod?",
    "Koujaku babrál a Coiljával. Pár másodperc múlva az enyém is jelez.",
    "......",
    "A barátod jól van?",
    "Igen, de nem csatlakozik hozzánk. Így egymagamé leszel.",
    "Hehe.",
    "Később, haver.",
    "Koujaku!",
    "Koujaku elsétál, egy-egy karral a nők körül.",
    "Csak állok ott döbbenten, és nézem, ahogy megy.",
    "Mi a franc?!",
    "Mármint, még ha... Az egy akkora seggfej húzás volt. Igaz, Ren?",
    "Ren kidugja a fejét a táskámból. Remélem, egyetért a felháborodásommal.",
    "Mármint, mindig is tudtam, hogy nőcsábász, de azt nem, hogy ennyire rossz.",
    "Koujaku mindig Koujaku... de mindennek megvan a maga ideje és helye.",
    "Tudhatná. Csak remélem, tényleg az információ miatt csinálja...",
    "Utálnám azt hinni, hogy ennyire sekélyes...",
    "Mi ketten egyformán...",
    "Érzem, hogy nő a nyugtalanság a mellkasomban.",
    "Ez az utolsó dolog, amin szeretnék gondolkodni... de nem tudok szabadulni a csalódottság érzésétől.",
    "Soha nem gondoltam volna, hogy elszaladgál néhány csajjal egy ilyen helyzetben.",
    "Most mit csináljak?",
    "Hát, elment. Talán kéne egyedül nyomoznom.",
    "Jó ötlet.",
])

# dm1090: Aoba explores Platinum Jail alone
ts("dm1090", [
    "Sétálok egy kicsit, követve Platinum Jail térképét a Coilomon.",
    "Ahol csak nézek, egy hirdetés ragadja meg a tekintetemet.",
    "\"Különleges Ünnepség\"",
    "Minden óriási digitális plakáton és hirdetőtáblán ez van, szóval nem lehet kikerülni.",
    "Biztos az az esemény, amit Nagyi említett. Valószínűleg jó ötlet elmenni rá.",
    "Sajnos nagyjából ennyi információt szedtem össze a sétám során.",
    "Kezdek elegem lenni az összes táblából, amik Platinum Jailt és Toue-t dicsőítik.",
    "...Kimerültem.",
    "Sokat sétáltál.",
    "Ja. Talán kéne megnéznünk, hol szállunk meg. Irányítás, kérlek.",
    "Rendben.",
    "Úgy döntök, beugrok valami gyorsétterembe útközben.",
    "Még a kis dolgok is ki tudnak készíteni, ha éhes vagyok, szóval a gyomrom megtöltése prioritás. Persze ez Platinum Jail gyorsétterme. Még a kirakat is díszesebb, mint bármi, amit odakint találnál.",
    "De túlélem. Aztán Ren útmutatását követve végre megérkezem a célállomáshoz.",
    "A hely egy lakóövezetnek tűnő részen van, extravagáns villák sorai között.",
    "A miénk egy kisebb épület a sor végén.",
    "A többi épülethez képest kicsit öregebbnek tűnik.",
    "Egy táblán a \"GLITTER\" felirat áll az ajtó fölött.",
    "A szomszédos épület fölött más szó van, szóval feltételezem, ez az épület neve.",
    "A Coilomat az ajtó melletti képernyőhöz tartom. A zár jellegzetes kattanása után megfordítom a régimódi kilincset és belépek.",
])

with open("translations_for_hungarian.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print("b4 done: Clear route dm1010-dm1090")
