import json

with open('translations_for_hungarian.json', encoding='utf-8') as f:
    data = json.load(f)
scenes = data['scenes']

def ts(sid, texts):
    entries = scenes[sid]
    assert len(entries) == len(texts), f"{sid}: expected {len(entries)} texts, got {len(texts)}"
    for i, entry in enumerate(entries):
        if isinstance(entry, str):
            entries[i] = texts[i]
        elif isinstance(entry, dict):
            entry['text_translation'] = texts[i]

# dm3360: Inside Toue's experiment chamber. Horrifying revelations about the experiments on children.
ts('dm3360', [
    "......",
    "Mink ott áll, elzárva az utamat.",
    "A szívem a gyomromba süllyed.",
    "Hiába. Mink végig tudta.",
    "Pontosan tudta, mire gondolok és mit fogok tenni.",
    "...Nem győzhetek.",
    "...Még csak harcolni sem tudok.",
    "Mink a megszokott tempójában odasétál hozzám, és megragad a hajánál fogva.",
    "Ng...!",
    "A fájdalom nyögést szorít ki az ajkamon.",
    "Felrántja a fejem, hogy a szemébe kelljen néznem.",
    "A tekintete kemény, mint az acél.",
    "Idióta. Lehetnél kiszámíthatóbb is?",
    "Mink újra megrántja a hajam, közelebb húzva az arcom. Jéghideg pillantása a lelkembe hasít.",
    "Soha nem foglak elengedni.",
    "...Ng!",
    "...Mi volt ez?\r\nMintha áramütés futott volna át a testemen.",
    "Nem volt félelem. Nem volt hideg. Valami más volt...",
    "Valami, ami sokkal <i>mélyebbről</i> jött.",
    "Azt hiszem, meg kell tanítanom leckére.",
    "Elengedi a hajam, és helyette a karomat ragadja meg.",
    "Érzem, ahogy az egész testem elzsibbad.",
])

# dm3360sl: Choice - how Aoba reacts to the horror.
ts('dm3360sl', [
    "",
    "Nem tudom, mit tegyek.",
    "",
    "Még mindig próbálok harcolni.",
])

# dm3361: Choice branch A - Aoba comforts Noiz.
ts('dm3361', [
    "Az agyam azt üvölti, <i>menekülj,</i> de a testem nem mozdul.",
    "Mink mérge mélyen bennem van, tompítva a gondolataimat és az érzékeimet.",
    "......",
    "Csak remegő leheletek szöknek meg az ajkaim közül.",
])

# dm3362: Choice branch B - Aoba focuses on the mission.
ts('dm3362', [
    "Engedj el! Ne! Engedj el!",
    "De bármilyen hangosan kiabálok is, a hangom csak visszhangzik a sötét sikátor falairól.",
])

# dm3370: Single line.
ts('dm3370', [
    "Mink visszavonszol a Glitterbe, a szorítása majdnem elég erős ahhoz, hogy kifordítsa a karom a helyéről.",
])

# dm3380: Aoba confronts Toue about the experiments. Angry dialogue.
ts('dm3380', [
    "...Ng!",
    "Ahogy beérünk, Mink a földre hajít.",
    "Uh, há...!",
    "A hátam fogja fel az ütés teljes erejét, kipréselve a levegőt a tüdőmből.",
    "Aztán valami a jobb arcomon robban. Összegömbölyödök, köhögve.",
    "Há...!",
    "...Ng!",
    "Uh!",
    "Uhh...",
    "Az ötödik vagy hatodik ütés után a szoba imbolyogni kezd.",
    "A szám tele van vérrel. Csak a vas ízét érzem.",
    "Há...!",
    "Egy rúgás a gyomromba fulladozva hagy.",
    "Unh...",
    "Au... Há... Uh, há...",
    "A csizmája nehéz orra újra a gyomromba fúródik. Ezúttal a fájdalomtól egy pillanatra elájulok.",
    "Alig kapok levegőt, de a hányinger és a köhögés még rosszabbá teszi. A szemem megtelik könnyel.",
    "Há... Uh...",
    "Félek, hogy ez örökké tart, de hirtelen a fájdalom kezd alábbhagyni.",
    "A gondolataim is kezdenek homályossá válni, mintha álomba merülnék.",
    "Tudod... olyan sokkal könnyebb lenne, ha csak elájulnék...",
    "Ahogy ez a gondolat lustán átúszik az agyamon—",
    "!",
    "Ébredj fel, a francba.",
])

