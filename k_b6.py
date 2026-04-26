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
# Noiz Route: Tower infiltration (dm2270-dm2320lv)
# ============================================================

# dm2270: Aoba and Noiz find back door, Noiz charges guards, hack access
ts("dm2270", [
    "Körbejárjuk a tornyot, míg meg nem találjuk a hátsó ajtót.",
    "Két őr állomásozik ott.",
    "Meg kell figyelnünk őket egy darabig, keresve egy alkalmat, hogy besurranjunk – vagy legalábbis <I>én</I> ezt terveztem. De abban a pillanatban, hogy odaérünk, Noiz nekirohan a kapunak.",
    "Noiz!",
    "Ugh!",
    "Wah!",
    "Egy szempillantás alatt mindkét őrt leteríti.",
    "Siess.",
    "Mit képzelsz, mit csinálsz?!",
    "Odarohanni ennyire eszeveszetten!",
    "Zakatoló szívvel csatlakozom Noizhoz a torony hátsó bejáratánál.",
    "......",
    "Pár másodpercig bámulja az ajtót, aztán a Coilját az azonosító képernyőhöz érinti.",
    "Ha a felhasználó nincs jogosítva, hibát kellene dobnia.",
    "Azonban...",
    "A lámpa pirosról zöldre vált, és az ajtó sziszegve kinyílik.",
    "Kinyílt... De miért?",
    "A korábban kapott üzenetben benne volt. Minden ajtó nyitva van.",
    "Akkor tényleg...",
    "...csapda. Igen.",
    "Hidegség kúszik fel a gerincemen.",
    "De... nincs más választásunk.",
    "Induljunk.",
    "Váltunk egy pillantást, majd belépünk a toronyba.",
])

# dm2280: Inside tower, evade guards, elevator to top floor
ts("dm2280", [
    "A belső tér annyira fehér, hogy majd' megvakulok tőle, és olyan steril, mint egy kórház.",
    "Tükröződésünk hidegen csillan a falakon és a padlón, amik fényesre vannak polírozva.",
    "Azt hallottam, a torony egy része nyilvános, de mi a hátsó bejáraton jöttünk, szóval nincsenek vendégek.",
    "...Hé.",
    "Ahogy óvatosan haladunk a folyosón, meglátunk egy őrt sétálni felénk.",
    "Becsusszanunk egy mellékfolyosóra, és visszatartjuk a lélegzetünket.",
    "......",
    "Miután az őr elhaladt, csendesen visszaosonunk a folyosóra, szemmel tartva a környéket.",
    "A folyosó végén egy liftet találunk.",
    "Menjünk fel vele.",
    "Oké.",
    "Biztos, ami biztos, megvárjuk, míg az őr messze jár, aztán berohanunk a lifthez.",
    "Abban a pillanatban, hogy belépünk a várakozó liftbe, Noiz megnyomja a legfelső emelet gombját.",
    "A lift rándulva indul el.",
    "Kis megkönnyebbült sóhajt hallatok. Még korai lenne lazítani...",
    "Egy Coil sípolása vonja magára a figyelmemet. Noiz egy térképet néz.",
    "Vajon van valami terve?",
    "Egy idő után a lift lelassul, megáll, és az ajtók kinyílnak.",
])

