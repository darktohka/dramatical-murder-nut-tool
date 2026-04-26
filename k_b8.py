import json

JSON_PATH = '/home/user/DRAMAtical Murder/nut-tool/translations_for_hungarian.json'

with open(JSON_PATH, 'r', encoding='utf-8') as f:
    data = json.load(f)

scenes = data['scenes']

def ts(sid, texts):
    entries = scenes[sid]
    assert len(texts) == len(entries), f'{sid}: expected {len(entries)} texts, got {len(texts)}'
    for i, t in enumerate(texts):
        entries[i]['text_translation'] = t

ts('dm2451', [
    '\u3000A vilag<WAIT time=1000> amit<WAIT time=1000> akarok',
    '\u3000A<?>', 'm<?>', 'i<?>', ' <?>', 't<?>', ' a<?>', 'k<?>', 'a<?>', ' a<?>', 'm<?>', 'i<?>',
    't\r\na\r\n k\r\ni\r\nv\r\na\r\nn\r\nt\r\nok\r\n\r\n',
    '...A vilag... amit igazan... akarok... az...',
])

ts('dm2452ed', [
    '...!', '......',
    'A levegot ver buze fojtogatja.',
    'Ha megmozdulok, a padlot borito vertocsaban hallom a cuppogast.',
    'Nem vagyok biztos benne, de ugy erzem, meg mindig Noiz elmejeben vagyok.',
    'Abban a kis, ures szobaban, ahol Noiz a foldhoz volt lancolva...',
    'Most en is ott vagyok lancra verve mellette.',
    'Aoba...',
    'Noiz szorosabbra fonja a karjat korulottem, az arcot a mellkasomba temeti.',
    'Ah... Agh... Ez faj...!',
    'Mindenhol, ahol Noiz hozzam er, felhasad a borom.',
    'Az erintese felszakítja a boromet, es friss ver omlik belole.',
    'A sebek sosem zarodnak be. A fajdalom sosem mulik el, es a verzes sem all meg.',
    'Es ez nem csak velem tortenik meg.<k> \r\nUgyanez tortenik, amikor en erek hozza.',
    'Mivel Noiz sosem erzett meg fajdalmat, a kin neki sokkal rosszabb lehet.',
    'Probalok nem hozzaerni... de Noiz szandekosan megfogja a kezem, a testehez szorítja, es ujabb sebeket nyit.',
    'Atmosolyog a fajdalmon, es azt mondja:', '...Faj.',
    'Nagyon faj... de ez a fajdalom. Az erzes, amit sosem ismertem...',
    '...Nem.<k>\r\nEz nem a valodi fajdalom.',
    'Ez csak a fejedben van. Te teremtetted ezt a vilagot, hogy tukrozze a vagyaidat.',
    'Ez nem valosagos.', '...De ezt nem mondhatom el neki.',
    'Mert en... szinten foglya vagyok ennek a vilagnak.',
    'A menekules tobbe nem lehetseges.',
    'Faj... Faj. Faj... Aoba... Haha!', 'Ngh...!',
    'Noiz felemelkedik, es megcsokol.',
    'Ajkaink szetrepednek, es ver omlik beloluk. Nyelveink osszesebzve fonodnak ossze.',
    'Olelkezunk, sebeket ejtve egymason, egyre melyebbre sullyedve a vertocsaban.',
    'Minden fajdalomloket egyszerre buntetes es bizonyitekok, bizonyitekok arra, hogy elunk.',
    'Kezdetben probaltam teljesen elfogadni Noizt. Mostanra a testem roncsokban hever.',
    'Egyikunk sem tud mar megmozdulni...<k>\r\nCsak tartjuk egymast... orokke.',
    'Heh, heheh, hahaha, haha...!',
    'Noiz nevet, es rongyos nyelvel felszurcsoli a veremet.',
    '...Ugh! ...Noiz...',
    'Mindig egyedul voltam... de mostantol mindig egyutt leszunk. Velem leszel.',
    'Csak igy akarok maradni. Amig megvan ez a fajdalom, es te...',
    'Boldog vagyok.', 'Haha, haha...', '......',
])