# dm3390: Noiz confronts his past. Face-to-face with his abusers. Emotional climax.
ts('dm3390', [
    "Egy súly nehezedik a csípőmre. Ugyanabban a pillanatban valami a torkom köré zárul.",
    "...?!",
    "Visszarázódom a valóságba. Mink rajtam ül, két kézzel fojtogat.",
    "...Gh, ah...!",
    "Nézz rám.",
    "Mink morgással parancsol, miközben a hüvelykujját a légcsövembe nyomja.",
    "Ösztönös rettegés markolja a szívem. Kifojtogatja belőlem az életet, mégis az arca tökéletesen nyugodt.",
    "Bármikor megölhet egy pillanatnyi habozás nélkül. Megölni <I>semmit</I> sem jelentene neki.",
    "És ez az, nem a szavai, ami igazán megrémít.",
    "...Ah...!",
    "Ahogy küzdök, hogy kitörjek a szorításából, Mink az ajkát a fülemhez érinti.",
    "Találd meg, mi alszik a szenvedésed mélyén. Találd meg, és tárd fel valódi alakját.",
    "Mi...t...",
    "Mink ajka a fülemhez ér, minden szavával lassan mozogva.",
    "A hangja lehalkul, amíg alig több egy leheletnél.",
    "Mélyen legbelül te is tudod. Tudod, mennyivel könnyebb megadni magad, behódolni, belesüllyedni a sárba.",
    "Megadni magam... hagyni, hogy uralkodjon rajtam... könnyebb?",
    "Talán... igaza van.",
    "Olyan sokkal könnyebb lenne csak elismerni a vereséget. Elfelejteni, mit akarok, abbahagyni az ellenállást, elfogadni bármit, amit mond.",
    "Ha ezt teszem, tudom...",
    "...Élvezni fogom a szenvedésem.",
    "Az ellenszegülés csak fájdalmat hozott nekem.",
    "Talán... fel kéne már adnom.",
    "A veszélyes gondolat átvillan az agyamon.",
    "Olyan émelyítően édes kísértés.",
    "Tudom a vad fiatalságomból, milyen kényelmes lehet csak belesüllyedni a romlottságba.",
    "És mennyire fájhat ellene küzdeni.",
    "Pont ezért próbáltam olyan nagyon elkerülni a kísértést.",
    "Hogy csendes, normális életet éljek...",
    "De most, a testem és elmém összetörve, nem tudom kiverni a gondolatot a fejemből.",
    "Talán ezt próbálja Mink előhívni belőlem.",
    "Azt a részem, amely elismeri a vereséget, megadja magát, és pontosan azt teszi, amit mond...",
    "Dobd el a szánalmas büszkeséged. Nem győzhetsz le. Soha nem fogsz. Az enyém vagy.",
    "......",
    "...Talán eleget tettem.",
    "Nem győzhetem le Minket. Soha nem fogom.",
    "Szóval miért ne ismerném el a vereséget?",
    "Talán hagynom kéne, hogy megtörténjen...",
    "...Ah!",
    "Mintha egy kapcsoló billenne az agyamban. Egy magas, halk zihálás szökik ki a számon.",
    "......",
    "Mink szorítása a nyakamon meglazul. Néhány másodpercig a szemembe bámul, mielőtt az arcát a nyakamhoz közelíti.",
    "Hallok valami szaglászásnak hangzót, mielőtt újra felemeli a fejét.",
    "Egy halvány mosoly nyoma van az ajkán... Legalábbis nekem úgy tűnik.",
    "Jó, pontosan így. Csak engem láss.",
    "...Ng.",
    "Bár a szavai majdnem édesnek hangzanak, egyáltalán nem azok.",
    "Ezek a győzelem kinyilvánításai, a teljes, feltétel nélküli behódolás követelései.",
    "De mostanra már a vereség érzése is elhalványult. Már csak a libabőr borzongása maradt, ahogy Mink parancsa átmos rajtam.",
    "Könnyebb csak elfogadni.",
    "Ah...!",
])

