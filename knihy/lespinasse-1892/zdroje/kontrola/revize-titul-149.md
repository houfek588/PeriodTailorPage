# Revize lespinasse-1892: titulní list, s. 68–80 (titul III), s. 143–149 (titul VIII, začátek)

Revidováno 21 stran: titul, 068–080, 143–149. Stav zůstává `prelozeno`, `overeno_clovekem: false`.
Kontrola: `python -I -X utf8 nastroje/over_strany.py knihy/lespinasse-1892 titul 068 … 080 143 … 149 --prisne`
vrací 21 stran, 0 chyb a 0 varování.

Originál (`de`) překladatelé opravili podle skenu. Při revizi jsem namátkově ověřil skeny 5, 80, 82, 87, 91 a 160
(titulní list, erb a úvod titulu III, čl. 1 se slovy „fazerans … cortisanes“, čl. 4/9 z roku 1557, dvousloupcový soupis
aktů na s. 79, výčet výrobků v čl. 12 z roku 1559). Text sedí. Členění bloků jsem neměnil, protože odpovídá tisku.

## Změny po stranách

| Strana | Změny |
|---|---|
| titul | „ŘEMESLNÍCI ZPRACOVÁVAJÍCÍ KOVY“ → „KOVODĚLNÍCI“ (*ouvriers en métaux*). Letopočet jetonu 1588 je ve skenu čitelný, poznámka upřesněna. |
| 068 | *ouvriers* → dělníci (2×). *poinçons* → razidla {poinçons} místo „(puncy)“. Věta o hřivně přeložena přesněji: „Hřivna {marc} tohoto zlata měla vážit 8 uncí“. Stylistická úprava první věty odstavce o jakosti kovů. |
| 069 | „Cena řemesla“ → „Poplatky za přijetí do řemesla {prix du métier}“. *bureau* → úřadovna (místo „kancelář“). *communaulté* → cech (místo „pospolitost“). |
| 070 | *frisons* → frizé (místo „frizony“). *cortisanes* → kartisány, protože jde o tvar *cartisanes*. Poznámka přepsána, jako neurčené zůstávají jen *fazerans*. Opravena formulace o pleonastické negaci. |
| 071 | Gramatika: „jakékoli jiní nositelé“ → „jacíkoli jiní nositelé“. Doslovné „aby se k nim dalo uchýlit“ (*avoir recours*) → „aby je bylo možné nahlédnout [a porovnat]“. |
| 072 | *ouvriers* → dělníci (2×). |
| 073 | Opraveno, kdo uchazeče přijímá: přijímá ho prokurátor, ne Châtelet. Čl. 18: *enfans* → děti (místo „synové“). Čl. 19 špatně vykládal *sauf que*: místo „ledaže by … mohli“ nyní „ale … smějí najmout dalšího“. Stylistická úprava trestní formule v čl. 16. |
| 074 | *batteurs et autres ouvriers d'or* → „tepače a jiné dělníky zpracovávající zlato“. Vynechávky editora „…“ sjednoceny podle sv. III (viz níže). |
| 075 | „aby byli spravováni podle ediktu“ → „aby jejich řemeslo bylo upraveno podle ediktu“. *avoir recours* opraveno jako na s. 71. *enfans* → děti. |
| 076 | Navázáno na s. 75: „které se budou povinny učit“. Opraven *sauf que* stejně jako na s. 73. |
| 077 | Zkratka titulu *Mes* už není v `{…}` jako termín, nově „pány (Mes)“. |
| 078 | Jen vynechávky. |
| 079 | *auroient affecté de prendre* → „si úmyslně přisvojili“ (dříve „okázale přijali“). Nová poznámka 2 k rozporu *fileurs d'or* (text nálezu) × *tireur d'or* (poznámka editora). |
| 080 | *frais de bureau* → výlohy úřadovny. Opraveno pořadí značek poznámek: [^3] a [^4] byly v textu prohozené, poznámky jsou přečíslované. |
| 143 | *glands* → žaludy (2×). *ouvriers* → dělníci (3×). |
| 144 | *glands* → žaludy. *ouvriers* → dělníci (4×). Poznámka o *moule / gland* upravena. Gramatika věty o odsouzení k zaplacení sta liber. „byli s ním odmítnuti“ → „byli se svým odporem odmítnuti“. |
| 145 | *brodeurs-chasubliers* → vyšívači a výrobci kasulí (místo „ornátů“). „cechovní úřadovna“ → „úřadovna {bureau}“. *ouvriers* → dělníci. *maître ouvrier* → pracující mistr. |
| 146 | {lieutenant de la prevosté de Paris} → {prevosté de Paris}: odkaz ve tvaru *lieutenant* by mířil na heslo „policejní lieutenant“, což je věcně chybně (r. 1559). *ouvriers* → dělníci (2×). |
| 147 | Beze změn (text i terminologie v pořádku). |
| 148 | *cordelières* → uzlové šňůry. *glandz* → žaludy. *ouvriers* → dělníci. Poznámka 6 o tkalcovských technikách přeformulována. |
| 149 | Poznámka o *or de masse / de Paris / de bassin* přepsána. Dříve tvrdila „podřadné zlato“, což odporuje editorovi: ten na s. 164, pozn. 3 řadí *or de masse et de bassin* ke zlatu dobré jakosti a výrazy označuje za nejasné. Nová poznámka uvádí obě interpretace. |

