# Pravidla překladu a datového formátu

Platí pro všechny knihy v `knihy/` a pro všechny tři agenty (`.claude/agents/prepisovac.md`,
`.claude/agents/prekladatel.md`, `.claude/agents/kontrola-prekladu.md`). Pravidla jsou obecná (nezávislá na oboru);
oborový a jazykový profil – výchozí terminologie, chyby OCR podle jazyka, dobová slovní zásoba, mince a reálie, persona
agentů – je v [PROFIL_OBORU.md](PROFIL_OBORU.md). Konkrétní kniha může mít výjimky v `knihy/<kniha>/kniha.yaml`
(pole `poznamky_k_prekladu`) a v zadání agentům `knihy/<kniha>/zdroje/ZADANI_AGENTUM.md` (překlad)
a `ZADANI_REVIZE.md` (korektura). Výjimky knihy mají přednost před výchozími hodnotami v těchto pravidlech i v profilu.

**Jazyk originálu** je v `kniha.yaml` → `jazyk` (`de`, `it`, `fr`, `en`, `es`…; chybí-li, platí `projekt.yaml` →
`vychozi_jazyk`). Pole `de` ve stranách i glosáři obsahuje text a tvary **originálu** v jakémkoli jazyce (název pole je
historický; build a validátor přijímají ve stranách i `orig`, v glosáři `tvary`). Pravidla přepisu a OCR pro konkrétní
jazyky a výchozí terminologie jsou v PROFIL_OBORU.md § 2–3, kniha může mít vlastní v `poznamky_k_prekladu`
a `zdroje/ZADANI_AGENTUM.md`. Build podle jazyka volí normalizaci tvarů pro odkazy do glosáře.

## 1. Jeden soubor = jedna strana tisku

`knihy/<kniha>/strany/<id>.yaml`, např. `018r.yaml` = list XVIII, líc (recto); `018v.yaml` = rub (verso).
Tisk číslovaný po listech (foliace): na líci je římské číslo, rub je bez čísla. Tisk bez foliace (jen signatury
archů) čísluje edice listy sama v hranatých závorkách: `list: '[12] r'`, id `012r` (titulní list = `[1] r`, id `titul`).
Tisk stránkovaný (`strankovani: strany` v kniha.yaml): id `012`, `list: '12'`.

```yaml
id: 018r
list: XVIII            # číslo listu, jak je v tisku
strana: recto          # recto = líc (pravá strana dvojstrany), verso = rub (levá)
sken: 43               # pořadí skenu v digitalizaci (viz kniha.yaml → sken)
stav: zkontrolovano    # chybi_original | chybi_preklad | castecne | prelozeno | zkontrolovano
overeno_clovekem: false  # true = stranu prošel a schválil člověk (nastavuje JEN člověk, viz § 5)
# overeno_datum: '2026-11-13'   # doplní nástroj overeno_clovekem.py
# overeno_kdo: 'jméno'          # volitelné
# overeno_otisk: '…'            # otisk obsahu – doplní nástroj, ochrana ověřené strany (§ 5)
# sken_jinde:          # jen u strany, která v hlavním skenu chybí: náhled z jiného exempláře / vydání
#   obrazek: https://…/{sirka}/…   # IIIF obrázek s {sirka}
#   strana: https://…             # stránka v prohlížeči
#   popis: přetisk 1536, sken 118  # zobrazí se místo „sken č. N“; `sken` strany = soused (kvůli řazení)
bloky:
- typ: nadpis          # nadpis | odstavec | seznam | verse | obrazek | tabulka
  uroven: 2            # jen u nadpisu: 1 = kniha/hlavní část, 2 = kapitola, 3 = podkapitola
  de: Das ander Buch …
  cs: Druhá kniha …
- typ: odstavec
  pokracovani: true    # odstavec pokračuje z předchozí strany (první blok strany)
  de: |-
    …německý text…
  cs: |-
    …český překlad…[^1]
- typ: seznam          # de i cs jsou seznamy položek, stejný počet
  de: [Leutenandt., Kriegßräth]
  cs: ['poručík {Leutenandt}', 'váleční radové {Kriegßräth}']
- typ: verse           # verše: seznam řádků; počet řádků DE a CS by měl sedět
  de: [ … ]
  cs: [ … ]
- typ: tabulka         # řádky × sloupce
  de: [[…, …], …]
  cs: [[…, …], …]
- typ: obrazek
  soubor: obrazek4.png # v knihy/<kniha>/obrazky/
  popis: Krátký český popis vyobrazení (co je na dřevořezu / nákresu).
poznamky:              # poznámky překladatele k této straně
- n: 1
  text: Vysvětlení …
```

