# Překlad s. 507–515 (secousse-1750)

Přepsáno ze skenů `raw/skeny-secousse/sken-0532–0534, 0538–0540.png` (pomocné OCR jen k orientaci) a přeloženo.
Kontrola `over_strany.py … --prisne`: 0 chyb. Zbylá varování jsou jen „nepoměr délek“ u krátkých marginálních
glos, kde je v překladu navíc glosované slovo v hranatých závorkách.

## Přehled stran

| strana | stav | obsah |
|---|---|---|
| 507 | prelozeno | Nadpis listiny (a), marginální záhlaví (duben 1402), úvodní formule Karla VI. Listina bailliho Hue de Doncquerre: postřihači žádají o úpravu starých stanov, které vydali starostové a pairové Rouenu a potvrdil bailli Guy Chrestien. Výčet 43 mistrů. Čl. 1–2 a začátek čl. 3. Glosy a–o, poznámka (a). |
| 508 | prelozeno | Konec čl. 3 a čl. 4–11: zákaz práce o svátcích, otevření dílny, učni a tovaryši (alloué), zákaz najímat se na náměstí, stejnoměrné postřihování, zákaz lisovat sukno mezi prkny, postřihovat jen namočené a sražené sukno. Glosy a–g, poznámky (b)–(d). |
| 509 | prelozeno | Čl. 12–13, závěr listiny bailliho (30. 3. 1402). Pak marginálie „Suite des Lettres de Charles VI.“, královo potvrzení s opakovaným výčtem jmen, datace (duben 1402) a podpis MAULONE. Glosy a–g. Listina tu končí, za ní je jen vinětka. |
| 513 | prelozeno | Nadpis listiny pro valcháře a česače v Lormoye, záhlaví (květen 1402), začátek žádosti, tj. poplatky řemesla (mše, uvítání, otevření dílny, pohřby, svatby, svátek sv. Kříže). Glosy b–d, poznámky (a), (b). Nahoře konec listiny o daních (Aides) i s glosou „a Le Chancelier de France…“ vynechán. |
| 514 | prelozeno | Pokračování a konec listiny: peníze se propíjely, bailli Guillaume Mauterne je určil na mše, paramenta a svíce, ta listina se ztratila za válek a král úpravu potvrzuje. Datace (květen 1402), podpis J. BUDE. Glosy a–f. Dole začíná listina pro Chaumont sur Yonne (s výtahem článků a poznámkou), vynechána. |
| 515 | **beze změny (chybi_original, bloky: [])** | Viz níže: na straně není nic z vybrané listiny. |

## Vada v zadání a krajní strana 515 (k rozhodnutí)

Listina pro Lormoye **končí už na s. 514**: datace „Donné à Paris, ou moys de May…“, podpis „J. BUDE.“. Hned pod
ní na s. 514 začíná listina „(a) Confirmation des Lettres d'affranchissement accordées aux Habitans de Chaumont sur
Yonne & de Ville-blevin“ s výtahem článků (Sommaires 1–4) a poznámkou „(a) Trésor des Chartres, Registre 157.
Pièce XLIIII. [44.]“. **Strana 515 (sken 540) obsahuje jen pokračování listiny pro Chaumont:** výtah článků 4–14,
latinský text „KAROLUS, &c. …“ a poznámky (b)–(d) k místním jménům. Nic z ní k vybrané listině nepatří.

Stranu 515 jsem proto nechal nedotčenou (`stav: chybi_original`, `bloky: []`). Podle PRAVIDLA § 1 se prázdné
strany nezakládají. Navrhuji smazat `knihy/secousse-1750/strany/515.yaml` a v `kniha.yaml` opravit `rozsah` (513–514
místo 513–515) i `strany_poznamka` (krajní strana 514 místo 515). Stejně tak v tabulce `ZADANI_AGENTUM.md` opravit
„513–515“ na „513–514“. Soubory jsem podle zadání neměnil.

## Nejistá čtení a tiskové chyby (ponecháno podle tisku)

