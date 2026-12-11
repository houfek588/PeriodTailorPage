# Překlad secousse-1750, s. 384–389

Přepis ze skenů `raw/skeny-secousse/sken-0409` až `sken-0414`, čtených po pěti pruzích a se zvětšenými výřezy u sporných míst. Pomocné OCR posloužilo jen ke kontrole. Ověření: `over_strany.py … --prisne` – 0 chyb. Všech 11 varování se týká poměru délek CS/DE u krátkých marginálních glos: překlad obsahuje i glosované slovo v hranatých závorkách, jak určuje kniha.yaml.

## Přehled stran

- **384** – horní část strany (konec darování Château-Thierry vévodovi orleánskému, podpis DERIAN, glosa „d Le Chancelier…“) je vynechána. Na straně je nadpis „(a) Statuts pour les Tailleurs de la Ville de Troyes.“, marginální záhlaví (Karel VI., Paříž, květen 1400) a královský úvod („CHARLES, &c. … Nous avoir veues les Lettres de Nicolas Vigier…“). Následuje začátek vložené listiny Nicolase Vigiera, zástupce bailliho v Troyes Loyse de Thignonville. K tomu poznámka (a): pramen a sdělení editora, že některé názvy oděvů a krejčovské výrazy se mu nepodařilo objasnit.
- **385** – šiči, jupkaři a kabátcáři z Troyes přicházejí s žádostí, protože ve městě dosud nejsou prohlížitelé ani stanovy. Následuje úvod nařízení s 50 jmény řemeslníků a články 1–2: volba čtyř mistrů v neděli po Stětí sv. Jana Křtitele, přísaha před baillim, přítomnost královského soudního sluhy; poplatek 40 sou tourských za zahájení samostatného řemesla, z toho 20 na bratrstvo a pondělní mši v kostele Svatého Ducha a 20 mistrům; synové místních mistrů jsou osvobozeni. Pak začátek čl. 3, glosy a–c a poznámka (b) Gipponniers.
- **386** – čl. 3: tajná práce bez zkoušky se trestá 10 sou, při opakování dvojnásobně. Čl. 4: učni. Čl. 5: nezpůsobilí majitelé dílen, náhrada za zkažené oděvy podle odhadu mistrů. Čl. 6: výroční slavnost, svíce od bâtonniera (tři na libru, 2 sou 6 denárů za kus), procesí do kostela Svatého Ducha, pokuta 5 sou. Začátek čl. 7, glosy a–g a poznámka (c) Bastonnier.
- **387** – konec čl. 7 (poctivé zacházení se svěřenými látkami). Čl. 8–11 se týkají vycpávek jupek a jak: stará bavlna a koudel, hedvábný odpad, vrstvy plátna, nejméně 2 libry vycpávky, povinnost oznámit kupci materiál. Dále kalandrované a boucassinované plátno a zákaz vlny a nehedvábného odpadu pod trestem spálení. Začátek čl. 12 (počet vrstev plátna podle druhu jaky: 5 u hedvábných, 4 u bukramových, 3 u barchetových; 4 libry vycpávky), glosy a–i a poznámky (d) Estouffes, (e) Estouffes, (f) Bourres, (g) Calendrée.
- **388** – konec čl. 12 a čl. 13–19: vlna jen spředená a s označením na límci; rub jupek od pasu dolů podšitý dvěma plátny; vycpávky jen nové, celé z bavlny nebo celé z odpadu; práce na zakázku a v domech zákazníků i bez zkoušky; tresty za neposlušnost; povinná účast na svatbách a pohřbech mistrů (10 denárů); hlášení pokut prévôtovi; výklad nejasností. Glosy a–f a poznámka (h) Et ailleurs.
- **389** – konec čl. 19 (pokladnice na tři klíče, účty bâtonniera a mistrů) a závěr Vigierovy listiny s datem v Troyes 19. 9. 1399. Pak marginální záhlaví „Suite des Lettres de Charles VI.“, královské potvrzení, „Donné à Paris, ou mois de May, l'an de grace mil CCCC. & de nostre Regne le XXIᵉ.“ a „Par le Roy, à la relacion du Conseil. JA. REMON.“. Glosy a–b.

## Hranice listiny a struktura