ts('dm2470scr', [
    '......', 'Noiz...', 'Maganyos, ha nem erzol semmit.',
    'Nem tudom, mit ereznek masok. Nem tudom, hogyan kapcsolodjak hozzajuk.',
    'Olyan maganyos voltam, hogy fajt.',
    'De senki sem ertette meg. Meg a szuleim is eloskodokent kezeltek.',
    'Biztos vagyok benne, hogy azt kivantak, barcsak doglenek mar meg. De epp ezert elszantam magam, hogy elek.',
    'Tul fogok elni, meg ha teljesen egyedul is kell lennem.',
    'Az elso lepes az volt, hogy megszabaduljak masokra utaltsagtol. Elsajatitottam a tuleleshez szukseges kepessegeket. Megtanultam egyedul boldogulni.',
    'Senkit sem erdekel, ha meghalok. Senki sem kot guzsba. Ez a legjobb eletmod.',
    '...Tevedsz.', 'Te is tudod.', '......',
    'Nezd, torodok veled. Ezert aggodok, ezert kotozom a sebeidet, ha megersulsz, es ezert lennek szomoru, ha meghalnal.',
    'Plusz, meg mindig akarod azt a visszavagot, igaz? Kell hozzad, hogy az megtortenjen. Ezert maradtal ilyen sokaig velem. Igazabol...',
    'Miert <I>vagy</I> ennyire odaig a Rhyme-ert? Azt hittem, nem erdekelnek az emberek.',
    '......',
    '...A Rhyme-ban a serulest az elmedben erzed, nem a testedben. Igy meg valaki, mint en is kepes erezni a fajdalmat, vagyis.',
    'Sosem ismertem a fajdalmat... de amikor serulest szenvedtem a Rhyme-ban, ugy ereztem, vegre ertem.',
    'Csak azokban a pillanatokban ereztem igazan, hogy elek. Mintha nem lennek valami szornyeteg, valami selejt.',
    'Bar fajt, sosem feltem a serulestol a Rhyme-ban.',
    'Jo voltam benne. Eros voltam meg a fajdalom ellenere is, es ez megerosítette azt a gondolatot, hogy nem kell senki mas a tuleleshez.',
    'De aztan legyoztel. Ujra akarok kuzdeni ellened, es gyozni.',
    'Te vagy az ember, aki betolakodott a maganyomba.',
    '...Ellentmondasz magadnak. Lehet, hogy egyedul is meg tudsz elni, igaz. De...',
    'De igazabol <I>akarsz</I> kapcsolodni mas emberekhez. Ezert szentelted magad a Rhyme-nak.',
    'A Rhyme volt az egyetlen hely, ahol megoszthattal dolgokat masokkal, igaz? A fajdalom csak egy volt ezek kozul. A Rhyme-on keresztul talaltalak meg, kuzdottem ellened, es gyoztelek le.',
    'Szoval nem annak a bizonyiteka, hogy mennyire vagysz a kapcsolodasra, hogy visszavagot akarsz tolem, az embertol, aki betolakodott a maganyodba?',
    'Ez--',
    'Nos, megadom a visszavagot. De nem csak a Rhyme-ban. A valo vilagban is.',
    'Nem vagy tobb egyedul, es nem is kell annak lenned. Nem <i>hagyom</i>, hogy az legyel. Es ha tudni akarod, milyen a fajdalom, megtanitalak ra.',
    'Es ezert foglak elpusztitani.',
    'El fogom pusztitani a vilagot, amibe bujsz... a vilagot, ami fogva tart.',
])

