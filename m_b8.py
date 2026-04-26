import json

INPATH = "/home/user/DRAMAtical Murder/nut-tool/translations_for_hungarian.json"
OUTPATH = INPATH

with open(INPATH, "r", encoding="utf-8") as f:
    data = json.load(f)


def ts(sid, texts):
    scene = data["scenes"][sid]
    assert len(texts) == len(scene), f"{sid}: expected {len(scene)} entries, got {len(texts)}"
    for entry, new_text in zip(scene, texts):
        txt = entry.get("text_original", "")
        if txt and txt.strip():
            entry["text_translation"] = new_text
        else:
            entry["text_translation"] = ""


# ────────────────────────────── dm3650 (60 entries) ──────────────────────────────

ts("dm3650", [
    "Mi a franc volt ez?!",                          # 0
    "Kiszorítottak...?",                              # 1
    "Ne már...",                                      # 2
    "Elbuktam...?",                                   # 3
    "...Tsz!",                                        # 4
    "Fáj a fejem, de nincs időm ezzel törődni.",      # 5
    "Bár rettegek, felkelek, és Mink szemébe nézek.", # 6
    "......",                                         # 7
    "A hideg fényesség visszatért.",                   # 8
    "Lassan felemelkedik.",                            # 9
    "Nem... buktam el?",                              # 10
    "De kiszorítottak a fejéből...",                   # 11
    "......",                                         # 12
    "Nem vagyok biztos benne, mi folyik itt...",       # 13
    "...De egyvalamit tudok.",                        # 14
    "Scrappal megtudtam Mink valódi vágyát.",          # 15
    "Most már tudom a választ a kérdésemre. Tudom, mit akar elérni Mink.",
    # 16
    "Tudom, mi rejlik acélos tekintete mögött.",       # 17
    "Amit Mink akar... <k>az a halál.",                # 18
    "Bosszút áll, aztán meghal.",                      # 19
    "Toue lemészárolta a népét...",                    # 20
    "...Mink szívének velük együtt kellett meghalnia.", # 21
    "Nincs jövője a bosszún túl, nincs reménye.",      # 22
    "Bármilyen jövője lehetett is volna, arról önként mondott le.",
    # 23
    '"Mozoghatsz."',                                   # 24
    "Mikor ezt mondtam neki, az egyik lánc, ami kötözte, elszakadt.",
    # 25
    "De az a lánc csak az őr dala által ránk kényszerített varázs volt, ami a múltat idézte fel.",
    # 26
    "A többi lánc... Mink saját készítése volt.",      # 27
    "A gondolat eltölt kétségbeeséssel.",               # 28
    "De ugyanakkor mindennek van értelme.",             # 29
    "Mindent, amit Mink mondott és tett... Úgy érzem, végre megértem.",
    # 30
    "...Ngh.",                                         # 31
    "...Szétrobban a fejem.",                          # 32
    "Szörnyű érzés, mintha valami mászkálna az agyamban.",
    # 33
    "...Szarul nézel ki.",                             # 34
    "Mink halványan vigyorog.",                        # 35
    "...Huh?",                                         # 36
    "Kimerültség, fájdalom, frusztráció, kétségbeesés. Mindezt látom az arcodon.",
    # 37
    "......",                                          # 38
    "Tudja.",                                          # 39
    "Mink mindent tud. Hogy Scrapet használtam rajta... hogy megtudtam az igazi vágyát.",
    # 40
    "...Ez tényleg elég neked?",                       # 41
    "Bár a fejfájás alig hagy szóhoz jutni, erőt veszek magamon, és Mink szemébe nézek.",
    # 42
    "Így élni... ez tényleg elég neked?",              # 43
    "...Soha nem gondolkodtam másképp az életről.",     # 44
    "De...",                                           # 45
    "......",                                          # 46
    "Hirtelen Mink megragadja a karom.",               # 47
    "...Valami már egy ideje foglalkoztat.",            # 48
    "......",                                          # 49
    "Ugyanolyan szagunk van.",                         # 50
    "!",                                               # 51
    "Nem az élet szaga. Ellenkezője.",                  # 52
    "Úgy érted...",                                    # 53
    "Mink kissé összehúzza a szemét, majd elengedi a karom, és az ajtó felé fordul.",
    # 54
    "Induljunk.",                                      # 55
    "Hová megyünk?",                                   # 56
    "Toue után. Fent van.",                            # 57
    "Mink futni kezd.",                                 # 58
    "Utána iramodom, erőszakkal figyelmen kívül hagyva a tehetetlenség érzését, ami a gyomromat marcangolja.",
    # 59
])

