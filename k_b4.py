import json
import re

JSON_PATH = "/home/user/DRAMAtical Murder/nut-tool/translations_for_hungarian.json"

with open(JSON_PATH, "r", encoding="utf-8") as f:
    data = json.load(f)

def ts(sid, texts):
    if sid not in data["scenes"]:
        print(f"WARNING: scene {sid} not found")
        return
    scene = data["scenes"][sid]
    if len(texts) != len(scene):
        print(f"WARNING: {sid}: expected {len(scene)} entries, got {len(texts)}")
    for i, t in enumerate(texts):
        if i < len(scene):
            scene[i]["text_translation"] = t

# ─── dm2190h (39 entries) ───
# Narrative 1-2: Noiz pulls Aoba into his room
# Dialogue 3: Aoba "Wait, wait, wait, wait."
# Narrative 4-5: Aoba tries to get away, cornered
# Dialogue 6: Noiz "Still fighting, huh?"
# Dialogue 7: Aoba "No shit!"
# Dialogue 8: Noiz "What? You a virgin?"
# Dialogue 9: Aoba "O-Of course not!"
# Dialogue 10: Noiz "Then what's the big deal..."
# Dialogue 11: Aoba "...!"
# Narrative 12: ...This little shit...
# Narrative 13: Noiz reaches for my pants
# Dialogue 14: Aoba "Hey...!"
# Narrative 15-16: I reach out... hesitate. Something feels off.
# Narrative 17-20: Internal monologue about shame
# Narrative 21: I mean, we are both men...
# Narrative 22-24: Shit. I don't know what's right...
# Dialogue 25: Noiz "We can stop if you're scared."
# Dialogue 26: Aoba "Who's scared?!"
# Narrative 27-33: Aoba's thoughts, resolves
# Narrative 34: Noiz takes my hand, guides to his crotch
# Dialogue 35: Aoba "......"
# Dialogue 36: Noiz "Finally coming around?"
# Dialogue 37: Aoba "Shut up."
# Dialogue 38: Noiz "Take it out."
# Narrative 39: Aoba steels himself, undoes belt

ts("dm2190h", [
    # 0
    "Koujaku beránt a szobájába, és belök a puha ágyra.",
    # 1
    "Bemászik mellém, készen a folytatásra.",
    # 2
    "Várj, várj, várj, várj.",
    # 3
    "Próbálok elmenekülni, de a hátam a falnak ütközik.",
    # 4
    "Csapdába estem.",
    # 5
    "Még mindig védekezel?",
    # 6
    "De szarság!",
    # 7
    "Mi van? Szűz lennél?",
    # 8
    "P-Perzig nem!",
    # 9
    "Akkor mi a nagy szám? Ha nem az első alkalmad, vágjunk bele. Kiborulni ettől a szartól a lehető legszánalmasabb.",
    # 10
    "...!",
    # 11
    "...Ez a kis köcsög...",
    # 12
    "Koujaku szemrebbenés nélkül nyúl a nadrágomhoz, és kezdi lehúzni a cipzáram.",
    # 13
    "Hé...!",
    # 14
    "Nyúlok, hogy megállítsam... de elbizonytalanodom.",
    # 15
    "Valami nem stimmel.",
    # 16
    "Ez a fickó nyilvánvalóan hisz abban, amit mondott, hogy teljesen természetes \"megkönnyebbülést keresni.\" Én vagyok az, aki szégyelli.",
    # 17
    "De ettől még, nem így reagálna bárki? Hogyan lettem én a hülye?",
    # 18
    "Ez a kölyök szánalmasnak nevezett...",
    # 19
    "Ő az őrült? Vagy én vagyok észszerűtlen?",
    # 20
    "Ha azt feltételezem, hogy a cselekvés szexuális, az teszi azzá? Ha normálisként kezelem, eltűnik a szégyen?",
    # 21
    "Úgy értem, <I>mindketten</I> férfiak vagyunk. Ugyanaz a felszerelésünk...",
    # 22
    "Basszus. Már azt sem tudom, mi a helyes...",
    # 23
    "Mi történik velem?",
    # 24
    "Abbahagyhatjuk, ha félsz.",
    # 25
    "Ki fél?!",
    # 26
    "Koujaku megjegyzése vért küld az agyamba.",
    # 27
    "Úgy értem, hibáztathatsz, amiért felhúztam magam?",
    # 28
    "Minél többet gondolkodom, annál jobban rájövök, milyen hülye vagyok.",
    # 29
    "Volt már ilyen haverokkal. Kinek nem? Nem mintha vesztenivalóm lenne.",
    # 30
    "Mindketten pasasok vagyunk, nem? Mi a nagy szám?",
    # 31
    "Összeszorítom az állkapcsom, és egyenesen Koujaku szemébe nézek.",
    # 32
    "Koujaku tanulmányoz pár másodpercig, aztán megfogja a kezem, és az ágyékához vezeti.",
    # 33
    "......",
    # 34
    "Végre megjött az eszed?",
    # 35
    "Fogd be.",
    # 36
    "Vedd ki.",
    # 37
    "A szavára összeszedem a bátorságom, kigombolom az övét, aztán a nadrágja gombját, majd izzadt kézzel lehúzom a sliccét.",
    # 38
    "Zörög a szívem. Érzem, ahogy az arcom ég.",
])