### Zrcadlové párování (nejdůležitější pravidlo)
- Každý blok obsahuje **originál a jeho český překlad, které si odpovídají 1 : 1**.
  Na webu stojí vedle sebe; když nesedí, sloupce se rozjedou.
- Členění řídí **tisk**: jeden odstavec tisku = jeden blok. Odstavec v tisku začíná nový řádek s odsazením,
  často ustáleným slovem (v němčině *Item*, *Zum ersten/andern…*, *So…*) nebo iniciálou. Český překlad rozděl/sluč přesně podle toho.
- Nadpisy jsou **kotvy**: nadpis je vždy samostatný blok, nikdy se neslučuje s textem.
- Odstavec přecházející na další stranu se rozdělí na hranici strany: konec patří na tuto stranu, pokračování
  na další stranu s `pokracovani: true`. Český text rozděl ve stejném místě věty (bez „…“).
- Řádková záhlaví tisku (*Das ander Buch.*, *Das Vierdt Buch*), čísla listů a kustody (*A ij*, slovo pod textem,
  které opakuje první slovo další strany) **nejsou text** – vynech je.
- Slovo rozdělené přes hranici stran (*erma-|nen*) patří celé na stranu, **kde končí** (tj. na následující).
- Svorky a marginálie ve výčtech (*gehören vnter den Profosen*) připoj k poslední položce skupiny: „… – gehören vnter den Profosen.“
- Ve výčtech úřadů je každá položka termín: `{…}` jen při prvním výskytu na stránce, opakovaně („jeho poručík“) bez závorky.
- **Vady tisku a skenu** neopravuj potichu – upozorni na ně poznámkou na dotčené straně a ve zprávě:
  chybějící list (text nenavazuje, chybí kustoda nebo signatura), zdvojený snímek (táž strana nasnímaná dvakrát
  – přepis i překlad pak musí být totožné), prázdné strany, zaměněné pořadí. Prázdné strany se nezakládají.
- **Dřevořezy a vyobrazení**, která jsou na skenu, ale nemají v datech blok `obrazek`, doplň jako blok na správné místo:
  `typ: obrazek`, `soubor: drevorez-<sken>.jpg` (NN = číslo skenu; druhý obrázek na téže straně `drevorez-<sken>b.jpg`)
  a `popis`. Soubor nevytvářej – výřez ze skenu doplní správce projektu.

## 2. Originál (`de`)
Konkrétní převody a typické chyby OCR podle jazyka (u němčiny *ſ/f*, *ond → vnd*, *k → tz*, *ꝛc. → etc.* …, dříve
uvedené zde) jsou v PROFIL_OBORU.md § 2.
- Zachovej dobový pravopis tisku (příklady v profilu). Nemodernizuj.
- **Oprav chyby OCR** podle smyslu a podle tisku: záměny podobných písmen, dlouhé *ſ*, ligatury, rozdělená slova
  přes konec řádku. Když si nejsi jistý, podívej se do skenu (viz § 6). Zjevnou tiskovou chybu originálu ponech.