# ────────────────────────────── dm3660 (55 entries) ──────────────────────────────

ts("dm3660", [
    "A folyosón megtaláljuk a motort az oldalán, ahol hagytuk.",   # 0
    "Mink felállítja és elfordítja a kulcsot.",                     # 1
    "De a motor nem indul.",                                        # 2
    "...Francba.",                                                  # 3
    "...Lépteket hallva felnézek. Egy csapat őr bukkan fel a folyosó végén.",
    # 4
    "És az élükön...",                                              # 5
    "Óóóóóh! TÉNYLEG régen láttalak!",                             # 6
    "...A francba. Megint te?",                                     # 7
    "Mink halkan káromkodik. De egy pillanattal később arckifejezése megváltozik.",
    # 8
    "Az őrök mögött... a Scratch tagjai vannak.",                   # 9
    "Biztos alaposan elverték őket. Az arcuk dagadt és véres.",      # 10
    "Nem tudom, hogy a francba szabadultatok ki legutóbb, de most túszaim vannak.",
    # 11
    "Főnök... annyira sajnáljuk...",                                # 12
    "...Egy zsarudat sem ismerek fel.",                             # 13
    "Mind új és fényes. A kutyáid egyike sincs itt most.",          # 14
    "Tényleg egy makacs szemétláda vagy. Lenyűgöző.",                # 15
    "Hé, kösz! Kár, hogy én nem mondhatom el ugyanezt. ...Hé.",     # 16
    "Akushima jelzésére a rendőrök Mink embereire céloznak.",        # 17
    "Ha akár egy <I>ujját</I> is felemelitek, halottak. BANG! BOOM! VÉGE!",
    # 18
    "Szóóóóval... egy izmot sem mozdítotok, ugye?",                 # 19
    "Akushima diadalmasan vigyorog.",                               # 20
    "Minkre pillantok, a szememmel kérdezve—",                       # 21
    '"Mit csináljunk?"',                                             # 22
    "Mink tekintete Akushimán marad.",                              # 23
    "Ha nem mozoghatunk...",                                        # 24
    "Most rám pillant.",                                             # 25
    "Értem, mire gondol.",                                          # 26
    "Ha nem mozoghatunk... csak egyetlen dolgot <I>tehetünk</I>.",   # 27
    "......",                                                       # 28
    "Összpontosítok, és Akushima szemébe nézek.",                    # 29
    "Ki kell jutnunk innen, bármi áron.",                           # 30
    "<I>Bármi</I> áron.",                                            # 31
    "Lássuk, <I>te</I> mozogsz-e.",                                 # 32
    "Mi?",                                                           # 33
    "De nem tudsz. Nem tudsz lépni... vagy akár csak egy ujjat sem mozdítani.",
    # 34
    "Mi a franc? Megőrültél?",                                      # 35
    "Akushima az embereire néz, majd rám, megvető mosollyal.",       # 36
    "Nem kell mindet elkapnom. Elég lesz néhány.",                   # 37
    "Egyikőtök sem mozoghat. A lábatok a földhöz ragadt. Egy centit sem mozdultok onnan, ahol álltok.",
    # 38
    "Ó, fogd be! Elegem van a szövegelésedből! Le van tartóztatva!",
    # 39
    "A nyál fröcsög Akushima szájából. A következő pillanatban lesüllyeszti a csípőjét, hogy támadjon.",
    # 40
    "...Huh?",                                                      # 41
    "...És ekkor rájön, hogy valami nincs rendben.",                 # 42
    "Lenéz a lábaira. Lassan megváltozik az arckifejezése.",          # 43
    "MI A FRAAAAAAAAANC?!",                                         # 44
    "Akushima leragadt—mintha a lábai odafagytak volna.",            # 45
    "Bármennyire is küzd a felsőteste, a cipőtalpa a földhöz ragad.",
    # 46
    "És néhány embere, főleg akik a legközelebb állnak hozzá, ugyanezzel a problémával küzd.",
    # 47
    "Hé! Hé! HÉ! HÉ! Mi a fasz ez—GAH!",                            # 48
    "Kihasználva a zavarodottságát, Mink egyik embere hátulról fejbe fejeli Akushimát.",
    # 49
    "Akushima azonnal összeesik a padlón.",                         # 50
    "Innen már mi vigyázunk, főnök!",                                # 51
    "Toue odafent van! Menjetek csak! Befejezzük a tervet, ha végeztünk itt!",
    # 52
    "Mink emberei elkezdik helyben verni a mozgásképtelen rendőröket.",
    # 53
    "Miután az embereivel vált egy pillantást, Mink felém fordul.",  # 54
])