# ─── dm2191h (74 entries) ───
# Narrative 0: Shit. I'm so nervous.
# Narrative 1: But... I have to do it.
# Narrative 2: I slip my hand into Koujaku's underwear. He's still soft when I pull it out.
# Narrative 3: And there, I get yet another shock.
# Narrative 4: ...It's pierced.
# Narrative 5: He has several piercings in the tip, and some on the underside, too...
# Narrative 6: Sure, he has more piercings than most people...
# Narrative 7: While I'm distracted, Koujaku pulls mine out as well.
# Dialogue 8: Aoba "Mm..."
# Narrative 9: It tickles a little to have another person's fingers on me like that.
# Dialogue 10: Koujaku "Start stroking."
# Narrative 11: Koujaku starts moving his hand up and down.
# Narrative 12-13: I'm not sure what to do. Should I touch his piercings? I try starting with a gentle massage.
# Dialogue 14: Koujaku "Harder."
# Narrative 15-17: Aoba's reactions, grips harder
# Dialogue 18: Aoba "...Don't these piercings hurt?"
# Dialogue 19: Koujaku "Nope."
# Dialogue 20: Aoba "Not even when you got them?"
# Dialogue 21: Koujaku "Nope."
# Dialogue 22: Aoba "Seriously? ...Wait, is your tongue pierced too?"
# Dialogue 23: Koujaku "You mean this?"
# Dialogue 24: Aoba "Aah..."
# Narrative 25: Koujaku sticks out his tongue. A silver ball gleams with saliva.
# Narrative 26-27: Aoba's thoughts about piercings, breathing harder
# Narrative 28: It feels really sensitive...
# Dialogue 29: Aoba "...Hngh, uuh..."
# Dialogue 30: Koujaku "...You don't have any?"
# Narrative 31: Koujaku whispers huskily into my ear.
# Dialogue 32: Aoba "...No."
# Dialogue 33: Koujaku "Why not?"
# Dialogue 34: Aoba "Looks painful... Plus, I never really thought about it."
# Dialogue 35: Koujaku "Want me to do it for you?"
# Dialogue 36: Aoba "Aah...!"
# Narrative 37: Koujaku licks my ear. His piercing tickles my skin.
# Dialogue 38: Koujaku "Your ears are pretty sensitive."
# Dialogue 39: Aoba "...I don't know what you're talking about."
# Dialogue 40: Koujaku "Might hurt to get them pierced."
# Dialogue 41: Aoba "...Nngh, haah, ah..."
# Narrative 42: Koujaku strokes me harder. The liquid oozing from my tip has smoothed out his movements.
# Narrative 43: A sweet, tingly sensation spreads outward from my hips.
# Dialogue 44: Koujaku "No slacking."
# Dialogue 45: Aoba "...Uh!"
# Narrative 46-47: I try to stifle my moans... But...
# Dialogue 48: Aoba "...Huh?"
# Narrative 49-52: He's barely hard. Aoba's confusion.
# Dialogue 53: Aoba "...Not feeling it?"
# Dialogue 54: Koujaku "Mmn..."
# Narrative 55-56: Koujaku makes sound, keeps stroking. Aoba tries harder.
# Dialogue 57: Aoba "Ah, ngh... Haa...!"
# Dialogue 58: Koujaku "......"
# Dialogue 59: Aoba "Haa, ahh... Aah, wa... wait..."
# Narrative 60-61: Aoba getting close, frustration
# Narrative 62: It feel a surge of frustration... <p> Here I am...
# Narrative 63: It makes me feel like I have some kinda malfunction.
# Dialogue 64: Aoba "Ah, fuck, ahh... I'm gonna―I can't... Your hand... Ngh!"
# Narrative 65: I try to warn him, but all he says is―
# Dialogue 66: Koujaku "Go for it."
# Dialogue 67: Aoba "...Ngh, ahh, haa... Ahhh...!"
# Narrative 68: I cum right into Koujaku's hand.
# Narrative 69: My body trembles as my fresh semen dribbles down his fingertips.
# Narrative 70: Panting, I gaze up at him through lidded eyes.
# Narrative 71: To be honest... that felt pretty good.
# Narrative 72: But I can't stand that I was the only one to get off...
# Narrative 73: As shame wars with the afterglow of my orgasm, Koujaku slowly raises his hand, wet with my mess.

