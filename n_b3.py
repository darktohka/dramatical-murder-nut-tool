#!/usr/bin/env python3
import json
JSON_PATH = "/home/user/DRAMAtical Murder/nut-tool/translations_for_hungarian.json"
with open(JSON_PATH) as f:
    data = json.load(f)

def ts(sid, t):
    entries = data["scenes"][sid]
    assert len(t) == len(entries), f"{sid}: {len(t)} != {len(entries)}"
    for i, e in enumerate(entries):
        e["text_translation"] = t[i]

# dm3200 (20) - Aoba and Noiz investigate Toue's facility. Stealth section.
ts("dm3200", [
    "Kiugrok az ajtón, és körülnézek Mink után.",
    "Ott. Már félúton jár az utcán.",
    "Mi a franc...?!",
    "Számítottam rá, de akkor is.",
    "Utána futok. Mikor utolérem, lassítok, és némán követem.",
    "Felesleges kérdezősködni. Mink csak annyit akar, hogy hallgassak és engedelmeskedjek.",
    "Egy cseppet sem tetszik, de túl jól tudom, hogy úgysem érek el semmit a szavaimmal.",
    "Szóval nincs más választásom, mint azt tenni, amit ő akar.",
    "Mink levezet a főutcáról, keskeny sikátorokon és mellékutcákon át egy félreeső tömbhöz.",
    "Ha tippelnem kellene, a Platinum Jail külső fala közelében lehetünk. Csendes környék. Üzletek és házak helyett csak raktárak sorakoznak.",
    "Miért vagyunk itt? Köze lehet ahhoz a telefonhíváshoz?",
    "Mink az egyik raktárhoz lép, a hátsó ajtóhoz megy, és gyorsan működésbe hozza a Coil-ját.",
    "Ahogy az ajtó kinyílik, azonnal érzem, hogy valaki van bent.",
    "Egy alak áll az ajtóban.",
    "Egy pillanatra megfeszülök. De aztán...",
    "Főnök!",
    "Egy mosolygó férfi kiált fel vidáman.",
    "Csendben.",
    "Mink egy mordulással félreinti a férfit.",
    "Gyorsan belépek az ajtón.",
])

# dm3210 (38) - They find evidence of Toue's experiments. Dark discoveries.
ts("dm3210", [
    "A raktár tágas, magas a mennyezet. Nagy faládák sorakoznak benne.",
    "A por szaga fullasztó. Lehet, hogy minden raktár ilyen, nem tudom... de kíváncsi vagyok, mit tárolnak itt.",
    "Több férfi is előbukkan az árnyékból, és körénk gyűlnek.",
    "Ha nem tévedek, ezek mind Mink bandájának tagjai.",
    "Mit csináltok ti itt...?",
    "Mink emberei egyértelműen nem számítottak arra, hogy meglátnak.",
    "Magyarázatért Minkre néznek, de Mink egy szót sem szól.",
    "Végül az egyikük megszólal.",
    "Mink parancsolt ide minket.",
    "Ő parancsolt rátok?",
    "Mind része Mink tervének. Nem vagy képben?",
    "Van egy terve? Most hallok róla először.",
    "Oké, akkor világosítsatok fel. Mi ez a terv?",
    "...Ha nem tudod, akkor mi a francot csinálsz itt?",
    "Az egyik férfi végül elveszti a türelmét.",
    "Nem tom, honnan jöttél, de nem tetszik a képed.",
    "Kibaszott használhatatlannak nézel ki. Minek képzeled magad?",
    "Ha azt hiszed, megkapod a tiszteletünket csak mert Mink mellett állsz, nagyot tévedsz.",
    "Ja, vigyázz a léptedre, kölyök.",
    "......",
    "Inkább ledöbbentem a megjegyzéseiken, mint feldühödött.",
    "Nem azért jöttem, hogy a nyavalygásotokat hallgassam.",
    "...Igen, uram.",
    "Bocs...",
    "Mink emberei nem örülnek, de befogják a szájukat.",
    "...Úgy tűnik, tényleg tisztelik Minket.",
    "Soha nem gondoltad volna, ha rájuk nézel...\r\n<p>\r\nBármilyen furán hangzik, lenyűgözött.",
    "Mink rám néz.",
    "Azért vannak itt, hogy végrehajtsák a tervet.",
    "A terv...",
    "...Toue, mi?",
    "Főnök, elrejtettem azt a cuccot, amit kértél. Később elküldöm a helyet.",
    "Sok fegyvert is sikerült beszereznünk. Nézd meg! Készen állunk.",
    "Az egyik fickó leveszi a válláról a táskát, és kiborítja a padlóra. Különböző méretű fegyverek csörrennek a betonon.",
    "Míg a Ribsteez tagjai ujjongva körülveszik őket, Mink felvesz egyet – valami géppisztolyt – és kritikusan szemügyre veszi.",
    "Tartsátok magatokat a tervhez. Jelezzetek, ha bármi változik.",
    "Igenis, főnök! Kiforgatjuk ezeket a gazdag rohadékokat a bőrükből.",
    "A Platinum Jail egy kibaszott vicc. Ne aggódj. Szétverjük az―",
])