ts('dm2480', [
    '...!',
    'Amikor magamhoz terrek, arccal a foldon fekszem.',
    'Azonnal Noizt keresem.', '...Ott.',
    'O is a foldon fekszik, pont mint en.',
    'Noiz! ...Ngh!',
    'Probalok felallni, de fajdalom hasit a testembe.',
    'Kulonosen a fejem.<?>', ' Meg a szemem kinyitasa is faj.',
    '<center> \u3000\u3000\u3000\u3000 VEGE \u3000\u3000\u3000\u3000</center>',
    '...Egy hang nevet.', 'Ki...',
    'Nem. Tudom a valaszt.\r\nAz <I>o...</I>',
    '...A francba.',
    'Eloszor is el kell jutnom Noizhoz...',
    'Odakuszom hozza, nem torodve a hanggal es a fejfajassal.',
    '...Noiz.', '......',
    'Lassan kinyilnak a szemei. Ram nez.',
    'Fokozatosan visszater a feny a tekintetebe.',
    'En... Mi tortent...?', '...Hala istennek.', 'Valahogy sikerult...',
    '<center> \u3000\u3000\u3000\u3000 A VEGE \u3000\u3000\u3000\u3000</center>',
    '...A hangja tisztabb, mint valaha.',
    'Luktet a fejem. Remeg a kezem.', 'Nem kapok levegot.', 'A vilag elsotetul.',
    'He...',
    '<center> \u3000\u3000\u3000\u3000 ENGEDJ BE \u3000\u3000\u3000\u3000</center>',
    '<center> \u3000\u3000\u3000\u3000 TUDHATTAD VOLNA \u3000\u3000\u3000\u3000</center>',
    '<center> \u3000\u3000\u3000\u3000 TUDHATTAD VOLNA, MI TORTENIK \u3000\u3000\u3000\u3000</center>',
    '...Ngh!!!',
    '<center> \u3000\u3000\u3000\u3000 LETELT AZ IDOD \u3000\u3000\u3000\u3000</center>',
    'Ahhhhhhhhhhhh!!!', '......',
    '...Es abban a pillanatban mindent megertettem.',
    'Mi is valojaban a Scrap...',
    'Es hogy ki suttogott a fullembe egesz ido alatt...',
    'O... en vagyok.',
    'Az osztoneim. Az "osztön-enem." A reszem, amit puszta vagy hajt.',
    'Csak egyet akar. Olui. Rombolni. Hogy minden <I>eltunjön.</I>',
    'O a reszem, aki ezeket akarja.',
    'A Scrap az <I>o</I> ereje, nem az enyem.',
    'Minel tobbet hasznaltam, annal erosebb lett.',
    'Es most mar tul sokat hasznaltam.', 'Az egyensuly felborult.',
    'Vegre eleg eros ahhoz, hogy felemeszzen.',
    'Ha sikerul neki, megszuntok letezni. Ez a test az ove lesz.',
    'Elpusztit -- <I>mindent.</I>', 'Nincs mas vagya.',
])

ts('dm2490', [
    'De...',
    'Ha nem hasznaltam volna az erot, sosem ebreszthettem volna fel Noizt.',
    'Nem tudtam volna egyedul megcsinalni.', 'Ezert... nincs bajom vele.',
    'He...', 'Noiz aggodva nez ram.', 'Jol vagy?', '...Igen.',
    '...Azt hiszem, elegge elbasztam, mi?', 'Mi tortent veled?',
    'Valami gyogyszert kerestem az egesi seruleseidre, amikor ez az or feher maszkban ram talalt. Futottam, de elkapott, es elenekelte ezt a fura dalt.',
    'Aztan elajultam.', 'Te... hasznaltad rajtam az erodet, ugye?', '......',
    'Ezert tertem vissza a normalis kerekvagasba. Igaz?', 'Igen, de... Ngh.',
    'A hang! Meg mindig itt van?!',
    'A szivem az eget veri. Az egesz testem remeg.', 'Ugh... Uh...',
    '<center> \u3000\u3000\u3000\u3000 PUSZTITS \u3000\u3000\u3000\u3000</center>',
    'He, jol vagy?', '...Guuh, uaah...',
    '<center> \u3000\u3000\u3000\u3000 PUSZTITS MINDENT \u3000\u3000\u3000\u3000</center>',
    '<center> \u3000\u3000\u3000\u3000 PUSZTITS! \u3000\u3000\u3000\u3000</center>',
    'He!', 'Guh, aaaaa...!', 'A fejem...!',
])

ts('dm2500', [
    'A fajdalom nem mulik el...', 'A hangja nem hallgat el...',
    'Latom mosolyogni az elmem melyen...', '...Csak rombolni tudok.',
    'Vegul meg magamat is elpusztitottam...',
    'De mielott attveszi a testem felett az iranyitast...',
    '...mielott elvesztem az uralmat az erom felett, meg kell allitanom...',
    'Aaaaa... Ugh...',
    '<center> \u3000\u3000\u3000\u3000 MAJD EN PUSZTITOK \u3000\u3000\u3000\u3000</center>',
    'Nnnh, ugh...',
    '<center> \u3000\u3000\u3000\u3000 PUSZTITS \u3000\u3000\u3000\u3000</center>',
    '<center> \u3000\u3000\u3000\u3000 PUSZTITS MINDENT \u3000\u3000\u3000\u3000</center>',
    'Pusztits...!',
])