ts("dm2191h", [
    # 0
    "Basszus. Annyira ideges vagyok.",
    # 1
    "De... meg kell csinálnom.",
    # 2
    "Bedugom a kezem Koujaku alsóneműjébe. Még puha, amikor előhúzom.",
    # 3
    "És akkor újabb sokk ér.",
    # 4
    "...Lyukasztva van.",
    # 5
    "Több piercing van a makkján, és néhány az alsó oldalán is...",
    # 6
    "Persze, több piercingje van, mint bárkinek, akit ismerek, de erre tutira nem számítottam...",
    # 7
    "Míg elterelődik a figyelmem, Koujaku is előhúzza az enyémet.",
    # 8
    "Hmm...",
    # 9
    "Kicsit csiklandozó, amikor egy másik ember ujjai hozzámérnek.",
    # 10
    "Kezdj el simogatni.",
    # 11
    "Koujaku fel-le kezdi mozgatni a kezét.",
    # 12
    "Nem tudom, mit tegyek. Hozzáérjek a piercingjeihez?",
    # 13
    "Megpróbálom egy gyengéd masszázzsal kezdeni.",
    # 14
    "Erősebben.",
    # 15
    "...Hogyan tudja ezt ilyen egyenes arccal mondani?",
    # 16
    "Erősen megmarkolom, aztán agresszívan kezdem pumpálni. A piercingje kemény fémje hideg a tenyeremben.",
    # 17
    "Fura érzés...",
    # 18
    "...Nem fájnak ezek a piercingek?",
    # 19
    "Nem.",
    # 20
    "Még amikor csináltattad sem?",
    # 21
    "Nem.",
    # 22
    "Komolyan? ...Várj, a nyelved is lyukasztva van?",
    # 23
    "Erre gondolsz?",
    # 24
    "Ááh...",
    # 25
    "Koujaku kinyújtja a nyelvét. Egy ezüstgolyó csillan a nyálban.",
    # 26
    "Hogyan nem fájhat, ha tele van lyukasztva a nyelved és a farkad...",
    # 27
    "Egyre nehezebben veszem a levegőt. Míg elkalandoztam, Koujaku tovább ingerelte a farkam.",
    # 28
    "Nagyon érzékeny, valamiért. Azért, mert egy ideje nem volt akcióm?",
    # 29
    "...Nnng, őőő...",
    # 30
    "...Neked nincs egy sem?",
    # 31
    "Koujaku rekedten súgja a fülembe. A hangja miatt kihagy a szívverésem.",
    # 32
    "...Nem.",
    # 33
    "Miért nem?",
    # 34
    "Fájdalmasnak tűnik... Plusz, sosem gondolkoztam rajta igazán.",
    # 35
    "Akarod, hogy megcsináljam neked?",
    # 36
    "Ááh...!",
    # 37
    "Koujaku megnyalja a fülem. A piercingje csiklandozza a bőröm.",
    # 38
    "Elég érzékeny a füled.",
    # 39
    "...Nem tudom, miről beszélsz.",
    # 40
    "Fájhatna, ha kilyukasztanák.",
    # 41
    "...Nnng, hááh, áh...",
    # 42
    "Koujaku erősebben simogat. A makkomból szivárgó folyadék simábbá tette a mozdulatait.",
    # 43
    "Édes, bizsergető érzés terjed szét a csípőmből.",
    # 44
    "Nem lazsálhatsz.",
    # 45
    "...Uh!",
    # 46
    "Próbálom visszafojtani a nyögéseimet, és visszasimogatom.",
    # 47
    "De...",
    # 48
    "...Huh?",
    # 49
    "Alig van merev, és semmi jelét nem mutatja, hogy keményedne.",
    # 50
    "Felpillantok az arcára. Még csak el sem pirult.",
    # 51
    "Mi a fasz?",
    # 52
    "Nem vagyok szakértő, de ennyi akciótól bárki beindulna, nem?",
    # 53
    "Vagy tényleg ilyen rossz vagyok?",
    # 54
    "...Nem érzel semmit?",
    # 55
    "Mmm...",
    # 56
    "Koujaku egy értelmezhetetlen hangot ad ki, és csendben folytatja a simogatást.",
    # 57
    "Megpróbálok egy kicsit erősebben simogatni, de már messze előtte járok.",
    # 58
    "Áh, ngh... Háá...!",
    # 59
    "......",
    # 60
    "Háá, áhh... Ááh, vá... várj...",
    # 61
    "Basszus. Közel vagyok, de Koujaku még mindig olyan nyugodt, mint mindig.",
    # 62 (single entry, text_original has <p> inline)
    "Eltölt a frusztráció. Tudom, hogy fura, de ez rohadtul kínos.\r\n<p>\r\nItt vagyok én, az idősebb, és ő úgy tört meg, mintha mi sem lenne, miközben rá se tudtam hatni.",
    # 63
    "Ettől úgy érzem, mintha valami <I>hiba</I> lenne bennem.",
    # 64
    "Áh, basszus, áhh... Mindjárt... nem bírom... A kezed... Ngh!",
    # 65
    "Megpróbálom figyelmeztetni, de csak ennyit mond―",
    # 66
    "Csak nyugodtan.",
    # 67
    "...Ngh, áhh, háá... Áhhh...!",
    # 68
    "Beleélvezek Koujaku kezébe.",
    # 69
    "A testem remeg, ahogy a friss magom lecsorog az ujjairól.",
    # 70
    "Lihegve felnézek rá félrebillent szemhéjakkal.",
    # 71
    "Őszintén szólva... elég jó volt.",
    # 72
    "De nem bírom elviselni, hogy csak én élveztem...",
    # 73
    "Ahogy a szégyen küzd az orgazmusom utófényével, Koujaku lassan felemeli a kezét, nedvesen a lémtől.",
])