- **507, „partie du commuu & habitans“**: zjevná tisková chyba (obrácené n) za *commun*. Ponecháno, vysvětleno
  poznámkou [^1]. Přeloženo „pospolitosti“.
- **507, „sur-tout cu advis“**: ve skenu písmeno vypadá jako *c*, čteno *eu advis* (v této sazbě se *e* s přerušenou
  příčkou často podobá *c*).
- **507, „lesquelx nous eussent·requiz“**: tečka nebo hvězdička mezi slovy je skvrna, ne odkaz na glosu. Vynecháno.
- **507, glosa n „c'est-à-dire app. plier les draps.“**: „app.“ čtu jako zkratku *apparemment*, protože editor
  stejně zkracuje i na s. 514 (glosa c „appar. ornemens“). Přeloženo „to jest patrně skládat sukno“, poznámka [^2].
  Ve skenu je za „app“ tečka na účaří, ne spojovník.
- **508, „ou ᵉ feste comme en lisière“**: editor v glose opravuje na *faîte* („hřbet“). Přeloženo „na hřbetu“
  s poznámkou [^3]: patrně střed sukna, tj. přehyb na postřihovacím stole, proti kraji. Výklad je nejistý
  a editorovu poznámku ve 7. svazku (s. 286, pozn. b) jsem neověřoval.
- **508, čl. 9 „en aissier draps tondus à l'endroit“**: podle editorovy poznámky (b) „vkládat mezi prkna“ (lisovat).
  „à l'endroit“ přeloženo „na líci“.
- **508, čl. 11 „moullez & retraiz“**: podle editora (d) „namočené a sražené“.
- **509, „escriptures. que en toutes autres choses“**: v tisku tečka místo čárky. Ponecháno, v překladu je souvětí
  plynulé.
- **509, „ycelle Ordônnance“**: stříška nad *o* je ve skenu zřetelná. Ponecháno.
- **509, výčet jmen** se liší od s. 507 a editor odchylky glosuje jen zčásti: *Jehang Raoul* (tisková chyba za
  Jehan), *Duclos/Ducloz*, *Lonpain/Loncpain*, *Voudeville/Boudeville*, *Geffroy/Geffinet Guerard*,
  *Bergant/Bergaut*, *Lorent de la Vlastine / Lorens de la Vastine*, *Lomet/Lommet*, *Delinet / de Linet*. Glosa
  ᵇ „Il y a plus haut, Jean.“ se vztahuje k „Joachim Nepveu“ (na s. 507 je „Jehan Nepveu“), glosa ᵈ uvádí
  „Tibaut“, ačkoli na s. 507 stojí „Thibaut“. Vše ponecháno podle tisku, poznámka [^2] na s. 509.
- **509, marginálie „Suite des Lettres de Charles VI.“** (bez odkazového písmene) je samostatný blok před
  odstavcem s potvrzením („Lesquelles Lettres dessus transcriptes…“), tedy tam, kde stojí v tisku. Jde o strukturní
  mezititulek, ne o glosu, proto není zařazen mezi glosy.
- **509, datace „le pénultième jour de Mars, l'an … mil quatre cens & deux, après Pasques communiaux“**: 30. března
  1402. Velikonoce 1402 připadly na 26. 3., takže letopočet je stejný v obou stylech (poznámka [^1]).
- **513, „chascun d'iceulx qui n'est à ladicte Messe“**: OCR čte „eft a“, sken jasně ukazuje *n'est*.
- **514, „ne feussent reffusans“**: dlouhé ſ a f se ve skenu nedají bezpečně rozlišit. Čteno podle smyslu
  *reffusans* („odmítající“), ne *ressusans*.
- **514, glosa d „pûssent en donner“**: nad *o* v „donner“ je jen skvrna. Stříška v *pûssent* je zřetelná.
- **514, glosa e „les.“**: oprava tiskového nebo písařského „lui enfraindre“ na „les enfraindre“. V překladu „je“.

## Ověřeno ve skenu (výřezy)