# dm2290_vs: Noiz hacks network, security dog appears, fight
ts("dm2290_vs", [
    "Ez a folyosó ugyanolyan fehér, mint az első, de keskenyebb, és teljesen díszítetlen.",
    "Van itt valami, amit el kell intéznem.",
    "Noiz becsukja a térképet, és elindul a folyosón.",
    "Szemét a padlón tartva megy, mintha keresne valamit. Hirtelen megáll.",
    "Ez az.",
    "Noiz az állával a falra mutat, egy hálózati panelre.",
    "Letérdel elé, előhúz egy kábelt a Coiljából, és bedugja a csatlakozóba.",
    "Mit csinálsz?",
    "Feltöröm ennek az emeletnek a hálózatát.",
    "Miért pont itt?",
    "Ez az emelet tilos övezet. A biztonság innentől csak szigorúbb lesz, szóval elültetek egy hamis jelet, és lefagyasztom az egész emeletet.",
    "Bármit is csinálunk, kívülről úgy fog tűnni, mintha semmi gond nem lenne.",
    "Nem tart sokáig, de vesz nekünk egy kis időt.",
    "Noiz megnyitja a Coilja kijelzőjét, és nekilát a munkának.",
    "A kezei hihetetlen sebességgel mozognak, csak a kijelzőn lefelé áramló szöveg tart velük lépést, de így is eltelik egy kis idő.",
    "Izgatottan várom, hogy végezzen. Örültség ennyi időt eltölteni ellenséges területen. A kölyöknek vannak golyói, az tagadhatatlan.",
    "Kész vagy már?",
    "Majdnem.",
    "Noiz válaszol anélkül, hogy abbahagyná.",
    "Nyugtalanul hagyom a figyelmemet a folyosón vándorolni... és akkor észreveszek valamit.",
    "egy kutya?",
    "Az. Egy sima, fekete szőrű kutya, ami lazán sétál felénk.",
    "Mi a fenét keres itt egy kutya? Valakinek az Allmate-ja?",
    "Hé, Noiz!",
    "Mindjárt kész vagyok.",
    "Nem, ott van...",
    "Elharapom a mondatot, rájőve, hogy nem kéne elterelnem a figyelmét.",
    "Ehelyett kinyitom a táskámat, hogy lássam, mit gondol Ren.",
    "Ren, mi az? Miért van itt egy kutya?",
    "Aoba, fuss! Az a gép―",
    "Gép?",
    "A fekete kutya megáll...",
    "Aztán a szája tátva nyílik, felfedve egy hosszú fém csövet.",
    "!",
    "Ez egy biztonsági Allmate. Fel van fegyverezve.",
    "Felfegyverezve?! Noiz, fuss!",
    "Noiz felnéz, aztán félre akar ugrani.",
    "De mielőtt megtehetné, egy ragyogó vörös fény tör elő a kutya szájából.",
    "Vigyázz!",
    "...Ngh!",
    "Auu...!",
    "Épp időben rántom le Noizt a földre.",
    "Mi a franc volt ez?!",
    "A vállam fölött hátrapillantok. Ahol a sugár talált, a fal feketére égett.",
    "Megfagy a vérem. Mi lett volna, ha ez minket talál el?",
    "Ez szoros volt... Au!",
    "Éles fájdalmat érzek az oldalamban, amikor fel akarok állni. Az ingem elszakadt, a bőröm megégett.",
    "A sugár biztos meglegyintett, amikor elrántottam Noizt.",
    "Te...",
    "Inkább <I>azzal</I> törődj!",
    "Kétségbeesetten mutatok a kutyára.",
    "A fém cső egyenesen ránk irányul. Mennyi idő, mire újra lőhet?",
    "Ngh!",
    "Teljes döbbenetemre Noiz nekirohan a szörnyetegnek.",
    "Noiz!",
    "Azt látom, hogy előhúz egy kockát az övéről, és a kutya szájába nyomja.",
    "Egy pillanattal később füstfelhők gomolyognak a teremtmény torkából.",
    "Az első lábai rángatóznak, megrogyannak, aztán összeesik.",
    "Most... bedugta a csövet egy kockával, ami visszafelé sült el?",
    "Teljesen elmebeteg volt. Ha egyetlen másodperccel később...",
    "...Soha nem tanul, ugye? Bár tagadhatatlan, hogy megmentette a seggünket.",
])

# dm2300: More dogs appear, hide in storage room, Noiz confronts Aoba
ts("dm2300", [
    "...De a nyugalom rövid ideig tart.",
    "Egy újabb kutya, pont olyan, mint az első, jelenik meg a folyosó végén.",
    "Nem, nem egy. Több is!",
    "Tch, még több. Bírsz futni?",
    "Igen.",
    "Keressünk egy helyet, ahol elbújhatunk, amíg elmennek.",
    "Fájó oldalamat fogva futok le a folyosón Noiz mellett.",
    "Találunk egy ajtót kis üvegablakkal, és benézünk.",
    "Raktárnak tűnik. ami fontosabb, üres.",
    "Becsusszanunk a szobába, és elrejtőzünk a rendezett polcok között.",
    "Lélegzetünket visszatartva hallgatózunk, nincs-e hang kintről.",
    "A feszültség közepette alig hallom a kutyák lépteit.",
    "A léptek elérik az ajtót... és megállnak.",
    "......",
    "Néhány pillanat múlva újra indulnak, ezúttal távolodva.",
    "...Fúú...",
    "...Haa.",
    "Nagyot sóhajtok megkönnyebbülésemben.",
    "Ez szoros volt.",
    "......",
    "Odanézek Noizra. A semmibe bámul, mintha választ keresne valamire.",
    "Noiz?",
    "...Nem értem.",
    "Felém fordul.",
    "Olyan átható a tekintete, hogy összébb kell húzódjak.",
])