**Vynechávky:** editorovy tečky („.....“) jsou podle vzoru sv. III a sousední s. 150 nově „…“ bez hranatých závorek
(074, 075, 077, 078). Na konci bloku zůstává „[…]“ (074, čl. 28), stejně jako ve sv. III. Validátor by jinak
holé „…“ na konci bloku hlásil jako hranici strany.

**Sjednocení podle ZADANI_REVIZE (grep přes všech 21 stran):**
- *gardes* jsou všude strážci (075, 077, 078), *jurés* přísežní.
- Nikde nezůstal „ornát“, „kantilka“, „kartizána“, „šňůrový pás“, „bodec“ ani „vycpávka“.
- *glands* jsou žaludy.
- *ouvrier(s)* jsou v `cs` dělníci. „Řemeslník“ zůstal jen ve vysvětlujících poznámkách, kde nepřekládá *ouvrier*.
- *bureau* je úřadovna. „Kancelář“ zůstává jen pro *greffe* (soudní kancelář) a *chambre du procureur*.

## Rozhodnutá sporná místa ze zpráv překladatelů

- **fazerans, cortisanes** (070): *cortisanes* je tvar *cartisanes*, tedy kartisány. U *fazerans* se nepodařilo určit, co znamenají. V textu zůstávají „fazerany“, poznámka to uvádí.
- **statuz = úřad** (072, čl. 13): výklad „ztráta jejich úřadu“ ponechán, poznámka zůstává. Nejistota je malá, protože kontext (trest přísežných) to podporuje.
- **poinçon**: razidlo s `{poinçons}` podle nového glosáře.
- **Rozpor 4 × 2 přísežní** (077), **starý styl datace** (075) a **chybějící závorka** (078): poznámky stran ponechány.
- **fileurs × tireur d'or** (079): doplněna poznámka.
- **Letopočet jetonu** (titul): ve skenu je jasně 1588.
- **glands / cartisannes / cordelières** (143–148): sjednoceno na žaludy, kartisány a uzlové šňůry.
- **lieutenant civil**: v glosáři už je samostatné heslo „civilní lieutenant“. Na s. 146 je *lieutenant de la prevosté* (bez *civil*), proto je přeložen „lieutenant pařížského prévôtství“ s odkazem jen na *prevosté*.
- **or de masse / de Paris / de bassin** (149): viz poznámka strany výše.

## Sporná místa k rozhodnutí člověkem

1. **„fazerans“** (070, čl. 1 z r. 1551): „bien ouvré et mis en euvre de canetilles, fazerans, frisons et frisures et
   cortisanes“. Návrh: ponechat „fazerany {fazerans}“ s poznámkou. Pokud se najde doklad, pravděpodobně jde o druh
   kadeřavého či vinutého drátku.
2. **„statuz“** (072, čl. 13): „sous peyne de privation de leurs statuz“. Překlad „pod trestem ztráty jejich úřadu“.
   Alternativa je doslovné „ztráty jejich stanov“, která nedává smysl.
3. **„petit cœur et praticque“** (148, čl. 12): překlad „,malou duši‘ a ,praktiku‘ {petit cœur et praticque}“. Jde
   o názvy druhů šňůr, jejichž podobu se nepodařilo zjistit.