# ────────────────────────────── dm3670 (35 entries) ──────────────────────────────

ts("dm3670", [
    "Visszamész velük lentre.",                                     # 0
    "Mi? Miről beszélsz?",                                          # 1
    "A többit egyedül is intézem.",                                  # 2
    "Azonnal vér tolul a fejembe.",                                  # 3
    "Minden után, ezt mondja <I>most?</I>",                         # 4
    "Tudom, hogy el akar lökni magától.",                            # 5
    "Régen csak mérges lettem volna, hogy parancsolgat. De most más.",
    # 6
    "Megyek veled.",                                                # 7
    "...Tsz. Nincs erre időm. Hé!",                                 # 8
    "Egy pillanat múlva Mink madara előbukkan a folyosó végéről.",   # 9
    "A vállára száll. Gyorsan megragadja, és kiveszi az AI chipet a hasából.",
    # 10
    "A chip egy vékony, kétcentiméteres négyzetkártya, ami az Allmate összes alapadatát tartalmazza.",
    # 11
    "Becsúsztatja a motor műszerfalának egy nyílásába, majd újra elfordítja a kulcsot.",
    # 12
    "Ezúttal a motor beindul.",                                     # 13
    "Anélkül, hogy pislogott volna, félredobja a madár mozdulatlan testét.",
    # 14
    "Hé! Mi a franc?!",                                             # 15
    "Az csak a váz. Most itt van benne.",                            # 16
    "Ne aggódj.",                                                   # 17
    "A madár hangja a motor hangszóróiból szólal meg.",              # 18
    "Ó. Hát persze.",                                               # 19
    "Erre számítottunk.",                                           # 20
    "Milyen érzés?",                                                # 21
    "Nem rossz.",                                                   # 22
    "Mink gyengéden megpaskolja a motor oldalát a tenyerével, majd a műszerfalhoz hajol, és suttog valamit, amit nem hallok.",
    # 23
    "Felegyenesedik.",                                              # 24
    "Te intézed a többit.",                                         # 25
    "Megoldva.",                                                    # 26
    "Hirtelen a motor elszáguld a folyosón. A zsaruk sikítanak, ahogy a kerekek alá kerülnek.",
    # 27
    "A Scratch tagjai éljeneznek, ahogy a zsaruk—akik mozogni tudnak—kétségbeesetten próbálnak menekülni.",
    # 28
    "Induljunk.",                                                   # 29
    "Mink megragadja a karom. Ellopakodunk a határozottan egyoldalú verekedéstől, a lépcső felé. Egy férfi utánam kiált.",
    # 30
    "Hé! Kék! Vigyázz a hátára!",                                    # 31
    "Megfordulok, és bólintok neki.",                                # 32
    "VISSZAAAAA AZONNAL!",                                           # 33
    "Akushima üvöltése elhal mögöttünk.",                            # 34
])