# ─── dm2192h (100 entries) ───
# Dialogue 0: Koujaku "That's a lot."
# Dialogue 1: Aoba "Shut up... Wipe it off already."
# Narrative 2: I start to get up, looking for a tissue, but suddenly, Koujaku brings his hand to his mouth.
# Dialogue 3: Aoba "!"
# Dialogue 4: Koujaku "Bitter..."
# Narrative 5: <I>Bitter?</I> That's it?! Even now, his expression hasn't changed.
# Narrative 6: I can't believe it. There's shameless... and then there's shameless.
# Narrative 7: And then, of course, there's still the fact that I was the only one to cum.
# Narrative 8: ......
# Narrative 9: ...I can't leave it like this.
# Narrative 10: My pride is on the line, as an adult and as a man.
# Narrative 11: I've come this far already. I have to see it through.
# Narrative 12: And if my hand wasn't good enough...
# Narrative 13: ...It feels like a lightbulb going off in my head.
# Narrative 14: I drop to my hands and knees, positioning myself between Koujaku's legs.
# Dialogue 15: Koujaku "What?"
# Dialogue 16: Aoba "Just let me do this."
# Narrative 17: He's technically erect, but still a long way from full hard-on.
# Narrative 18: Koujaku watches me suspiciously as I creep toward his hips, lift his shaft, and touch my mouth to the tip.
# Narrative 19: I brush it gently with my tongue, then open my mouth wide to slowly take him in.
# Narrative 20: He's larger than he looks. It doesn't take long before my mouth is completely stuffed.
# Dialogue 21: Koujaku "...Ngh."
# Narrative 22-23: Ooh! I heard a little gasp. Maybe I'm onto something.
# Narrative 24-26: I start moving my head, never done this before, but pride drowns hesitation.
# Dialogue 27: Aoba "Nn... Hnngh."
# Narrative 28-29: Just have to move tongue like this...
# Narrative 30: We both have the same parts...
# Narrative 31: But when I feel his piercings slide over my tongue...
# Dialogue 32: Aoba "Ngh... Hngh, haa, mmph..."
# Dialogue 33: Koujaku "...Hnn."
# Narrative 34: Hearing a moan, I look up...
# Narrative 35-38: His face makes my heart race, getting him off...
# Narrative 39: I focus my attack where I think it'll have the most effect...
# Narrative 40: His piercings click against my teeth...
# Dialogue 41: Aoba "Hngh... Ngh, haa!"
# Dialogue 42: Koujaku "...Nh, ngh..."
# Narrative 43: Koujaku's gasps growing more frequent. He pushes down on my head.
# Narrative 44: I look up at him.
# Dialogue 45: Aoba "...What?"
# Dialogue 46: Koujaku "...A little harder."
# Dialogue 47: Aoba "Harder..."
# Narrative 48: I pull my mouth away for a moment, squeezing him hard with my hand.
# Dialogue 49: Aoba "Like this?"
# Dialogue 50: Koujaku "No, more..."
# Dialogue 51: Koujaku "...Harder. Bite it."
# Dialogue 52: Aoba "Uh..."
# Narrative 53-54: What the hell? Bite it?!
# Narrative 55: Koujaku presses down on my head.
# Narrative 56-59: Despite confusion, takes him in mouth again. Questions.
# Narrative 60-61: But he definitely said to bite him...
# Narrative 62: Timidly, I touch my teeth to his tip.
# Narrative 63: The sensation of my teeth sinking into flesh is terrifying.
# Narrative 64: The mere <I>thought</I>...
# Dialogue 65: Koujaku "...Hurry up."
# Narrative 66-69: Koujaku's tone insistent. Aoba accepts. Piercings all over, it'll be fine.
# Dialogue 70: Aoba "...Ngh!"
# Narrative 71: I close my eyes and bite down with my molars.
# Narrative 72-74: Description of sensation, worry about hurting him.
# Narrative 75: I look up at him with dread.
# Dialogue 76: Koujaku "...Mm."
# Narrative 77: Koujaku has his eyes closed, with a look on his face that I can only describe as ecstasy.
# Narrative 78-79: ...Is this a joke? He likes it?!
# Narrative 80: Can you really get off on someone biting you?
# Narrative 81: For some reason, the thought excites me.
# Narrative 82: Oh fuck... The sense of having crossed a line... It's intoxicating.
# Narrative 83: Now sure that he'll be fine, I take him back into my mouth...
# Narrative 84: More confident this time, I try biting him harder...
# Narrative 85: At the same time, I drag my nails along his shaft...
# Dialogue 86: Koujaku "Uuh... Ngh, mmm..."
# Narrative 87: Moans spill from Koujaku's mouth...
# Narrative 88: Aoba is too happy...
# Dialogue 89: Koujaku "Nngh, haa..."
# Narrative 90: His eyes closed, brow furrowed, hips starting to rock.
# Narrative 91: It's not just saliva filling my mouth, but Koujaku's precum as well.
# Narrative 92: He didn't react to my hand, but now he's really feeling it.
# Narrative 93: His shaft has grown enormously. Hits the back of my throat, I gag.
# Narrative 94: But I ignore the discomfort. I want him to cum so badly.
# Dialogue 95: Koujaku "Guh, haah..."
# Narrative 96: As I slurp up the bitter liquid, I bite down hard along his entire length...
# <p> Koujaku gasps.
# Dialogue 97: Koujaku "...Nnngh!!!"
# Narrative 98: His body convulses, and the hard shaft shudders in my mouth...
# Dialogue 99: Aoba "...! ...Ngh."
# Narrative 100: Without thinking, I swallow...
# Narrative 101: ...He was right. It is bitter.
# Narrative 102: When I pull my lips away, the portion that didn't make it down my throat dribbles down my chin.
# Dialogue 103: Koujaku "......"
# Narrative 104: Koujaku looks down at me, a little flushed and out of breath.
# Narrative 105: Maybe it's because he just came, but his usually harsh eyes seem softer.
# Narrative 106: He actually looks... kinda cute.
# Narrative 107: And I'm the one who put him into this state...