ts('dm2510', [
    'dm25/1000010e14', 'idő', 'szöveg', '"Ez egy veszjelzes."',
    'x', 'Közep', 'y', 'uj', ' ',
    '"Kerem, azonnal hagyják el a tornyot."',
    'He, terj mar magadhoz!',
    'Figyelj, felejts el... Menj ki, amig tudsz...',
    'Ne szarj be <I>most!</I> Gyerunk! Szedd ossze magad a foldrol!',
    'Noiz megragadja a karom, hogy felhuzzon.', 'De en...', 'O...',
    'Nincs ido... Siess! Ki kell jutnod!', 'Ngh!',
    'Kiszabaditom a karom a szoritasabol, elfojtva a bocsanatkeres keszteteset.',
    'Remelem, ettol elmegy.', 'Amig o kijut, semmi mas nem szamit.',
    'De Noiz...', 'Osszerancolja a homlokat, a kezet bamulja.',
    'Aztan a masik kezevel megragadja azt.', '...Mi?', 'Az a mozdulat...',
    '...Te...', '...Igen.',
    'Most eloszor nez Noiz ram duhtol csillogo szemekkel.', 'Faj. Miattad.',
    'Mert hasznaltad rajtam a Scrapot... mert kirangattal a vilagombol, ujra erezhetek.',
    'Ez a te hibad. Es azt hiszed, csak ugy <I>elhagyhatsz</I>?',
    'De... az erom... lehet, hogy elvesztem az uralmat... es nem kapom vissza...',
    'Lehet, hogy mindenkit elpusztitok... meg teged is...', 'Csak... hagyj itt...', 'Agh!',
    '...Faj. Teged utni is nekem faj. Mintha minden fajdalom, amit sosem ereztem, most utolerne. Ez a te hibad. Hogy akarsz felelosseget vallalni?',
    'Lehet, hogy elveszted az iranyitast, nem tudom. De barmi tortenik, megoldom. Talalok valahogy kiutat.',
    'A te erod rombolta le a vilagomat... es segitett ujra erezni.',
    'Szoval nem lehet rossz. Legalabbis... nekem nem.',
    'Barmi tortenik is most veled, kitalalok valamit. Szoval menjunk ki innen egyutt. Oke?',
    '......',
    'Noiz atkarolja a vallam. Felkelek a segitsegevel.',
    'Amikor megutott, valami melegseget ereztem belul.',
    'Es kulonos modon a fejfajasom is elmult.',
    'Az <I>o</I> jelenlete... is halvanyul.', '...Tudod.',
    'Noiz megszolal, ahogy az ajto fele indulunk.',
    'Azt hiszem, most mar valamennyire ertem, mire gondoltal.',
    'Az a dolog... hogy segiteni akarsz az embereken, ha megersulnek. Azt hiszem, ez onnan jon, hogy tudod, milyen a fajdalom.',
    '...Igen.', 'A melegseg a mellkasomban egyre erosodik.',
])

ts('dm2520', [
    'Kimegyunk a szobabol, es elindulunk a folyoson, vigyazva, hogy a torony remegese ne utogesse ki a labunk alol a talajt.',
    'Jol vagy? Nem neztel ki valami fenyesen odabent.',
    'Igen, sokkal jobban vagyok. ...Varj, nem ez az epulet fog osszedolni?',
    'Valoszinu.', 'Te csinaltad?', 'Nem, nem en voltam.', 'Akkor ki...',
    'Fogalmam sincs... Talan valami csoda.', 'Nem nagy csoda, ha magaval rant minket.',
    'Aztan megszokunk, nem?',
    'Egymast tamogatva haladunk, amig el nem erunk egy kis lifthez a folyoson vegen.',
    'He, nezd.', 'Megprobaljuk megnyomni a hivogombot.', '...Az ajto kinyilik.',
    'Veszliftnek tűnik. Le kell vinnie a foldszintre.',
    'Beszallunk, es megnyomjuk az elso emelet gombot.',
    'A lift ereszkedni kezd, egyutt remegve a torony rezgeseivel.',
    '...Nagyon remelem, hogy nem ragadunk bent.', 'Azt mar en is mondhatom.',
    'A felelmeink ellenere a lift gond nelkul leer a foldszintre.',
])