- Dobovou interpunkci ponech (např. lomítko */* = dobová čárka, virgule).
- Znaky tisku převáděj jednotně a zkratky s nadtržením rozepiš podle profilu jazyka.
- `seznam` použij pro soupisy krátkých položek bez slovesa (výčty úřadů, sazebníky, inventáře); odstavce tisku
  s celými větami („Item ein Wagen, darauff man …“) ponech jako samostatné bloky `odstavec`.
- Iniciály, které OCR vynechává, doplň v podobě tisku – zdobná iniciála + velké druhé písmeno (*WEre, DAs, SEin*).
- Odstraň zbytky formátování (`*`, `\`), zalomení řádků uvnitř odstavce a dělení slov.

## 3. Český překlad (`cs`)
- Věrný, ale **plynulý a čtivý**: spisovná současná čeština s lehkým dobovým zabarvením. Žádný doslovný
  slovosled originálu, ale ani převyprávění. Dlouhá souvětí se lomítky smíš rozdělit na víc vět.
- Zachovej obsah úplně: nic nevypouštěj, nic nepřidávej. Doplněk nutný pro srozumitelnost dej do
  hranatých závorek: „má [uvážit], jaká města…“.
- **Terminologie podle glosáře** – závazná. Glosář je třívrstvý (`glosar/zaklad.yaml` ← `glosar/jazyky/<jazyk>.yaml` ←
  `knihy/<kniha>/glosar.yaml`, viz GLOSAR.md); samotný knižní `glosar.yaml` obsahuje jen výjimky. Sloučený přehled pro knihu:
  `python -I nastroje/glosar_io.py knihy/<kniha>` (český termín ← tvary originálu ✗ zakázané varianty). Varianty za ✗ nepoužívej.
- Původní termín uveď ve **složených závorkách** `{…}` v podobě z tisku, a to **při prvním výskytu na stránce**:
  „profous {Profoß}“. Dál na stránce už bez závorky. Web z {…} udělá odkaz do glosáře.
- `{…}` smíš dát i u odborného termínu, který v glosáři není (web ho zobrazí bez odkazu) – a navrhni ho do glosáře.
  **Vlastní jména do `{…}` nedávej**; původní podobu jména uveď případně v poznámce.
- Vlastní jména: ustálená česká podoba (Maxmilián, Titus Livius, Frankfurt nad Mohanem), u méně známých
  původní podoba.
- Čísla, míry a mince přelož přesně (žádné přepočty v textu; přepočet patří do poznámky). Zápis jednotek a mincí,
  oslovení, formule listin a tituly podle PROFIL_OBORU.md § 4–5.
- Součtový řádek sázený v tisku samostatně na střed („– 120 Florin“) připoj na konec odstavce za pomlčku, pokud
  kniha.yaml neurčí jinak. **Početní chybu předlohy** (součet nesedí s položkami) v textu ponech a vysvětli v poznámce.
- **Verše** (`verse`): zachovej počet řádků a smysl; rým ani metrum nejsou nutné, ale verš má jít číst jako verš.
- Plynulost „středně“: přirozená věta a slovosled, rozdělená souvětí, ale žádné převyprávění ani modernizace reálií.
- Uvozovky „…“, pomlčka –, tři tečky …, nezlomitelné mezery netřeba.

**Výchozí terminologie oboru** (platí, pokud glosář nebo kniha.yaml neurčí jinak; dříve tabulka zde v § 3) je
v PROFIL_OBORU.md § 3.

## 4. Poznámky překladatele
- Archaické nebo sporné termíny, věcné nejasnosti, dobové reálie → poznámka `poznamky` + značka `[^n]` za slovem
  v `cs` (číslování od 1 na každé stránce).
- Když termín vysvětluje heslo glosáře (`pozn`), poznámku nepiš – web glosářovou poznámku zobrazí sám.
  Navrhni raději doplnění glosáře (viz zpráva agenta).
- Značka `{Termín}*` z pracovního překladu = „sem patří poznámka“: vyřeš ji (poznámka nebo heslo glosáře)
  a hvězdičku odstraň.
- Odkaz na jinou stranu edice (hlavně na tabuli s mědirytinou): `[[id strany|text odkazu]]`, např.
  „K tomu viz `[[tab-08|druhou mědirytinu]]` {Kupfferblat}“. Funguje v `cs`, `popis` i v poznámkách; web
  z něj udělá proklik s náhledem obrázku. Do textu odkazu nepatří `{Termín}` ani `[^n]` (dej je za `]]`).
  U Lavatera se odkazy na mědirytiny označovaly skriptem `nastroje/archiv/odkazy_rytiny.py` (číslování tabulí viz
  jeho záhlaví), odkazy na čísla stran („Čti s. 5“, „str. 58–59“) skriptem `nastroje/archiv/odkazy_strany.py`
  (vzory pro jiné knihy, PRIDANI_KNIHY.md § 9); `over_strany.py` hlásí odkaz na neexistující stranu.
- Popis obrázku (`popis`): co vyobrazení ukazuje (postavy, zbraně, děj, krajina) a **přepis i překlad nápisů**
  a popisků v obrázku („nápis LANDS-KNECHT – lancknecht“). U erbu popiš štít a klenot, u portrétu koho zobrazuje.
- Nákresy, tabulky a vyobrazení převeď do srozumitelné textové podoby: u `obrazek` napiš `popis`, tabulky
  jako `tabulka`, výpočty šiků jako seznam nebo tabulku.

## 5. Stav strany
`chybi_original` → `chybi_preklad` → `prelozeno` → `zkontrolovano`. Kontrolor po kontrole nastaví `zkontrolovano`.

`stav: zkontrolovano` znamená strojovou kontrolu (agent kontrola-prekladu). Ruční kontrolu člověkem
zaznamenává samostatné pole **`overeno_clovekem`**:
- `false` = stranu zatím ověřil jen stroj; `true` = stranu prošel a schválil člověk (+ `overeno_datum`, volitelně `overeno_kdo`).
- Nastavuje se příkazem `python -I nastroje/overeno_clovekem.py knihy/<kniha> 001r 001v` (rozsah `001r..010v`
  v pořadí skenů – zápis `001r-010v` funguje jen tam, kde id stran samy pomlčku neobsahují; jméno `--kdo "…"`,
  zrušení `--zrusit`, přehled `--prehled`, porovnání s posledním commitem `--zmeny`).
- **Agenti (přepisovač, překladatel i kontrolor) toto pole nikdy nenastavují na `true` a nemažou ho.** Stranu, která má
  `overeno_clovekem: true`, agent **samostatně nikdy nepřepisuje ani neupravuje** – soubor ponechá nedotčený a případné
  nalezené nesrovnalosti pouze zapíše do sporných míst ve své zprávě (s citací a návrhem opravy pro rozhodnutí člověkem).
- **Ochranu hlídá otisk obsahu** `overeno_otisk` (bloky, poznámky, `sken_jinde`; počítá `nastroje/overeni.py`, zapisuje
  `overeno_clovekem.py`). `over_strany.py` hlásí každou změnu ověřené strany i ověřenou stranu bez otisku jako CHYBU,
  takže ji CI nepustí na web, a build ji do opravy nezobrazí jako ověřenou. Schválenou opravu člověk potvrdí novým
  ověřením (otisk se přepočítá); `--prehled` vypíše změněné ověřené strany, `--zmeny` porovná ověřené strany
  s posledním commitem (odhalí i zrušené ověření). Pole `overeno_*` agent nikdy nemění ani nemaže.

## 6. Pomůcky
- Text originálu po skenech v `knihy/<kniha>/zdroje/` (číslo souboru NNNN = `sken`), po řádcích – na kontrolu úplnosti:
  `ocr_bsb/NNNN.txt` (BSB), `ocr_erara/NNNN.txt` (e-rara; id stran v `ocr_erara/ids.tsv`), `ocr_ia/NNNN.txt`
  (Internet Archive – často slabší, ověřuj proti skenu), `dta/NNNN.txt` (ruční přepis Deutsches Textarchiv – přesný).
  Které zdroje kniha má, uvádí `zdroje/ZADANI_AGENTUM.md`; rukopisy a knihy bez OCR se přepisují přímo ze skenu.
- Sken strany: adresa je v `knihy/<kniha>/kniha.yaml` → `sken.url_obrazek` (zástupné znaky `{sken5}` = číslo
  snímku doplněné na 5 číslic, `{sken4}` na 4, `{sirka}` = šířka v px, např. 1400). Pro BSB např.
  `https://api.digitale-sammlungen.de/iiif/image/v2/<bsb-id>_00043/full/1400,/0/default.jpg`.
  Stáhni `curl -s -o <scratchpad>/s43.jpg <url>` do vlastní podsložky scratchpadu a otevři nástrojem Read – použij
  při pochybnostech (čísla, termíny, nečitelné OCR); sporný detail si zvětši výřezem (`/x,y,w,h/1000,/0/…`).
  Je-li `url_obrazek` relativní cesta (`obrazky/sken-{sken4}.jpg`), jsou skeny uložené v knize
  (`knihy/<kniha>/obrazky/sken-NNNN.jpg`) – otevři soubor přímo.
- Zadání knihy: `knihy/<kniha>/zdroje/ZADANI_AGENTUM.md` (překlad) a `ZADANI_REVIZE.md` (korektura) – přečti
  před prací, mají přednost před výchozími hodnotami.
- Terminologie knihy: `python -I nastroje/glosar_io.py knihy/<kniha>` (§ 3).
- Kontrola souborů: `python -I nastroje/over_strany.py knihy/<kniha> 018r 018v …` (bez seznamu = všechny;
  `--prisne` = přísnější kontrola terminologie a chybějících výřezů obrázků jako v CI).