ts("dm2192h", [
    # 0
    "Ez sok.",
    # 1
    "Fogd be... Töröld már le.",
    # 2
    "Fel akarok kelni, hogy zsepit keressek, de hirtelen Koujaku a szájához emeli a kezét.",
    # 3
    "!",
    # 4
    "Keserű...",
    # 5
    "<I>Keserű?</I> Ennyi?! Még most sem változott az arckifejezése.",
    # 6
    "Nem hiszem el. Van szemérmetlen... és aztán van <I>szemérmetlen</I>.",
    # 7
    "És persze ott van még a tény, hogy csak én élveztem.",
    # 8
    "......",
    # 9
    "...Nem hagyhatom annyiban.",
    # 10
    "A büszkeségem forog kockán, felnőttként és férfiként.",
    # 11
    "Már eddig eljutottam. Végig kell csinálnom.",
    # 12
    "És ha a kezem nem volt elég...",
    # 13
    "...Mintha villanykörte gyulladna fel a fejemben.",
    # 14
    "Négykézlábra ereszkedem, Koujaku lábai közé pozicionálva magam.",
    # 15
    "Mi?",
    # 16
    "Csak hadd csináljam ezt.",
    # 17
    "Technikailag merev, de még messze van a teljes erekciótól.",
    # 18
    "Koujaku gyanakodva figyel, ahogy a csípőjéhez kúszok, felemelem a szárát, és a számhoz érintem a makkját.",
    # 19
    "Gyengéden megnyalintom a nyelvemmel, aztán tágra nyitott szájjal lassan a számba veszem.",
    # 20
    "Nagyobb, mint amilyennek látszik. Nem kell sok idő, mire a szám teljesen megtelik.",
    # 21
    "...Ngh.",
    # 22
    "Ó! Hallottam egy kis sóhajt.",
    # 23
    "Lehet, hogy jó úton járok.",
    # 24
    "Elkezdem mozgatni a fejem fel-le, az arcom belső oldalával simogatva őt.",
    # 25
    "Persze, sosem csináltam még ilyet.",
    # 26
    "De a makacs büszkeségem elnyomott minden habozást és zavart, amit érezhettem.",
    # 27
    "Nn... Hnnng.",
    # 28
    "Csak mozgatnom kell a nyelvem így, és a kezem így...",
    # 29
    "Mindkettőnknek ugyanazok a részei vannak, szóval bár sosem csináltam még ilyet, nem nehéz kitalálni, mit kell tenni.",
    # 30
    "De amikor érzem, ahogy a piercingjei átsiklanak a nyelvemen... Ember, az fura.",
    # 31
    "Ngh... Hnng, háá, mmph...",
    # 32
    "...Hnn.",
    # 33
    "Hallok valami nyögésszerűt, felnézek, és látom, hogy Koujaku becsukta a szemét.",
    # 34
    "Valami az arcán gyorsabban vereti a szívem.",
    # 35
    "Elélveztetem, a pökhendi kis köcsögöt! A gondolat kicsit mámoros.",
    # 36
    "Látni akarom, ahogy elveszti a hidegvérét. Ez a vágy megkönnyíti, hogy a feladatra koncentráljak.",
    # 37
    "A támadást ott összpontosítom, ahol a leghatásosabb lehet, gyúrva a szárát és a heréit a kezemmel, miközben a nyelvemmel a makkja barázdáját nyalogatom.",
    # 38
    "A piercingjei a fogamhoz koppannak, de már nem zavar.",
    # 39
    "Hngh... Ngh, háá!",
    # 40
    "...Nh, ngh...",
    # 41
    "Koujaku lihegése egyre gyakoribb. Hirtelen lenyomja a fejem.",
    # 42
    "Felnézek rá. Úgy néz ki, mintha mondani akarna valamit.",
    # 43
    "...Mi az?",
    # 44
    "...Egy kicsit erősebben.",
    # 45
    "Erősebben...",
    # 46
    "Kiszabadítom a szám egy pillanatra, erősen megszorítva a kezemmel.",
    # 47
    "Így?",
    # 48
    "Nem, jobban...",
    # 49
    "...Erősebben. Harapd meg.",
    # 50
    "Uh...",
    # 51
    "Mi a francot mondott? Harapjam meg?!",
    # 52
    "Koujaku lenyomja a fejem, sürgetve, hogy folytassam.",
    # 53
    "A zűrzavar ellenére újra a számba veszem.",
    # 54
    "Tényleg azt akarja, hogy harapjam? A fogammal? Nem fog fájni?",
    # 55
    "Tele a fejem kérdésekkel.",
    # 56
    "De határozottan azt mondta, harapjam meg...",
    # 57
    "Félénken a fogaimhoz érintem a makkját.",
    # 58
    "A fogaim húsba mélyedésének érzése rémisztő.",
    # 59
    "Már a <I>gondolattól</I> is kiráz a hideg, ha valaki ezt csinálná velem.",
    # 60
    "...Siess.",
    # 61
    "Koujaku hangja erősködő. El kell fogadnom, hogy ezt akarja.",
    # 62
    "Mindenhol piercingjei vannak. Rendben lesz. Ugye?",
    # 63
    "...Valószínűleg.",
    # 64
    "...Ngh!",
    # 65
    "Becsukom a szemem, és beleharapok a zápfogaimmal.",
    # 66
    "El sem tudom mondani, milyen érzés, ahogy a zápfogaim a húsába nyomódnak.",
    # 67
    "Fájnia kell, nem? Tényleg jól van? Nem vérzik?",
    # 68
    "Rémülten pillantok fel rá.",
    # 69
    "...Mm.",
    # 70
    "Koujaku behunyta a szemét, az arcán olyan kifejezéssel, amit csak gyönyörnek nevezhetek.",
    # 71
    "...Ez most vicc? Neki ez tetszik?!",
    # 72
    "Lehet, hogy valakit az izgat, ha megharapják?",
    # 73
    "Valamiért a gondolat felizgat. A szívem versenyt fut.",
    # 74
    "Ó, basszus... Az érzés, hogy átléptem egy határt... Mámorosító.",
    # 75
    "Most, hogy biztos vagyok benne, hogy rendben lesz, újra a számba veszem, és a fogaimat a makkjába nyomom.",
    # 76
    "Magabiztosabban ezúttal, erősebben harapom, csipkedem, és húzogatom a piercingjeit a fogaimmal.",
    # 77
    "Eközben a körmeimet a szára mentén húzom, és erősen simogatom.",
    # 78
    "Őűű... Ngh, mmm...",
    # 79
    "Nyögések szakadnak ki Koujaku szájából, és valami mélyen belül lüktetni kezd.",
    # 80
    "Egy kicsit <I>túl</I> boldog vagyok, hogy sikerült örömet szereznem neki. A lelkesedésem nő, ahogy folytatom a támadást.",
    # 81
    "Nngh, háá...",
    # 82
    "A szeme csukva, a homloka mélyen ráncolva, és a csípője kezd himbálózni.",
    # 83
    "Már nem csak nyál tölti meg a szám, hanem Koujaku előváladéka is.",
    # 84
    "Egyáltalán nem reagált a kezem munkájára, de most tényleg érzi.",
    # 85
    "A szára hatalmasra nőtt. Amikor a torkom hátsó részének ütközik, öklendezek.",
    # 86
    "De figyelmen kívül hagyom a kényelmetlenséget, és a feladatra koncentrálok. Annyira akarom, hogy élvezzen.",
    # 87
    "Guh, hááh...",
    # 88
    "Ahogy szürcsölöm a keserű folyadékot, erősen beleharapok a teljes hosszába – a makktól a tövéig – szinte mintha egészben enném.\r\n<p>\r\nKoujaku liheg.",
    # 89
    "...Nnngh!!!",
    # 91
    "A teste megrándul, és a kemény szár megremeg a számban... megtöltve egy meleg, sűrű anyaggal.",
    # 92
    "...! ...Ngh.",
    # 93
    "Gondolkodás nélkül lenyelem, mielőtt kicsoroghatna a számból.",
    # 94
    "...Igaza volt. Keserű.",
    # 95
    "Ahogy lehúzom az ajkam róla, a rész, ami nem jutott le a torkomon, lecsorog az államon.",
    # 96
    "......",
    # 97
    "Koujaku lepillant rám, kipirulva és lihegve.",
    # 98
    "Talán mert most élvezett el, a kemény szemei egy kicsit puhábbnak tűnnek.",
    # 99
    "Valójában... egész aranyosnak tűnik.",
    # 100
    "És én hoztam őt ebbe az állapotba – nem kis elégedettséggel tölt el a felismerés.",
])