ts('dm2530', [
    'Az ajto kinyilik, es kiszállunk a liftbol.', 'A kijarat mar nincs messze.',
    '?!', '!',
    'Mennydorgo dorrenes razza meg a tornyot. A padlo felpuposodik a labam alatt, es repedesek nyilnak a mellettunk levo falon.',
    'Osszeomlik!',
    'A karjaimmal vedem a fejem, de a zuhano toermelek sullya a foldre lok.',
    '...Hgh, gah, Noiz...!',
    'Kohogve, a levegot por es kosz vastagítja, probalom letolni magamrol a toermeleket.',
    '...Akkor erzek valami puhat a fejemhez erni.',
    'Felemelem a kezem, hogy megnézzem, mi az.', 'Ne...<K> Ne, ez nem lehet...',
    '...Noiz?!', '...Ngh.',
    'Noiz folém gornyed, vedve a toermelektol.', '...Ngh!',
    'Egy pillanat mulva eroi elhagyjak. Nyogve ram zuhan.',
    'He! Jol vagy?!', '...A francba, ez faj... Te jol vagy...?',
    'Ne aggodj miattam! Mit szolsz magadhoz?!',
    'Haha... Nem igazan... tudom melyik reszem faj.',
    'Noiz lecsuszik rolam a foldre. A hata es a haja poros, a ruhaja szakadt es rongyos.',
    'He... Biztos, hogy jol vagy? Egyaltalan meg tudsz mozdulni?',
    'Ki a franc tudja... Azt hiszem... valami eltort.',
    'Noiz felemeli remego karjat.',
    'A csukloja log a vege fele, termeszetellenes szogben hajolva. Majdnem ugy nez ki, mintha szandekosan csinalna.',
    'Egy ilyen serules egy normalis embernek kurva fajdalmas lenne. Noiznak, aki csak most kezdte erezni a fajdalmat, borzalmas lehet.',
    'Jaj...', 'Oke! Ne probalj mozogni! A francba, ki kell jutnunk innen...',
    'A torony ujra megremeg.', 'Ki kell jutnunk <I>most!</I>', '...Csak menj.',
    'Szo se rola, te idiota!',
    'Haha... Pont ugyanazt mondtad... Amugy tenyleg nem tudok mozogni...', '...!',
    'Az egesi serules az oldalamon meg mindig faj, de ez semmi ahhoz kepest, amin Noiz megy keresztul.',
    'A seruleseim a toermelektol csak karcolasok. A fejfajasom is nagyreszt elmult, szoval siman tudok mozogni.',
    '...Rendben.', 'Ez kicsit fajhat.', 'Mi?! Mit csinal... He!',
    'Atcsusztatom a karjaim Noiz terde alatt es a vallanal, majd ovaatosan felemelem.',
    'Fol veled...!', 'Mit muvelesz?! Tegyel le!', 'Nem.',
    'Bar vekony, Noiz megiscsak egy felnott ferfi. Nem eppen konnyu.',
    'De nem zavar. Nem hagyom, hogy zavarjon.', 'Ki kell tornunk innen a francba.',
    'Oke... Gyerunk! Kapaszkodj erosen!', '!',
    'Noizzal a karomban teljes erobol rohanok. Korulottunk a remeges iszonyatos uvoltesse erosodik.',
    'Atugrom az omladozo falakat, es kuzdok, hogy ne botoljak meg a hullamzo padlon.',
    'A bejarat kozvetlenul elottunk van.', 'Majdnem... ott vagyunk!',
    '...Heh.', 'Mi a baj? Faj? Mindjart kint vagyunk...', 'Nem... Haha!', 'Miert rohogsz?!',
    'Csak... annyira kurva hulye ez az egesz.', 'En meg itt rohadtul dolgozom!',
    'Bocsi. ...Es kosz.', '......',
    'Energiahullam onti el a vegtagjaimat. Hogy tovabb tartsam, a bejarat fele visz.',
    '...Ngh!',
    'Mar csak nehany lepes, amikor egy lampatest zuhan le a mennyezetrol.',
    'Kiterek elole, epp hogy, de elzarja az utunkat.',
    'Attolakodom mellette. A kijarat... ott van.', 'Urryaaaaaaa!!!',
    'Az ajto ugy nez ki, mintha barmelyik pillanatban osszeomolhatna, de keresztulrohanok rajta a szabadba.',
    'A lenduletem meg visz egy darabig, de erzem, hogy biztonsagban vagyok. A terdemre rogyok.',
    'Haa, haa, haa, haa...',
    'Ovatosan leteszem Noizt a foldre, aztan a hatamra zuhanok.',
    'Ugy erzem, a tudom mindjart szetreped. Minden lelegzetvétel ujabb kohogesi rohamot indit.',
    'Nem sokkal azutan, hogy kiszabadultunk a toronybol, az osszedol egy hatalmas robajjal, ami a vilagveget hozza.',
    'Sikolyok tornek fel a tobb szaz emberbol, akik a torony kozeleben gyultek ossze.',
    'Teny... tenyleg vege van.', 'A kettonk ott fekszik, bamulva a leomlo tornyot.',
])