# dm3220_vs (33) - Fight scene - Toue's guards attack. Noiz fights alongside Aoba.
ts("dm3220_vs", [
    "He, he, he!",
    "!",
    "Hirtelen egy dörgő hang visszhangzik a raktárban.",
    "Akushima?!",
    "Nemcsak eeeeengem!",
    "Zsaruk özönlenek elő a sötétségből, körülvéve minket.",
    "Gondoltad, hogy ooooolyan okos vagy, hogy így leléptél a nyomornegyedből? NAGYON NEM!",
    "Míg ti szarakodtatok, MI bezártuk A CSAPDÁT!",
    "...Rohadt kitartó szemétláda.",
    "...Bocs, főnök.",
    "Mink emberei elsápadtak. A levegőt szinte vágni lehet feszültségében.",
    "Akushima biztosan követte őket.",
    "Végzetes hiba. Azt várom, hogy Mink begurul.",
    "A hibáztatást később rendezzük. Először ezzel foglalkozunk.",
    "...Igenis, főnök!",
    "Igenis, főnök!",
    "...Nem erre számítottam.",
    "Mink szavai megnyugtatták az embereit.",
    "Önző és erőszakos. Így gondoltam rá mindig, de most...",
    "Most még kevésbé értem.",
    "Azt mondanám, vagy ötven emberük van.",
    "Mink gyorsan felméri a helyzetet. Csak tízen vagyunk, még engem is beleszámítva.",
    "Nehéz elképzelni, hogy egy darabban kijutunk innen, akármennyi fegyverünk van.",
    "Mit tehetünk...?",
    "Mink odadob nekem valamit.",
    "Elkapom. Egy pisztoly.",
    "Vigyázz a saját seggedre.",
    "Azt akarod, hogy ezt használjam?",
    "Ha van jobb ötleted, szólj. ...Mindenki készen?",
    "Igenis, főnök!",
    "Ezt mi szúrtuk el. Fizetjük a számlát.",
    "A matekot később elvégezzük. Először kijutunk innen. ...Gyerünk!",
    "A jelzésére Mink emberei szétoszlanak.",
])

# dm3230_vs (41) - Major battle - Aoba uses Scrap. Noiz sees its full power for first time.
ts("dm3230_vs", [
    "HA HA HA HA HA HA! Ha annyira meg akartok halni, szívesen segítek! Ölj! Ölj! Öljétek meg mindet!",
    "Egy diadalmas üvöltéssel Akushima ránk uszítja a zsaruit.",
    "...De valamiért több zsaru megfordul, és felé irányítja a fegyverét.",
    "Ha?! Mi a frászt képzeltek?!",
    "HŰÚÚÚÚÚ??!!",
    "Egy zsaru fegyvere dörren, és a megafon kiesik Akushima kezéből.",
    "MEGŐRÜLTETEK?!",
    "Csak magadat okolhatod.",
    "A szín kifut Akushima arcából.",
    "...Te nem. Egy senki, mint te? Nem lehet...",
    "Mi nem lehet?",
    "Mit csináltááááál?!",
    "Csak annyit tettem, hogy jobb fizetést ajánlottam az embereidnek, mint a főnökeid.",
    "TE ROHADÉK JÓÓÓÓÓÓÓÓG!!!!",
    "Mintha el akarná némítani Akushimát, Mink előhúz valamit a fegyveres táskából, és a lába elé hajítja.",
    "Fehér füst tölti be a termet egy durranással.",
    "Ezaz!",
    "Hogy tetszik?!",
    "Elkezdődött! Lövöldözés és dühös üvöltések csapnak össze a füstös teremben.",
    "Az egyik faláda mögé surranok elrejtőzni.",
    "...!",
    "Egy közeli találat jegeli a vért az ereimben.",
    "A sokk majdnem felmondja a lábaim szolgálatát, de megkapaszkodom az egyik láda szélén, és valahogy mögé kerülök.",
    "Leguggolok, szorosan a láda oldalához simulva.",
    "Ha az a golyó eltalált volna...\r\nA gondolat megbénít a félelemtől.",
    "Mink azt mondta, védjem magam... de mi a fenét vár tőlem?",
    "Nem olyan vagyok, mint ő meg a csapata. Persze, voltam már verekedésben, de fegyveres harcban még soha.",
    "Azt akarja, hogy öljek? Hogy embereket öljek ezzel a fegyverrel?",
    "Öljek, vagy megöljenek. Ezt jelenti megvédeni magad.",
    "De...",
    "Könnyebb mondani, mint megcsinálni!",
    "......",
    "...?!",
    "Valaki belém ütközik a füstből.",
    "Próbálok elmenekülni, de megragadja a karom.",
    "Várj.",
    "Mink...!",
    "Mink az, egy géppisztolyt szorongatva.",
    "Azt tervezed, hogy az egész harcot végigbújkálod? Van fegyvered, nem?",
    "...!",
    "Nem tudod, hogy kell használni? Vagy csak nem <I>akarod</I>?",
])