# dm3400: Rhyme battle with Toue's ultimate weapon. Epic fight.
ts('dm3400', [
    "Mink egyik kezét a nyakamon tartja, míg a másikkal az alsótestem környékén tapogat.",
    "Hajlítsd be a térded.",
    "Felemelem a lábaim, ahogy mondta, megkönnyítve neki, hogy levegye a ruháim. Letépi a nadrágom és az alsóneműm.",
    "Ha azt mondanám, nem érzek megalázottságot... hazudnék.",
    "De az <i>izgalom</i> sokkal nagyobb.",
    "Mink a bejáratomat tapogatja, ami még mindig sajgó a tegnapi kegyetlen támadásától, és a csípőm megvonaglik.",
    "A kezét az egyik combom alá helyezi, és felemeli.",
    "...!",
    "A szívem még hevesebben kezd dobogni.",
    "Már a levegő érintésétől is csíp. Kíváncsi vagyok, milyen érzés lesz, amikor újra erőlteti magát belém...\r\n",
    "Persze, nem igazán kell találgatnom.",
    "És mégis, még csak meg sem próbálok elmenekülni.",
    "Sőt... tulajdonképpen várom. Ezúttal megtudom, mi rejlik a gyötrelem mögött.",
    "Belezuhanok a romlottság mélyére, és hagyom, hogy elragadjon a gyönyör.",
    "Túl késő visszafordulni.",
    "Uuh, nmm... Ng, jaj, ah, ahhh...!",
    "Gyötrelem égeti a testem, ahogy Mink belém hatol, széttépve engem.",
    "A torkom kidudorodik a nyakam körüli kéz alatt, miközben a körmeim a padlót kaparják.",
    "Jaj, ahh... Há, uh, ahh...!",
    "A fájdalom a fülemben cseng, az agyamba hasít. Tépő, vad; <I>érzem</I> a vér ízét, pedig minden a lábaim között történik.",
    "És még mindig egyre mélyebbre hatol, mintha helyet faragna magának, csak neki, egyedül neki.",
    "Uuh, uuh.. Ahh... Uuh...",
    "Annyira fáj, hogy még a fogaim is vacognak.",
    "De ugyanakkor van egy másik érzés is, ami elsöpörni fenyeget.",
    "És az az érzés... egy olyan intenzív gyönyör, ami megrémít.",
    "Hngh... Uuh, guh... Ah, gah...!",
    "Mink egyik kezével megragadja a csípőm, és elkezd előre-hátra rázni.",
    "Hadd halljam, ahogy sikítasz.",
    "Szorosabbra fogja a nyakam.",
    "Egh, ahh, haa... Gahh... Ahh...",
    "Ismét levegőért küzdök, de nem enged. Még erősebben lökődik.",
    "Sikítani akarok, de nem kapok levegőt. Az orrom ég, a könnyek folynak az arcomon, ahogy küzdök, hogy nyögéseket és jajgatásokat préseljek ki magamból.",
    "Uh... Haah...!",
    "Fáj?",
    "Mink hangja olyan közelinek, mégis olyan távolinak hangzik. Alig értem a szavakat.",
    "A gondolataim egyre homályosabbak, ahogy küzdök, a testem zsibbad, a fájdalom olvad.",
    "És ebben az állapotban, ahogy Mink dönget belém, egy furcsa, szédítő gyönyört kezdek érezni.",
    "Mi ez...",
    "Annyira fáj, de olyan jó érzés...",
    "Haa... Ah... Ah...!",
    "Felkiáltok, öröm a hangomban.",
    "Még csak hozzá sem ért <I>ott,</I> de máris teljesen merev vagyok és csorgok.",
    "De a közepén a tudatom el kezd lobogni.",
    "A szemhéjam elnehezedik, és az érzéseim—még a levegőhiány is—halványulni kezdenek.",
    "Ugyanez történt tegnap is.",
    "Megfojtott, és minden kezdett elhalványulni...",
    "Ma ez már túl sok... Nem bírom tovább...",
    "De közvetlenül mielőtt elveszíteném a tudatom, Mink újra meglazítja a szorítását a nyakamon.",
    "Há, uuh, gahh! Ah, gah, há...!",
    "Azonnal köhögni kezdek. A könnyek beborítják az arcom, de Mink nem enged.",
    "U-Uh... Ng, há, ah, gahh, ah, aaaah...",
    "Valami történik velem. Nem tudom, mi.",
    "Csak annyit tehetek, hogy átadom magam a mélyről jövő eksztázisnak.",
    "Egy idő után kezdem úgy érezni, mintha megint elszállnék.",
    "Még gondolkodni sem tudok... Olyan furcsa az egész...",
    "...És akkor a sötétség elnyel.",
])