# dm2300sl: Choice - How does Aoba handle Noiz's stare?
ts("dm2300sl", [
    "10_1",
    "Dühösnek tűnik.",
    "10_2",
    "Elégedetlennek tűnik.",
])

# dm2301: Choice branch A - Aoba thinks Noiz is angry
ts("dm2301", [
    "Dühös lenne...?",
    "Miért lenne dühös?",
    "Tudod...",
    "...Aú!\"",
])

# dm2302: Choice branch B - Aoba thinks Noiz is unhappy
ts("dm2302", [
    "Megtanultam, hogy néz ki az arca, amikor elégedetlen.",
    "Ha van mondanivalód, mondd ki.",
    "Tudod...",
    " Aúú!\"",
])

# dm2310: Noiz touches Aoba's burn, they fight, Noiz pins Aoba
ts("dm2310", [
    "Noiz hirtelen kinyúl, hogy megérintse az égési sebet az oldalamon.",
    "Félrehúzódom, de így is fáj.",
    "Mi a francot képzelsz?!",
    "Noiz lenézően néz rám.",
    "Megsérültél. Mert megvédtél.",
    "De nem kértem a segítséged. Nem értem. Miért tetted?",
    "Már megint ez... Az a dolog megölt volna. Megmentettem a segged. Mi ezzel a probléma?",
    "Téged is megölt volna. Egy másodperccel lassabban, és ott lennél egy folt a falon.",
    "...Ebben nincs igazad.",
    "De mégis elébe ugrottál. Nincs értelme. Meg akarsz halni vagy mi?",
    "Hé! Miért kell így beállítanod? Nem várok köszönetet vagy ilyesmi, de na! És te? Téged nem érdekel, ha meghalsz?",
    "Nem.",
    "...!",
    "A vér egy pillanat alatt a fejembe szökken. Mielőtt megállíthatnám, behúzok egyet Noiznak.",
    "!",
    "Odanézek az öklömre, aztán Noiz arcára, sokkolva.",
    "Az arca piros, és egy csík vér szivárog a szája sarkából.",
    "Basszus.",
    "...Heh.",
    "Vigyorogva nyalogatja le a vért az ajkáról.",
    "...Gyere csak.",
    "Ngh!",
    "Forróság robban az arcomon, ahogy Noiz viszonozza az ütést.",
    "Aú... Te kis―!",
    "...Ngh!",
    "Aú! Te kis szarházi!",
    "Fogd be és üss!",
    "Aúú...!",
    "Váltogatjuk az ütéseket, újra és újra, míg végül a földre lök és ráül.",
    "A térde neki nyomódik az égési sebemnek az oldalamon.",
    "Áhh! Ez rohadtul fáj!",
    "......",
    "Szorosabbra szorítja a lábait körülöttem. A kis szarházi szándékosan csinálja!",
    "Áúúú... Gyere le! Mondtam, hogy rohadtul fáj!",
    "Ngh.",
    "A fájdalomtól feldühödve felhúzom a lábam, és térden rúgom az ágyékát, olyan erősen, ahogy csak bírom.",
    "Basszus, bocsi...!",
])