- **s. 389: listina pro Romans na této straně nezačíná.** Pod podpisem JA. REMON je jen vinětka (trojice lilií) a signatura „Ccc iij“; ověřeno ve skenu 0414 (dolní pruh). Listina pro Romans tedy začíná až na s. 390. Text, který by bylo třeba vynechat, na s. 389 není. Doporučuji opravit tabulku v ZADANI_AGENTUM.md.
- Vinětku na konci listiny (s. 389) jsem jako blok `obrazek` nezakládal. Je to typografická ozdoba, ne vyobrazení.
- Marginální záhlaví **„Suite des Lettres de Charles VI.“** (s. 389) jsem zapsal jako samostatný `odstavec` před královské potvrzení, stejně jako v dávce 339–344.
- „Donné à Paris…“ stojí v sazbě uvnitř závěrečného odstavce. Podle kniha.yaml jsem ho oddělil do samostatného bloku.
- Poznámka (a) na s. 384 má v pravém sloupci druhý odstavec („Il y a dans ces Lettres des noms d'habillemens…“). Zapsal jsem ho jako samostatný blok za „(a) Trésor des Chartres…“. Stejně je v poznámce (g) na s. 387 samostatně zapsán odstavec „La Toile boucassinée…“.
- Poznámka (e) na s. 387 přechází z levého do pravého sloupce; je spojena do jednoho bloku.

## Nejistá čtení a tiskové chyby

- **s. 385** „plureurs personnes“ – tisková chyba, editor glosuje „plusieurs“; ponecháno.
- **s. 385** „Thevenin Maron, de Bourgongne,“ – čárka je v tisku. Zda jde o jednu osobu (Thevenin Maron z Burgundska), nebo o dvě, nelze rozhodnout; ponecháno podle tisku.
- **s. 385** „Et Premiers.“ (ne Premierement) – tak v tisku.
- **s. 385** „& ᶜ net illec“ – tisková chyba za *nez* (narození), editor odkazuje na čl. 4; v čl. 4 (s. 386) skutečně stojí „nez en icelle“.
- **s. 386** „pour deffuir & estre exemps“ – čtení podle skenu jisté. Vykládám jako *défuir* (uniknout, vyhnout se), vysvětleno poznámkou.
- **s. 386** „bien fais & suffisans“ – v tisku „suffisans“, jinde „souffisans“; ponecháno.
- **s. 386** „…leur depputera; à laquelle Messe…“ – OCR čte „&“, ve skenu je „à“.
- **s. 387** „escroes de soie ou de cendalx“ – ověřeno výřezem. *Escroe* = odstřižek, proužek; přeloženo „odstřižky hedvábí či cendálu“.
- **s. 387** „deux ᵉ lievres d'estouffes“ – tisková chyba (registru), editor opravuje na *livres*.
- **s. 387** „Que aucun desdiz ouvriers“ – v tisku tvar podobný „deldiz“ (poškozené ſ); přepsáno „desdiz“.
- **s. 387** čl. 12 končí „& si“ a pokračuje na s. 388 „seront tous lesdis jaques poins…“. „Si“ = „také, dále“, ne „jestliže“.
- **s. 388** „poins à part sur le baston“ – výklad nejistý (prošívání vycpávky napnuté na tyči či rámu?), vysvětleno poznámkou.
- **s. 388** „ouvrage trait de laine“ – nejasné. Přeloženo „výrobek vycpaný vlnou“, v poznámce uvedena alternativa.
- **s. 388** „aucuns refus ᵈ ou désobéissance“ – editor: „supp. font“ (chybí sloveso). Přeloženo „kdyby se někdo zdráhal nebo byl neposlušný“.
- **s. 388** „obculté“, „tuchans“ – tak v tisku (editor glosuje obscurité, touchant).
- **s. 388** „le corp-“ – poškozené písmeno, čteno „corps“.
- **s. 389** „Procureur.du Roy“ – tečka je skvrna nebo vada tisku, vynechána.
- **s. 389** „& en ce ᵇ sçussent les gardent“ – editor považuje slovo za porušené, snad *faisant*; překlad podle této opravy („a aby je přitom chránili“).
- **s. 389** „de nostre Regne le XXIᵉ“ – Karel VI. vládne od září 1380, květen 1400 je tedy 20. rok jeho vlády. Tak je datována i předchozí listina z téhož měsíce na s. 384 („le XXᵉ“). Ponecháno, vysvětleno poznámkou.
- **s. 389** datum Vigierovy listiny „le XIXᵉ jour du mois de Septembre, l'an mil CCC IIIIˣˣ & XIX“ = 19. 9. 1399 (při stylu počítání roku od Velikonoc jde rovněž o 1399).

## Terminologie a konflikty s glosářem

- **pourpointier**: kniha.yaml uvádí „kabátcář“, glosář (zaklad.yaml, id `kabatecnik`) „kabátečník“ s poznámkou o španělském *jubetero*. Podle pořadí platnosti (kniha.yaml má přednost) i podle zadání jsem použil **kabátcář {Pourpointiers}**. Doporučuji pro fr přidat knižní výjimku nebo sjednotit glosář.
- **Gipponniers** = jupkaři (kniha.yaml). Editor v pozn. (b) vykládá *gipon* jako *pourpoint* (kabátec), starodávný mužský oděv. Jupkaři tedy fakticky šili kabátce; výklad nese poznámka editora, termín jsem ponechal podle kniha.yaml. *Gippons* v článcích = jupky.
- **Estouffes** – podle editora (pozn. d) v čl. 7 = látky (étoffes), dále (pozn. e) = koudel (estoupes), „estouffes de soie“ = hedvábný odpad. Překládám v čl. 7 „látky“, v čl. 8–12 „koudel“. V čl. 9 a 12 jde ale zřejmě o vycpávkový materiál vůbec (koudel, odstřižky, bavlna); upozorňuje na to poznámka 4 na s. 387.
- **Bourres / bourre** = hedvábný odpad (pozn. f, kniha.yaml „bourre de soie = hedvábný odpad (buret)“). Bez přívlastku (čl. 11, 14) „odpad“: v čl. 11 se rozlišuje odpad hedvábný a nehedvábný.
- **Bastonnier** – ponecháno jako „bâtonnier“ podle editorova výkladu (pozn. c: nositel hole bratrstva, obvykle jeho představený).
- **Lieutenant (bailliho)** = zástupce (bez `{…}`, aby se neodkazovalo na glosářové heslo „policejní lieutenant“); vysvětleno poznámkou na s. 384.
- **Prévost de Troyes** = prévôt {Prévost} v Troyes. Glosářové heslo zní „pařížský prévôt“, navrhuji obecné „prévôt“.
- **Ouvriers** = řemeslníci (kniha.yaml); glosář má „dělník“.
- **jaques** = jaky (staročesky jaka, prošívaný kabátec); editor glosuje jen „sorte d'ancien habillement d'homme“.
- **varlés** = pacholci (glosář), glosa editora „compagnons“.

## Návrhy do glosáře (fr → cs)

| id | cs | fr (tvary) | kategorie | pozn. |
|---|---|---|---|---|
| jupkar | jupkař | gipponnier, gipponniers | remeslo | výrobce jupek (gipon/jupon); editor (Secousse VIII, 385, pozn. b): gipon = pourpoint, starodávný mužský oděv |
| jupka | jupka (gipon) | gippon, gippons, gipon | odev | krátký přiléhavý vycpávaný kabátec 14. stol.; ne pozdější sukně (*jupon*) – pozor na kolizi s heslem „sukně ← jupon“ |
| jaka | jaka | jaque, jaques, jacques | odev | prošívaný a vycpávaný kabátec, i jako lehká zbroj |
| kazajka | kazajka | jaquette, jaquettes | odev | krátký kabátek |
| koudel | koudel | estoupes, estouppes, estouffes | material | estouffes ve smyslu vycpávky (Secousse VIII, 387, pozn. e); v kniha.yaml je, v glosáři chybí |
| hedvabny-odpad | hedvábný odpad (buret) | bourre, bourres, bourre de soie | material | „soie de rebut & imparfaite“ (Savary) |
| kalandrovany | kalandrovaný (hlazený) | calendrée | uprava | protažený kalandrem kvůli lesku |
| boucassin | boucassin (druh bukramu) | boucassin, boucacin, boucassinée, bougarassin | material | naklížené, kalandrované a barvené plátno; editor: druh bukramu |
| cendal | cendál | cendal, cendalx | material | lehká hedvábná tkanina (sendál) |
| batonnier | bâtonnier | bastonnier, bâtonnier | cech | nositel hole bratrstva, obvykle jeho představený |
| odstrizek | odstřižek | retailles, escroes | material | glosář má *déchet, recoupe*; doplnit tvary |
| oděv | oděv (kus oděvu) | garnement, garnemens | odev | navrženo už v dávce 339–344 |
| prevot | prévôt | prévost (de Troyes) | urad | obecné heslo vedle „pařížský prévôt“ |
| lieutenant-bailliho | zástupce (bailliho) | lieutenant, lieuxtenans | urad | knižní výjimka proti „policejní lieutenant“ |
| kabatcar | kabátcář | pourpointier, pourpointiers | remeslo | sjednotit s kniha.yaml (glosář: kabátečník) |

## Osoby a místa pro rejstřík

- **Osoby:** Karel VI.; Loys de Thignonville, rytíř, bailli v Troyes; Nicolas Vigier, jeho zástupce; JA. Remon (královský sekretář); Humbert le Cousturier a dalších 49 řemeslníků jmenovaných na s. 385 (Jehan Belon, Pierre de Meaulx, … Perrinot Perreau); Symonnet le Renoillier (mistr, otec Colina); Du Cange, Borel, Savary (citovaní autoři).
- **Místa:** Troyes (město a předměstí, kostel Svatého Ducha / Saint Esperit), Paříž.