# dm3410: After the battle. Noiz is freed from his past. Aoba is there.
ts('dm3410', [
    "......",
    "...Hah.",
    "Haha, ah, haah... Ahaha!",
    "...?!",
    "...Hé.",
    "Mi a baj? Itt vagyok, ahogy akartad... Nmm, ahh...",
    "......",
    "Legyőzted, behódolásra kényszerítetted, és most ugyanezt akarod tenni velem is... <I>Aoba</I> minden részét akarod irányítani. Igaz? ...Haha.",
    "Nem hibáztatlak. De sajnálom, ezt ki kell hagynom... Eszem ágában sincs behódolni neked.",
    "Tudod, a Scrap az <I>én</I> erőm. Szóval... ha tényleg ki akarsz próbálni, ne zavartass. De remélem, felkészültél...",
    "Porrá zúzom az agyad...",
    "...Fogd be a szád...",
    "Haha, ahaha, ngh, ahh! Bssz meg erősebben... Erősebben!",
    "Ahahaha, ahh, nmm, ahh... Gyerünk! Nézzük, át tudsz-e döfni! Gyerünk, te kis ribanc!",
    "...Ng.",
    "Ahahaha, haha, erősebben! Olyan erősen, hogy <I>megöljön!</I>",
    "Ahahahaha...",
    "Ahahahahahahahahaha!",
])

# dm3420: The facility is collapsing. They need to escape.
ts('dm3420', [
    "......",
    "......",
    "Én...",
    "Mi történt velem...?",
    "......",
    "...Ah...",
    "Ahogy magamhoz térek, Mink lenéz rám. Kicsit kifulladtnak tűnik.",
    "A testem nehéz, mintha épp elélvezésen estem volna túl, bár nem emlékszem magára az eseményre.",
    "És ráadásul... iszonyatosan fáj a fejem.\r\nBe kell vennem a gyógyszereim...",
    "...Hm?",
    "Mink összehúzza a szemét. Érzek valami érzelmet felvillanni a mélyükben.",
    "De hogy mi az... nem tudom megmondani.",
    "Ng... Ah!",
    "Mink kihúzódik belőlem és feláll.",
    "Én is megpróbálok felkelni... de nem megy.",
    "Egy izmom sem mozdul. Alig tudok gondolkodni is.",
    "Mink úgyis itt hagy. Szóval mit számít... Csak fekszem itt... és pihenek egy kicsit...",
    "Csak egy kicsit...",
    "...És így, újra a sötétségbe süllyedek.",
])