# ────────────────────────────── dm3680lv (73 entries) ──────────────────────────────

ts("dm3680lv", [
    "...Lépcsőzünk ami örökkévalóságnak tűnik, míg végül Mink kinyit egy ajtót és belép.",
    # 0
    "Ngh, haa, haa...",                                             # 1
    "A homlokom nedves az izzadságtól, és a látásom eltorzul a fájdalomtól. Mintha vastag tűket szúrnának az agyamba.",
    # 2
    "Biztos, mert korábban használtam az erőmet.",                   # 3
    "Előveszem a gyógyszert a táskámból, és a számba dobom az utolsó néhány tablettát.",
    # 4
    "......",                                                       # 5
    "Mink rám pillant. lenyelem a fájdalmat, és megyek tovább.",     # 6
    "Nem leszek teher, miután követeltem, hogy hozzon magával.",     # 7
    "A folyosón egy piros ajtó ragadja meg a figyelmem, éles kontrasztban a hófehér falakkal.",
    # 8
    "Teszek egy újabb lépést... és beleütközök valami szilárdba. A fejfájás miatt nem vettem észre, hogy Mink megállt.",
    # 9
    "Mielőtt bocsánatot kérhetnék, egy hang eltereli a figyelmem.", # 10
    "Huh...?",                                                      # 11
    "Biztos végeztek a szemét lennt.",                               # 12
    "A motor a mögöttünk lévő lépcsőházból bukkan elő, majd csikorgó fékekkel megáll a lábunknál.",
    # 13
    "Mink rám néz.",                                                # 14
    "Visszaküldelek.",                                              # 15
    "!",                                                           # 16
    "Mink tekintete azt mondja, engedelmeskedjek.",                 # 17
    "Csak lassítanál.",                                             # 18
    "A hangja lapos és érzelemmentes.",                              # 19
    "Megint ez? Ugyanaz, mint korábban. El akar lökni magától.",    # 20
    "Ha visszafordulok, Mink továbbmegy. Kegyetlen hatékonysággal teljesíti a célját.",
    # 21
    "A célja...",                                                   # 22
    "Megölni Toue-t...<K> aztán meghalni.",                         # 23
    "Ha most nem állítom meg...",                                   # 24
    "...Hagyom meghalni.",                                          # 25
    "Tudom, hogy ezt akarja. Nem lát más utat.",                    # 26
    "Nem akarja, hogy megállítsam.",                                # 27
    "...De hagyhatom így?",                                         # 28
    "Nem. Bármi történjék, nem hagyhatom elmenni.",                 # 29
    "Még ha azt is jelenti, hogy megtagadom tőle, amire a legjobban vágyik, nem hagyhatom, hogy Mink meghaljon egy olyan miatt, mint Toue.",
    # 30
    "...Tényleg szarul nézel ki.",                                  # 31
    "Ugyanazok a szavak, amiket a Scrapből való előbukkanásunk után mondott.",
    # 32
    "Figyelmen kívül hagyva a makacs fejfájást, egyenesen Mink szemébe nézek.",
    # 33
    "...Nem akarom, hogy meghalj.",                                 # 34
    "Már halott vagyok. A népemmel együtt haltam meg.",              # 35
    "Mink elnéz.",                                                  # 36
    "Ez... Ez nem igaz! Élsz! Most!",
    # 37
    "Megragadom Mink karját, meglepve saját érzelmeim erejétől.",   # 38
    "Mink lenéz rám, alig észrevehető homlokráncolással.",           # 39
    "Nézd, megérinthetünk egymást. Lélegzel. Mi több bizonyíték kell, hogy élsz?",
    # 40
    "......",                                                       # 41
    "Mink gyengéden elhúzza a karját.",                             # 42
    "Nem válaszol. Nem is kell.",                                    # 43
    "Tudom, hogy Mink akarata acélkemény, hogy semmi, amit mondok, nem hatol át rajta.",
    # 44
    "Lassan hátat fordít, majd a válla fölött visszanéz.",          # 45
    "...Sajnálom, hogy belerántottalak ebbe.",                      # 46
    "...!",                                                         # 47
    "Ezzel Mink elindul.",                                          # 48
    "És nem tudok szólni...",                                       # 49
    "...Csak állok és nézem, ahogy átmegy azon az ajtón.",          # 50
    "A fahéj visszatérő illata csiklandozza az orrom.",              # 51
    "...!",                                                         # 52
    "Hirtelen a fejfájásom ereje megduplázódik, mintha büntetne, amiért hagytam Minket elmenni.",
    # 53
    "...Nem tudtam megállítani. Soha nem volt meg az az erőm.",      # 54
    "De most... most...",                                           # 55
    "...Ngh.",                                                      # 56
    "Térdre esek, összetörve a megbánás hullámától.",               # 57
    "Meg kellett volna próbálnom megállítani bármi áron?",          # 58
    "Használnom kellett volna a hangom erejét?",                    # 59
    "Még ha nem is ezt akarta?",                                    # 60
    "Arra kényszeríteni, hogy éljen a célja elérése nélkül, vagy hagyni, hogy elérje és meghaljon...",
    # 61
    "Melyik volt a helyes választás?",                               # 62
    "Melyik tenné boldoggá?",                                        # 63
    "Honnan kellene tudnom?",                                        # 64
    "...Nem.",                                                       # 65
    "Még ha meg is tudtam volna állítani, talált volna más utat.",   # 66
    "Mink akarata ennyire erős...",                                  # 67
    "...és nincs más út, amit választhatna.",                        # 68
    "De pont ezért nekem is választanom kell egy utat—egy jövőt—és meg kell ragadnom a két kezemmel.",
    # 69
    "......",                                                       # 70
    "Felkelek, és a motorhoz lépek, hátam az ajtónak, amin Mink eltűnt.",
    # 71
    "Többé nem nézek hátra.",                                       # 72
])