# ─── dm2193h (25 entries) ───
# Dialogue 0: Koujaku "...Wipe yourself off."
# Dialogue 1: Aoba "...Oh, right."
# Narrative 2: Koujaku pulls a few tissues and hands them to me.
# Narrative 3: I take them and wipe up the semen dripping down my chin.
# Narrative 4: I worry if I went too far. I bit him pretty hard...
# Narrative 5: I glance down to check.
# Narrative 6: No cuts. Phew.
# Dialogue 7: Aoba "...So, uh, you like pain?"
# Dialogue 8: Koujaku "...Not really."
# Narrative 9: Koujaku averts his eyes.
# Narrative 10-12: Well... Everyone's got their kinks. That said... As my passion cools...
# Narrative 13: We went... pretty far.
# Narrative 14: I don't know whether to call it a game or a joke gone off the rails.
# Narrative 15: Either way... when I took Koujaku into my mouth...
# Narrative 16: He really does have a cute side.
# Dialogue 17: Koujaku "...I'm getting a shower."
# Narrative 18: Koujaku sits up, fixes his clothes, and gets off the bed.
# Dialogue 19: Koujaku "What about you?"
# Dialogue 20: Aoba "You go first. I'll hop in after."
# Dialogue 21: Koujaku "Wanna join me?"
# Dialogue 22: Aoba "Uh..."
# Dialogue 23: Koujaku "...I was kidding."
# Narrative 24: With that, he leaves the room. He didn't even blink.