# dm3430lv: Escape sequence - fighting through enemies as the facility crumbles.
ts('dm3430lv', [
    "......",
    "Amikor kinyitom a szemem, egy párnát érzek a fejem alatt.",
    "...Mikor mentem vissza a szobámba?",
    "Próbálok emlékezni, de a gondolataim lassúak, mintha a fejem sárral lenne tele.",
    "...Aztán zajt hallok.",
    "Valaki az ablaknál?",
    "Elfordítom a fejem, hogy megnézzem.",
    "Mink ül a kanapén az ablak mellett, kifelé néz.",
    "...Még félig alszom. Biztos csak képzelődöm.",
    "Valamiért... <K>úgy tűnik, mintha Mink imádkozna.",
    "Nem mintha összetenné a kezét vagy becsukná a szemét, vagy ilyesmi...",
    "Csak... valami a fényben, talán... ahogy megvilágítja az arcát.",
    "Időnként egyet szippant a pipájából. A szeme soha nem hagyja el az ablakot.",
    "Nincs meg a szokásos áthatolhatatlan aurája... Tényleg úgy néz ki, mintha imádkozna.",
    "De egyszerűen nem tudok Minkre jámbor emberként gondolni.",
    "Még ha imádkozna is... kihez imádkozna?",
    "Hisz Istenben? Tart-e bármit szentnek?",
    "Ez egyszerűen... túl távol áll attól a Minktől, akit ismerek...",
    "De ahogy rágódom ezen a gondolaton, rájövök valamire.",
    "Ahogy Mink üldöz, bárhova is futok... Ahogy soha nem enged, soha nem ad kiutat, amíg meg nem szerezte, amit akar...\r\n<P>\r\nTalán így bánik mindennel az életben.",
    "Könyörtelenül üldözi a céljait, minden mást kizárva.",
    "Mi hajthatja erre?",
    "...Érzem, hogy újra elfáradok. Becsukom a szemem, nem küzdök ellene.",
    "A sötétségben hallom, ahogy Mink feláll.",
    "A nehéz léptei elhaladnak az ágyam mellett.",
    "...Nem. Megállt mellettem. A fahéj gyengéd illata lengi be a levegőt.",
    "Ismerős illattá vált. Nem csoda. Valószínűleg már rám is ragadt.",
    "Kellemes illat...",
    "Furcsa módon megnyugodva, álomba szenderülök.",
])

# dm3440: They make it out. Collapse outside. Safe.
ts('dm3440', [
    "Másnap nehezen ébredek fel. Ahogy kinyitom a szemem, azonnal fájdalomtól összerándulok.",
    "Ah...",
    "A fejem, az arcom és a gyomrom is fáj. A karjaim és lábaim zsibbadtak és nehezek.",
    "Uh... Au...",
    "Ahogy próbálok felkelni, észreveszem Mink madarát, ami az ágyam fejtámláján ül.",
    "Huh...? Reggelt...",
    "Meglep a hangom. Rekedt és érdes. Csak mert most ébredtem? Vagy...",
    "Visszafojtok egy hullámnyi szégyent.",
    "A madár csak néz rám, a kis fejét oldalra billentve.",
    "Várok egy pillanatot, de úgy tűnik, nincs kedve beszélgetni.",
    "Kikelek az ágyból, és beveszek néhányat a megmaradt piruláimból.",
    "Aztán felöltözöm, felveszem Rent, és bekapcsolom.",
    "Reggelt, Ren.",
    "Reggelt, Aoba. Hogy vagy?",
    "...Haha.",
    "Amikor kinyitom az ajtót, hogy elhagyjam a szobát, a madár elrepül mellettem a folyosóra.",
    "...Miért is volt ott?",
    "Lehet, hogy a madár miatt... de valamiért Mink jelenléte még mindig nehezen ül a szobában.",
    "Elhagyom a szobát, és a folyosón megyek tovább.",
    "Kell egy fürdő...",
])

with open('translations_for_hungarian.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