4. **„prix du métier“** (069): nově „Poplatky za přijetí do řemesla“. Je potřeba ověřit, zda se ve sv. III neužívá
   jiný ustálený překlad (grep tam nic nenašel).
5. **„kancelář“ × „komora“ pro *chambre du procureur*** (070 „v komoře našeho prokurátora“, 147 „v kanceláři
   královského prokurátora“). Obojí je správně a ZADANI_REVIZE se toho netýká. Pro jednotnost bych navrhoval
   „kancelář“, ale ponechal jsem obojí podle kontextu (*chambre du mestier* = komora řemesla).
6. **„jurés et gardes“ s počtem přísežných** (075–078): rozpor je v předloze, poznámka na s. 77 to vysvětluje.

## Návrhy do glosáře

| id | cs | fr tvary | kategorie | pozn. |
|---|---|---|---|---|
| zalud | žalud | gland, glands, glandz | výrobek | střapec nebo přívěsek s hlavičkou tvaru žaludu (podle ROZHODNUTÍ PO PŘEKLADU). V glosáři zatím chybí, takže `{glands}` nemá odkaz. |
| kartisana | kartisána | cartisane, cartisanne, cartisannes, cortisanes | materiál | proužek pergamenu či kartonu ovinutý kovovou nebo hedvábnou nití |
| kanetila | kanetila | cannetille, canetille, canetilles, cannetilles | materiál | spirálka z jemného drátu |
| frize | frizé | frison, frisons | materiál | kadeřavá kovová nit. *frisure(s)* = vlnky (případně samostatné heslo) |
| uzlova-snura | uzlová šňůra | cordelière, cordelières | výrobek | |
| galon | galon | galon, galons | výrobek | Nyní *galon* spadá pod heslo „prýmky“ (fr.yaml), ale kniha.yaml má galon = galon. Navrhuji tvar *galon* z hesla „prýmky“ vyjmout a založit samostatné heslo. |
| civka | cívka | bobine, bobines | nástroj | |
| tazene-zlato / predene-zlato | tažené zlato / předené zlato | or trait, trait, traits / or filé, or fillé, filés | materiál | podle ROZHODNUTÍ |
| predac-zlata | předač zlata | fileur d'or, fileurs d'or et d'argent | řemeslo | |
| zplostovac | zplošťovač | écacheur, escacheur, ecacheur | řemeslo | |
| mincovni-soud | mincovní soud | Cour des monnaies, Cour des monnoyes | instituce | |
| ryzost | ryzost | titre, tiltre | míra | |
| hrivna | hřivna | marc, marcs, poids de marc | míra | pařížská hřivna asi 244,75 g |
| zkouska-ryzosti | zkouška ryzosti | essay, essai | postup | |
| prymkarstvi | prýmkařské zboží / prýmkařství | passementerie | řemeslo | |
| bambule | bambule | houppe, houppes | výrobek | |
| filozel | filozel | filoselle, filozelle, filozelles | materiál | |
| sajeta | sajeta | sayette, sayettes | materiál | |
| jadro-knofliku | jádro (knoflíku) | moule, moules | výrobek | |

**Úprava stávajícího hesla:** „policejní lieutenant“ má mezi tvary holé *lieutenant*. V listinách 16. století (např.
*lieutenant de la prevosté*) tak `{…}` míří na nesprávné heslo. Navrhuji holé *lieutenant* z tvarů vyřadit.

## Osoby a místa pro rejstřík

**Osoby:**
- Étienne Boileau
- Antoine (Anthoine) des Essars, civilní lieutenant 1551
- Jindřich II., Jindřich III., Jindřich IV., Karel IX., Ludvík XIII., Ludvík XIV.
- Pierre Alligret a Sebastien de Riberolles, generální radové mincovního soudu 1557
- Charles Huguier, tiskař 1720
- Pierre de Lalun mladší
- Louis Phélypeaux de Pontchartrain
- Martin de Bragelonge (Bragelonne)
- Antoine du Prat
- Guillaume Thibout
- D'Hozier
- Savary
- Rondonneau
- sv. Eligius (Éloi), sv. Ludvík

**Místa:** Paříž (Châtelet, Nový Châtelet, ulice Saint-Denis, Saint-Sauveur, Saint-Martin-des-Champs, ulice Aumaire),
Fontainebleau, Versailles, Villers-Cotterêts, Corbie, Lyon, Kypr, Florencie, Alençon.