# ────────────────────────────── dm3690 (20 entries) ──────────────────────────────

ts("dm3690", [
    "......",                                                       # 0
    "Vártalak.",                                                    # 1
    "...Be kell valljam, lenyűgöz, hogy sikerült megtörnöd a dalt és idáig eljutnod.",
    # 2
    "Ahogy most megtapasztaltad, ez a dal a hallgatót legtraumatikusabb emlékei újraélésére készteti. Nagyban felerősítve, természetesen.",
    # 3
    "A legtöbb ember visszafordíthatatlan agykárosodást szenved, de te sértetlenül megúsztad. Nem vártam volna kevesebbet a kiválasztottaktól.",
    # 4
    "...Ő törte meg a dalt, nem én.",                               # 5
    "Aoba? Most, hogy említed, biztos vagy benne, hogy rendben van nélküle?",
    # 6
    "Téged akarlak. Semmi köze ehhez.",                             # 7
    "Fantasztikus. Szóval elküldted biztonságba.",                   # 8
    "Nem gondoltam volna, hogy vagy olyan típus, aki kötődéseket alakít ki... Különleges lehet.",
    # 9
    "Ki mondta, hogy <I>biztonságban</I> van? Felejtsd el.",        # 10
    "Elegem van a szarságaidból. Erre a pillanatra vágytam. ...Most meghalsz.",
    # 11
    "Ne kapkodjunk. Elárulok egy kis titkot. Sejtettem, hogy lehet, idáig jutsz, szóval tettem némi előkészületet.",
    # 12
    "Meg akarsz ölni. Csodálatos. A sorsom Isten kezében van.",     # 13
    "De nem akarjuk, hogy a vége <I>unalmas</I> legyen, ugye?",      # 14
    "......",                                                       # 15
    "Nem voltam biztos benne, hogy szükség lesz rá... de mindenesetre, azt gondoltam, szórakoztató lehet egy kis kihívást adni. Semmi különös, ígérem.",
    # 16
    "Nem használok fegyvert. Nem állok ellen. De ó, küzdeni fogsz. Nos... ez az ajándékom számodra.",
    # 17
    "Nem fogsz meghalni. Nem halhatsz meg. Bármi történjék, élj.",   # 18
    "...!",                                                         # 19
])