# dm3230sl (4) - Choice - how Aoba handles the battle aftermath.
ts("dm3230sl", [
    "",
    "",
    "",
    "",
])

# dm3231 (5) - Choice branch A
ts("dm3231", [
    "......",
    "Akkor hogy képzeled a kijutást innen?",
    "Mink hangja éles és hideg, de nem tudom, mit válaszoljak.",
    "Csak egy lehetőséged maradt.",
    "!",
])

# dm3232 (3) - Choice branch B
ts("dm3232", [
    "Én... nem akarok.",
    "Akkor csak egy lehetőséged maradt.",
    "!",
])

# dm3240 (10) - Aftermath - Aoba exhausted. Noiz carries him to safety.
ts("dm3240", [
    "Értem, mire céloz.",
    "Csak egy lehetőség maradt...",
    "...A hangom. A Scrap ereje.",
    "Használd ezt.",
    "Mink letesz valamit a padlóra elém.",
    "Egy megafon... Akushimaé?",
    "Van egy ötletem. Ne szúrd el az időzítést.",
    "Mi?",
    "Mink szó nélkül kiugrik a láda mögül.",
    "Követem a tekintetemmel, értetlenül.",
])

# dm3250_vs (48) - Another battle - Aoba and Noiz pushed to their limits. Teamwork.
ts("dm3250_vs", [
    "Hé! Ide!",
    "Mink a nyílt térbe ugrik, és teljes erőből üvölt, magára vonva a zsaruk figyelmét.",
    "Mi a fenét művel?! Le fogják lőni!",
    "Rendben, csináljuk!",
    "Hallom, ahogy valami a földet éri, majd a termet ismét fehér felhők töltik be.",
    "Ezúttal sokkal sűrűbbek a felhők. Egyáltalán nem látok semmit.",
    "Mi a... Gah, köhög!",
    "Vegyek egy levegőt és azonnal köhögni kezdek. Ez... liszt?",
    "Fúj! Gah! Köhög! Mi-Mi a franc?! Liszt?!",
    "Francba! Lőjetek! Lőjétek le őket!",
    "Ne, ti rohadt idióták! Meg akartok ölni?! Tüzet szüntess!!!",
    "Ha egy szikra ér egy ilyen szart, mind felrobbanunk!",
    "Most!",
    "Mink rám kiált, a megtört zsarukra mutatva.",
    "...!",
    "Nem akarom használni az erőmet, ha elkerülhetem.",
    "De most ez az egyetlen reményem, hogy kijussak anélkül, hogy bárkin segítenem kellene.",
    "A számhoz emelem a megafont, és behunyom a szemem.",
    "Próbálom kizárni a körülöttem lévő zajt, és a szívverésemre összpontosítani.",
    "...Tenem kell a részem.",
    "A hangomba sűrítem az akaratom...",
    "...Állj!",
    "Guh... Ugh...!",
    "Ahhh, ahhhhh!",
    "Mi-Mi... A fejem...!",
    "...Működött?",
    "A lövöldözés abbamaradt, de most már csak fájdalmas nyögéseket hallok.",
    "Apránként oszlik a fehér köd.",
    "És amit látok... megfagyasztja a vérem.",
    "Mindenki, Mink embereit is beleértve... a padlón vonaglik.",
    "...!",
    "Ne...",
    "Ez nem siker.",
    "...Ez egy kudarc. Elbuktam.",
    "Gyerünk.",
    "Mink megragadja a karom.",
    "De a te embereid...!",
    "Több zsaru jön. Csak fuss.",
    "Mink megrántja a karom, és futni kezdünk.",
    "Lépteket hallok a másik irányból felénk futva.",
    "A fejem lüktet, mintha kínozna.",
    "A Scrap használatának kísérlete katasztrófa volt. Mink emberei is benne voltak.",
    "Biztos vagyok benne, hogy a koncentrációm hiánya volt a probléma. Nem tudtam uralni az erőt.",
    "...!",
    "Az önutálat intenzív hulláma tör rám.",
    "De késő a megbánásra.",
    "Tudom! Tudom...!",
    "Elmenekülünk a raktárból, és visszaindulunk a Glitterbe.",
])