# dm2320lv: Noiz reveals he can't feel pain, emotional confrontation
ts("dm2320lv", [
    "Gyorsan felpillantok Noiz arcára, de ő csak lenéz rám, teljesen nyugodtan.",
    "Az arca is fel van dagadva az ütéseimtől, de alig tűnik észrevenni.",
    "Ez... nem fájt?",
    "......",
    "Noiz nem szól egy szót sem. Az arca sem árul el semmit.",
    "Ember... Ilyen volt múltkor is.",
    "Úgy tűnt, észre sem vette, amikor megégette a kezét a kávéval.",
    "Először azt hittem, csak a nagyképűség, vagy hogy nagyon magas a fájdalomküszöbe, de <I>ez?</I> Senki sem hagyhatja figyelmen kívül, ha térden rúgják a herezacskóját.",
    "Ráadásul, amikor visszaütött, nem igazán éreztem benne haragot.",
    "Normális esetben dühöt vagy valami más érzést várnék...",
    "De Noizból hiányzik ez. Soha nem habozik sem. A viselkedése szinte... gépszerű.",
    "...Nem fáj?",
    "...Nem.",
    "Noiz jegesen bámul rám.",
    "A hangja hidegebb, mint valaha hallottam.",
    "Semmi sem fáj. Sem az ütés, sem a rúgás, sem a szúrás. Semmi.",
    "Nem érzek fájdalmat.",
    "Egyáltalán?",
    "Vagy sok minden mást se – kivéve a nyelvemet. Nyomást érzek, azt hiszem, de ennyi. Olyan, mintha vastag gumi rétegbe lennék burkolva.",
    "Ezért mondtam, hogy nincs szükségem elsősegélyre vagy ilyesmire.",
    "......",
    "A sebeim maguktól szépen gyógyulnak. Mindig így kezeltem.",
    "De te nem vagy olyan, mint én. Te érzed a fájdalmat, ugye? Ezért nem értem, miért tettél ilyet.",
    "Hogy miért kockáztattad, hogy megsérülj, hogy―",
    "Mit nem lehet ezen érteni, te idióta?",
    "Félbeszakítom Noizt egy könnyed pofonnal.",
    "Először meglepődtem, amikor meghallottam, hogy nem érzi a fájdalmat.",
    "Annyira meglepődtem, hogy eltartott egy darabig, míg felfogtam.",
    "De ahogy hallgattam Noizt, ahogy olyan nyugodtan leírta...",
    "Kezdtem... szomorúnak érezni magam.",
    "Nem érezhet fájdalmat. Nem <I>érti</I> a fájdalmat.",
    "Emiatt még min mást nem érthet?",
    "A fájdalom az, ahogyan az emberek megértik egymást.\n<p>\nFájdalmat okozni másoknak... és viszont megsérülni... A fájdalmon keresztül, azon elmélkedve, ami <I>fájdalmat</I> okoz, tanuljuk meg, hogyan viszonyuljunk jobban egymáshoz, hogyan oldjuk meg a problémáinkat.",
    "De ő ezt nem tudja, ugye?",
    "Mert nem érzi a fájdalmat, nem érti mások fájdalmát sem.",
    "Ezért olyan rejtélyesek számára a tetteim.",
    "Valaki, aki tiszta aggodalomból segít neki, bármilyen hátsó szándék nélkül...",
    "Az túlmutat az elképzelésein. Az ő fejében <I>biztosan</I> van valami ok. Nem csoda, hogy azt hitte, a testére fáj a fogam.",
    "Szinte... gyerekesnek tűnik így.",
    "Úgy értem, mekkora hülyeség már. Még ha nem is fáj, attól még vérzel. Még meghalhatsz.",
    "Nem érzed a fájdalmat, szóval nincs szükséged segítségre? Miféle baromság ez?",
    "......",
    "Igazad van, megsérültem, amikor megmentettem a segged. De örülök, hogy megtettem. Egy kis karcolás semmi ahhoz képest.",
    "Mert felelősnek <I>éreznél</I> magad, ha meghalnék. És megnehezítené, hogy eljussatok Touéhoz.",
    "Nem. Mi a francért vagy ilyen kiábrándult? Nem arról van szó, hogy ki a felelős. Akárhogy is, megmentettelek volna.",
    "Akkor azért csináltad, mert meg akarsz dugni.",
    "Ne már ezzel! Nem azért. ...Nem tudom, el tudom-e ezt neked magyarázni úgy, hogy megértsd.",
    "Csak... segíteni <I>akartam</I> neked. Ugyanazért, amiért bekötöztem a kezed. Ezért rántottalak el a sugár útjából.",
    "Ennek nincs értelme.",
    "Hát, az emberek nem mindig logikusak. <i>Te</I> lehet, hogy nem érzel fájdalmat, de <I>engem</I> zavar, ha sérülsz. Szóval segíteni foglak, akár akarod, akár nem.",
    "Hülye vagy?",
    "Te se vagy jobb.",
    "Semmit sem nyersz vele. Csak időpazarlás.",
    "Na és? Nem gondolom, hogy pazarlás. Azt hiszem, mondhatjuk, hogy <I>önző</I> vagyok, mert azt csinálom, amihez kedvem van.",
    "Mi van, ha azt mondom, hagyd abba?",
    "Egy esély sincs. Le se szarom, mit akarsz. Akkor is csinálom, bármennyit <I>is</I> panaszkodsz.",
    "Ha ez zavar, akkor próbáld meg egyszer figyelembe venni az <I>én</I> érzéseimet! Talán akkor majd én is figyelembe veszem a tiédeket.",
    "......",
    "Noiz elhallgat. Gyorsan nyugtalanná válok, azon tűnődve, mondtam-e valami fura dolgot.",
    "...Tudod, mit mondtál az imént?",
    "Mi?",
    "Azt kérni, hogy 'vedd figyelembe az érzéseimet?' Nem hiszem, hogy találkoztam olyan fickóval, aki képes ilyet mondani egyenes arccal.",
    "......",
    "...Elég gázul hangzott. Elfordítom a fejem, az arcom hirtelen lángol.",
    "Elpirulsz.",
    "Fogd be.",
    "...Még senki sem próbálkozott ennyire velem.",
    "Az emberek vagy távolságot tartanak, vagy a testemet vagy a pénzemet akarják kihasználni.",
    "Visszafordulok hozzá. A hangja puhább, mint előtte, és ahol korábban az arckifejezése lapos és robotikus volt, most tanácstalanság ül rajta.",
    "A pénzed? Mi?",
    "A szüleim rohadt gazdagok.",
    "Gazdag vagy?",
    "A szüleim igen. De soha nem érdekelt az ilyen emberek, vagy bárki más. Szóval szétvertem a képüket, és aztán bajba kerültem.",
    "Mindig bajba kerültem, gyerekkorom óta. Nem érzek fájdalmat, szóval nem tudom, mikor kell abbahagynom. Folyton átléptem a határt.",
    "Szóval sírásra bírtam egy kölyköt, a szülei letolták az én szüleimet, a szüleim meg mondták, mekkora <I>csalódás</I> vagyok.",
    "Végül bezártak a szobámba, és megmondták, maradjak távol másoktól.",
    "Ez borzasztó...",
    "Legalább a szoba szép volt. Egy lakás, tényleg. Volt egy tanárom, meg szobalányok, akik hozták a kaját meg ilyesmi.",
    "De más nem jött hozzám, szóval amikor megsérültem, magam intéztem el.",
    "......",
    "Kezdetben olyan magányos voltam, hogy sírva aludtam el, de aztán hozzászoktam a magányhoz.",
    "Azt mondtam magamnak, hogy nincs szükségem senkire. El tudok intézni magam mindent.",
    "De... ez nem igaz, ugye?",
    "Úgy értem, ha ilyen körülmények között nőttem volna fel, valószínűleg én is ugyanígy állnék hozzá.",
    "Kényszerből egyedül élni, senkivel, akit barátnak hívhatnál...",
    "Idővel hozzászoksz. Már nem is kérdőjelezed meg, miért.",
    "Noiz nagyon tényszerűen beszél erről most, de rettenetesen szenvedhetett gyerekkorában.",
    "Miután a szüleid így bánnak veled... meg kell győznöd magad, hogy jól vagy egyedül, csak hogy túlélj.",
    "Hadd kérdezzek valamit. Ha, tegyük fel, figyelembe venném az érzéseidet, mi hasznom lenne belőle?",
    "...Először is, tényleg abba kéne hagynod, hogy mindent üzletként kezelj. De tegyük fel, hogy az. Biztosítani foglak, hogy elégedett legyél.",
    "Van bármi, ami alátámasztja ezt?",
    "Nem.",
])

with open("translations_for_hungarian.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

# Verification
scenes_to_check = ['dm2270','dm2280','dm2290_vs','dm2300','dm2300sl','dm2301','dm2302','dm2310','dm2320lv']
with open("translations_for_hungarian.json") as f:
    data2 = json.load(f)
print("=== Scene count verification ===")
total = 0
for sid in scenes_to_check:
    ents = data2['scenes'][sid]
    missing = sum(1 for e in ents if not e['text_translation'].strip())
    print(f"  {sid}: {len(ents)} entries ({missing} empty)")
    total += len(ents)
print(f"  TOTAL: {total} entries")
print("k_b6.py done: Noiz route dm2270-dm2320lv")