# ────────────────────────────── dm3700_vs (95 entries) ──────────────────────────────

ts("dm3700_vs", [
    "...Ngh!",                                                      # 0
    "Görcsösen kapaszkodok a kormányba, ahogy a motor lefelé száguld a lépcsőn.",
    # 1
    "Mink biztos már megtalálta Toue-t, de igyekszem kiverni a gondolatot a fejemből és a motoron maradásra koncentrálni.",
    # 2
    "A motor lelassul, ahogy egy pihenőhöz ér. Ez itt az emelet, ahol Mink emberei harcoltak a zsarukkal. Biztos lejjebb mentek.",
    # 3
    "!",                                                           # 4
    "Vigyázz!",                                                    # 5
    "Valami elsuhan a fejem mellett.",                             # 6
    "Megfordulok, hogy megnézzem. A fal <i>megolvadt</i>, ahol eltalálta.",
    # 7
    "Mi a fasz?!",                                                  # 8
    "Megfordulva látok egy kutyát félúton a lépcsőn. A szája tágra nyílik, mintha ásítana.",
    # 9
    "Várj! Ez túl széles!",                                        # 10
    "A kutya tátott szájából egy keskeny cső nyúlik ki.",           # 11
    "...Ó, <I>francba.</I>",                                       # 12
    "A motor újra felgyorsul, épphogy kikerülve a második lövést.", # 13
    "Mi a fene az?",                                               # 14
    "Egy egyedi biztonsági Allmate. Nem kapható a piacon.",         # 15
    "Egy Allmate?!",                                                # 16
    "Valami ismerős cseng ebben. Átkutatom az emlékeimet.",         # 17
    "Nem volt egy beszélgetésem valami ilyesmiről?",                # 18
    "...Igaz! Ren!",                                               # 19
    "Az a program, amit Mink kényszerített rám, hogy telepítsem. Azt mondta, elpusztítja a torony biztonsági Allmate-jait.",
    # 20
    "Erre gondolhatott!",                                          # 21
    "Ez azt jelenti, hogy megállíthatom őket, ha használom azt a programot?",
    # 22
    "De ha megteszem, mi történhet Ren-nel?",                      # 23
    "Használd azt a szőrgombóc.",                                  # 24
    "De...",                                                        # 25
    "Nincs idő. Ez a torony hemzseg azoktól a dolgoktól.",          # 26
    "Felnézve még több kutyát látok közeledni fentről.",             # 27
    "......",                                                       # 28
    "Az együttérzésed helytelen. Allmate-ok vagyunk. Azért létezünk, hogy a partnereinket szolgáljuk.",
    # 29
    "Nem vagyunk élők, de az emberek igen. Ha meghalsz, a kis kék barátod elveszti a célját.",
    # 30
    "...Ngh, rendben.",                                             # 31
    "Nincs választásom. Kiveszem Ren-t a táskámból és bekapcsolom.", # 32
    "Aoba.",                                                        # 33
    "Ren... sajnálom.",                                             # 34
    "Használni fogjuk a programot?",                                # 35
    "...Sajnálom.",                                                 # 36
    "Nem kell bocsánatot kérned. Ez a kötelességem. Kérlek, csatlakoztass a torony hálózati portjához.",
    # 37
    "Ugh...",                                                       # 38
    "Elviszlek oda. Kapaszkodj.",                                   # 39
    "A motor elindul, mielőtt még megfoghatnám a kormányt.",        # 40
    "Lefelé visz a lépcsőn, egy folyosóra, és megáll pár méterrel arrébb.",
    # 41
    "Az a falpanel alatt van.",                                     # 42
    "Értem.",                                                       # 43
    "Leszállok a motorról és kinyitom a falpanelt.",                # 44
    "Széthúzom Ren szőrét, hogy felfedjem a portokat a hasán, majd előhúzok egy kábelt a panelből...",
    # 45
    "...Ngh.",                                                      # 46
    "...és csatlakoztatom Ren-hez.",                                # 47
    "......",                                                       # 48
    "Ren teste egyszer, kétszer megrándul, majd megmerevedik.",     # 49
    "...Működött?",                                                  # 50
    "A vállam fölött hátranézek. Több kutya Allmate követett minket a folyosóra.",
    # 51
    "Még mindig jönnek, a szájuk tárva-nyitva, hogy felfedjék a fegyverek csöveit.",
    # 52
    "Mi történt? Sikertelen...?",                                   # 53
    "...Ngh!",                                                      # 54
    "Akkor ez azt jelenti, hogy Ren...",                            # 55
    "Küzdök, hogy ne sikítsak.",                                    # 56
    "Francba!",                                                     # 57
    "Most már csak az marad, hogy fussunk és imádkozzunk.",         # 58
    "A kutyák szája felizzik...",                                   # 59
    "...aztán a fény eltűnik.",                                     # 60
    "Egyszerre az összes kutya összeesik, mintha kivágták volna alóluk a lábukat.",
    # 61
    "...Megálltak.",                                                # 62
    "Úgy tűnik.",                                                   # 63
    "...Ren.",                                                      # 64
    "Felemelem Ren testét és az arcomhoz érintek.",                 # 65
    "...Megjavítalak. Esküszöm.",                                   # 66
    "Gyengéden visszateszem a táskámba, és visszaszállok a motorra.", # 67
    "Induljunk.",                                                   # 68
    "Igen.",                                                        # 69
    "A motor újra elindul lefelé a lépcsőn.",                       # 70
    "Bármi történjék, ki kell jutnom ebből a toronyból.",            # 71
    "Renért. Bármi áron!",                                          # 72
    "Ahahahahahaha! Hahaha! Hahahahahahaha!",                       # 73
    "!",                                                           # 74
    "Hahahahahahahaha... Hmmmm...?",                                # 75
    "A motor csikorogva megáll.",                                   # 76
    "Az a személy a folyosó végén...",                               # 77
    "Akushima?!",                                                   # 78
    "Akushima visszanéz a válla fölött rám.",                       # 79
    "Ó, hé! TE vagy az! Gyere meghalniiiiiii?!",                    # 80
    "Kísérteties vigyor terül szét Akushima arcán.",                 # 81
    "Azt hittem, a Scratch tagjai kiütötték...",                    # 82
    "Valami nagyon nincs rendben itt.",                              # 83
    "A szemei nem fókuszálnak semmire. Mintha egyenesen rajtam keresztül nézne.",
    # 84
    "Várj. Őt is irányítják?",                                      # 85
    "Mink emberei állnak Akushima túloldalán.",                     # 86
    "Biztosan őket üldözte, ahogy menekültek a toronyból.",         # 87
    "Huh?! Mit csináltok ti itt?",                                  # 88
    "Mi történt Minkkel?",                                          # 89
    "Megöllek titeket MINDEEEEEEGYIKŐTÖKET!!!",                     # 90
    "Hűha!",                                                        # 91
    "Francba!",                                                     # 92
    "Akushima megafon-szerű cuccából kisugárzó sugár darabokat tép ki a falból, porral és füsttel töltve meg a levegőt.",
    # 93
    "Ó, a francba...",                                              # 94
])


with open(OUTPATH, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("Done. All Mink route scenes (dm3650–dm3700_vs) translated.")