# dm3260 (40) - Rest scene. Noiz tends to Aoba's wounds. Tender moment.
ts("dm3260", [
    "Miután visszaértünk, sokáig egyikünk sem szólal meg.",
    "Nincs energiám felmenni az emeletre, úgyhogy csak a falnak dőlök, és a lábam bámulom.",
    "Mink az asztalnál ül, a pipáját pöfékelve.",
    "...Szerinted, öhm, a csapatod rendben lesz?",
    "Rajtuk múlik. Nem számít, mit gondolok.",
    "De mi van, ha letartóztatják őket?!",
    "Ha visszamegyünk értük, mind a börtönben ragadunk.",
    "...De!",
    "Már beszélni is fáj, úgyhogy lenyelem a száraz torkom.",
    "...Az én hibám volt. Ha jól csinálom, akkor talán...",
    "......",
    "Mink leteszi a pipát az asztalra, és odalép hozzám.",
    "Guh...!",
    "Hirtelen a hatalmas keze a torkomon van. A falhoz vág, és hideg, kifejezéstelen szemekkel néz le rám, ahogy küzdök.",
    "Sosem tanulsz, igaz?",
    "Ngh... Ugh...",
    "A bűntudat változtatni fog valamin? Ne pazard az időmet a haszontalan szarságaiddal.",
    "Túl késő elfutni.",
    "Egy utolsó erős rázással Mink elengedi a nyakam.",
    "Köhög, köhög, fúj, guh, gah...!",
    "Ahogy a légutam felszabadul, vadul köhögni kezdek, de mielőtt magamhoz térhetnék, Mink a hajamba markol.",
    "Erősen hátrahúzza a fejem, hogy egyenesen felnézzek rá. Az idegeim üvöltenek a fájdalomtól.",
    "Fúj, guh... Nghh...!",
    "Szedd össze magad.",
    "...!",
    "Ha nem találod az erőt, majd én kihúzom belőled. Így mindkettőnknek könnyebb lesz.",
    "Mi a― Ngh, jaj, ahh...!",
    "Intenzív, éles fájdalmat érzek a hajamban, amilyet még sosem éreztem.",
    "Mink megragadta a hajam, és beleharapott.",
    "A fájdalom olyan intenzív – mintha a csupasz idegeimet rágná – hogy kiüt a veríték az egész testemen.",
    "Ahh! Ngh, ugh, guh...!",
    "A gyötrelem elvakít. Csak vöröset látok.",
    "Ahh! Ez fáj... Engedj... el... Engedj el...!",
    "Olyan nagyon el akarok menekülni a fájdalom elől, hogy mielőtt észrevenném, behúzok egyet Minknek.",
    "...!",
    "A fájdalom hirtelen megszűnik.",
    "Mikor magamhoz térek, Mink oldalról mered rám.",
    "Ngh!",
    "A viszonzó ütése megpörgeti körülöttem a világot.",
    "Ahogy tántorgok, Mink megragadja a vállam, és megpróbál megpörgetni.",
])

# Save
with open(JSON_PATH, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

# Verification
scenes_to_check = ['dm3200','dm3210','dm3220_vs','dm3230_vs','dm3230sl','dm3231','dm3232','dm3240','dm3250_vs','dm3260']
with open(JSON_PATH) as f:
    data2 = json.load(f)
print("=== Scene count verification ===")
total = 0
for sid in scenes_to_check:
    ents = data2['scenes'][sid]
    missing = sum(1 for e in ents if not e['text_translation'].strip())
    print(f"  {sid}: {len(ents)} entries ({missing} empty)")
    total += len(ents)
print(f"  TOTAL: {total} entries")
print("n_b3.py done: Noiz route dm3200-dm3260")