ts("dm2193h", [
    # 0
    "...Töröld le magad.",
    # 1
    "...Ó, igaz.",
    # 2
    "Koujaku kihúz pár zsepit egy dobozból a szekrényen, és átnyújtja nekem.",
    # 3
    "Elveszem, és letörlöm az államról a spórákat.",
    # 4
    "Végre eszembe jut aggodalmaskodni, hogy túl messzire mentem. Elég keményen beleharaptam ott, a hév pillanatában. Nem vérzik, ugye?",
    # 5
    "Le pillantok, hogy ellenőrizzem.",
    # 6
    "Semmi vágás. Fúú.",
    # 7
    "...Szóval, öhm, szereted a fájdalmat?",
    # 8
    "...Nem igazán.",
    # 9
    "Koujaku elkapja a tekintetét.",
    # 10
    "Hát... Mindenkinek megvannak a maga fétisei. Bár először kicsit meglepődtem, igazából nem zavar.",
    # 11
    "De...",
    # 12
    "Ahogy a szenvedély lelohad, azon kezdek gondolkodni, ami pár perce még nem is zavart.",
    # 13
    "Elég... messzire mentünk.",
    # 14
    "Nem tudom, játéknak hívjam vagy egy félresikerült viccnek.",
    # 15
    "Akárhogy is... amikor a számba vettem Koujaku farkát... Szerintem sosem felejtem el, hogyan olvadt el a támadásom alatt.",
    # 16
    "Tényleg van egy aranyos oldala.",
    # 17
    "...Lemegyek zuhanyozni.",
    # 18
    "Koujaku felül, kicsit rendbe szedi a ruháit, és leszáll az ágyról.",
    # 19
    "És te?",
    # 20
    "Menj csak előre. Utána én is beugrom.",
    # 21
    "Akarsz csatlakozni?",
    # 22
    "Öhm...",
    # 23
    "...Csak vicceltem.",
    # 24
    "Ezzel elhagyja a szobát. Még csak meg sem rezzent.",
])

with open(JSON_PATH, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("Done! All 4 scenes translated.")