Jména na s. 507 a 509 (celé výčty), všechny marginální glosy na s. 507, 508, 509, 513 a 514 (zvl. 507 a/n,
508 e, 509 g, 514 c/d), hranice listin na s. 509 (podpis MAULONE, vinětka, archová signatura Sss iij), 513 (linka
a nadpis nad listinou, glosa „a Le Chancelier…“ patří předchozí listině), 514 a 515 (konec listiny, začátek
listiny pro Chaumont), přiřazení poznámek: na s. 513 patří (a) i (b) k listině pro Lormoye, na s. 514 patří
poznámka (a) k listině pro Chaumont.

## Odkazy v edici

- 508, glosa b: „Voyez ci-dessus p. 338. Note (p).“ → `[[338|s. 338, pozn. (p)]]` (Ville de Loy = město, v němž je
  obec / commune). Proto „ville de Loy“ = „město s městským právem“.
- 508, pozn. (d): „page 336. Note (h)“ → `[[336|s. 336, pozn. (h)]]` (retrait).

## Návrhy do glosáře (fr → cs)

| id | cs | fr (tvary) | kategorie | pozn. |
|---|---|---|---|---|
| cesac | česač (sukna) | lanneur, laneur, lanneurs | řemeslo | Česal vlas sukna bodlákem (štětkou z bodláku) před postřihováním a sukno přitom namáčel (Secousse, s. 508, pozn. d). V kniha.yaml je, v glosáři chybí. |
| postrihovani | postřihovat (sukno) | tondre, tondre draps | činnost | Stříhat vyčesaný vlas sukna velkými nůžkami. K heslu postřihač. |
| najaty-tovarys | najatý tovaryš (alloué) | alloué | osoba | Podle Savaryho tovaryš, který se zaváže pracovat u mistra po určitou dobu. V Rouenu (1402) smí mistr mít jen jednoho učně a jednoho alloué. |
| moullez-retraiz | namočené a sražené (sukno) | moullez & retraiz, mouillez & retraits | úprava sukna | Sukno se před postřihem a prodejem na lokte namáčelo, aby se už nesráželo (Coutume de Tours, čl. 67). |
| ville-de-loy | město s městským právem | ville de Loy | správa | Podle Secoussa (s. 338, pozn. p) město, v němž je „Commune“. |
| baston | bratrská hůl | baston, bâton de confrérie | bratrstvo | Průvodní hůl bratrstva se soškou patrona. Doplněk k heslu bratrstvo / korouhev. |
| pers | pairové (městská rada) | Pers, Pairs | správa | „Maires & Pers“ v Rouenu. V kniha.yaml je, v glosáři chybí. |
| ouvrouer (rozšíření) | dílna | lever ouvrouer, tenir ouvrouer | | K heslu dílna doplnit vazbu „lever ouvrouer“ = otevřít dílnu (glosa: ouvroir, boutique). |

Případně též *Justice* = soud (úřad), *Scel aux Causes* = pečeť pro soudní věci, *gouverneurs du mestier* = správci
řemesla. V textu jsou ve `{…}` bez hesla.

## Osoby a místa pro rejstřík

- **Osoby:** Hue, sire de Doncquerre (rytíř, královský komoří, bailli v Rouenu); Guy Chrestien (dřívější bailli
  v Rouenu); Guillaume Mauterne (bailli v Mantes, Nogent-le-Roi, Anet, Bréval a Montchauvet); sekretáři Maulone
  a J. Bude; Du Moulin (Charles Dumoulin, komentátor Coutume de Tours); Savary (Dictionnaire du Commerce);
  43 rouenských mistrů postřihačů jmenovaných na s. 507 a 509 (Vinnet de Saint Denis … Jaquet le Tailleur).
- **Místa:** Rouen (a jeho banlieue); Lormoye / Lourmoye (editor: Lormoye v Beauce, diecéze a élection Chartres,
  dnes patrně Lormaye u Nogent-le-Roi), kostel svatého Jana v Lormoye; Mante (Mantes), Nogent le Roy, Anet,
  Breval, Montchauvet; Tours (Coutume de Tours).