ts('dm2540', [
    'Az Ovaris Torony elpusztitasaval a Platinum Jail mukodese megszunt.',
    'De a szarazfold gyors beavatkozasanak koszonhetoen a kaoszt hamar sikerult elharitani.',
    'A torony a Platinum Jail kozponti iranyitorendszerenek meghibasodasa miatt omlott ossze. Ezen tul keves a reszlet.',
    'Valami csoda folytan a toronyban tartozkodok mind megusztak a legrosszabb esetben is csak kisebb serulesekkel.',
    'Allitolag mindannyian kaptak egy figyelmezteto uzenetet az epulet osszeomlasa elott.',
    'Azonban szamos ember \u2013 magat Touet is beleeve \u2013 tovabbra is eltunt.',
    'Az incidens napvilagra hozta Toue agymosasi kutatasait. A Celebrációt, amely a legnagyobb kiserletenek fedeseul szolgalt, lefujtak.\r\n<p>\r\nTalan egesz Midorijima az iranyitasa ala kerult volna.',
    'A Toue Corporation termekeit es szolgaltatasait \u2013 beleeve az Allmate-okat is \u2013 mas vallalatoknak adtak at.\r\n<p>\r\nA Rhyme is gazdat cserelt. Usuit levaltottak.',
    'Es igy, aprankent, a Toue Corporation arnyeka felszallt a varosomrol.',
    'Most Midorijima lakoi kemenyen dolgoznak, hogy visszaallitsak a regi fenyet.',
    'Koujaku tovabbra is frizurakat keszit, mint altalaban, Clear pedig neha beugrik a Hum-Drum Junkba.',
    'Minkrol egy szot sem hallottam, de annal tobb kellene, hogy foldre keruljon.',
    'Mizuki magahoz tert. Meg nem engedtek ki a korhazbol, de mindig olyan boldognak tunik, amikor meglatogatom.',
    'Ami engem illet, tovabbra is a Nagymamaval elek, mint mindig. Azok a szornyu fejfajasok elmultak. Teljesen. Mintha sosem lettek volna.',
    'A hajamban levo erzes is kezd elhalvanyulni... egyutt az <I>o</I> bennem levo jelenletevel.',
    'Erzem, hogy meg mindig itt van, de olyan, mintha aludna, melyen a szivemben.',
    'Hazudnek, ha azt mondanam, nincsenek aggodalmaim, de az incidens ota minden hihetetlenul nyugodt.',
    'Noizt tobb nyilt tressel szallitottak korhazba.',
    'Amikor eloszor befogadtak, alig tudott mozogni, ezert minden nap beugrottam hozza, hogy vigyazzak ra.',
    'Szerencsere Noiz magankortermet kapott. Ketlem, hogy kijott volna egy szobatarsal.',
    'Mara nagyreszt felépült, es hamarosan kiengedik.',
    'Ahogy szoktam, megallok a szobaja ajtajaban, es kopogok.',
    'Jovok!', 'Oke.',
])

# Verify
print("=" * 60)
print("VERIFICATION REPORT")
print("=" * 60)
expected = {'dm2451':14,'dm2452ed':41,'dm2470scr':33,'dm2480':51,'dm2490':27,'dm2500':13,'dm2510':52,'dm2520':20,'dm2530':76,'dm2540':24}
all_ok = True
for sid, count in expected.items():
    entries = scenes[sid]
    translated = sum(1 for e in entries if e.get('text_translation','').strip())
    empty_meta = sum(1 for e in entries if not e.get('text_translation','').strip() and not e.get('text_original','').strip())
    total = translated + empty_meta
    ok = total == count and len(entries) == count
    s = "OK" if ok else "MISMATCH"
    print(f"{sid}: {len(entries)} entries, {translated} translated, {empty_meta} empty-meta [{s}]")
    if not ok:
        all_ok = False

if all_ok:
    print("\nALL SCENES VERIFIED OK!")
else:
    print("\n*** SOME ISSUES FOUND ***")

with open(JSON_PATH, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"\nSaved to {JSON_PATH}")
