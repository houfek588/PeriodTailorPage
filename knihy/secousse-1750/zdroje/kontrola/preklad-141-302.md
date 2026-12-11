# Zpráva překladatele – secousse-1750, s. 141–145 a 297–302

Strany 141, 142, 143, 144, 145, 297, 298, 299, 300, 301 a 302 jsem přepsal ze skenů (`raw/skeny-secousse/sken-0166…0170, 0322…0327`,
čteno po pruzích a výřezech, pomocné OCR jen jako vodítko) a přeložil. Všechny mají `stav: prelozeno`,
`overeno_clovekem: false`. Kontrola `over_strany.py … --prisne` hlásí 0 CHYB. Zbývající varování jsou jen „nepoměr délek“
u krátkých marginálních glos, kde překlad uvádí v hranatých závorkách i glosované slovo.

## Obsah
- **s. 141–145 – (c) Řád pro řemeslníky, kteří vyrábějí česla, v Rouenu.** Karel VI. potvrzuje listinu
  bailliho Jehana de la Tuille (Rouen, 14. 8. 1397). Do ní je vložen královský mandát z 8. 8. 1397 se 17 články
  (kůže a dřevo česel, starý a nový drát, učni, svátky, značky, spalování vadných česel u Staré věže, volba
  čtyř bezúhonných mužů za strážce). Následuje provedení bailliho: jmenný seznam mistrů, opakované články 3, 8, 12,
  13, 15 a 17 se změnami a pečeť bailliagu. Listinu uzavírá královské potvrzení z 30. 8. 1397 (CHALIGANT).
- **s. 297–301 – (a) Potvrzení řádu tkalců plátna v Rouenu.** Karel VI. 16. 10. 1398 potvrzuje řád
  bailliho z 30. 5. 1398. Řád má 17 článků: zkouška a přijetí mistra, vstupní poplatek (hanse), přísaha, nitěnky,
  paprsky a míra Boujon, zákaz noční práce, šíře pláten a ubrousků, učni, sirotci po mistrech, zpronevěra příze,
  snování, svátky, váha a loket, najatí tovaryši a volba a pravomoc čtyř přísežných strážců.
- **s. 301–302 – (a) Povolení pařížským nohavičkářům prodávat nohavice opatřené tkanicemi a řemínky.**
  Jde o vidimus prévôta Jehana de Foleville. Obsahuje královský mandát z 23. 10. 1398 (J. DE CRESPY) a jeho provedení
  na soudu Châteletu 5. 11. 1398.

## Hranice listin (ověřeno na skenu)
- s. 141: vynechán konec latinské listiny pro Cluny, její poznámky a tabulka variant. Začíná se nadpisem
  „(c) Règlement pour les Ouvriers qui font des Cardes…“. V tisku je odkaz **(c)**, ne (a), a tak je to ponecháno.
- s. 145: listina končí podpisem CHALIGANT. Pod ním je typografická vinětka (ornament), kterou jsem nezaložil jako
  obrázek. Případný výřez ať zváží správce.
- s. 297: vynechán konec listiny o pokutách Châteletu (včetně „Collacion faicte aux Originaux“).
- s. 301: na jedné straně je konec listiny pro tkalce i začátek listiny pro nohavičkáře, oba texty jsou přepsány.
- s. 302: listina pro nohavičkáře končí datem 5. 11. 1398. Vynechána je následující listina o věnných statcích
  královny Blanky (nadpis, text, marginálie „à Paris, le 18. de Novembre 1398“ a poznámky (a), (b)).
- **Datum první listiny:** zadání uvádí „Juillet 1397“, ale toto datum v tisku patří předchozí listině pro Cluny.
  Marginální záhlaví listiny o česlech zní „à Paris, le 30. & le 8. d'Août 1397“ (mandát 8. 8., potvrzení
  „le pénultiéme jour d'Aoust“ = 30. 8. 1397). Vysvětluje to poznámka 1 na s. 141. **Doporučuji opravit v
  ZADANI_AGENTUM.md / kniha.yaml (podtitul, popis) červenec → srpen 1397.**

## Rozhodnutí o struktuře (k sjednocení s ostatními dávkami)
- Marginální mezititulky bez odkazového písmene („Suite des Lettres du Bailli de Rouen.“ s. 144, „Suitte des
  dernières Lettres de Charles VI.“ s. 145, „Suite des Lettres de Charles VI.“ s. 300) jsem dal jako samostatný
  odstavec **na místo, kde v okraji stojí**, tedy před odstavec, k němuž patří. Překlad začíná „[Na okraji:] …“.
- Datovací formule „Donné à Paris…“ hlavní (potvrzovací) listiny je samostatný odstavec (s. 145, 301), stejně jako
  „Par le Roy…“. Ve vložených listinách (mandát s. 144, listina bailliho s. 145 a 300, mandát s. 302) zůstává
  datum uvnitř odstavce, protože tak je i v sazbě.
- Druhý odstavec poznámky editora, sázený v tisku jako nový odstavec („Il y a à la page 273…“, s. 141; „Voyez
  ibid. sur le mot Fil…“, s. 142; „Avant ces Lettres, il y a…“, s. 301), je samostatný blok.

## Tiskové chyby a nejistá čtení
| strana | tisk | řešení |
|---|---|---|
| 143 | glosa ᵍ „…des Lettres du **Balli** de Rouen“ | ponecháno, poznámka 3 (tisková chyba za Bailli) |
| 144 | „**Robet** de Londemaire“ | ponecháno podle tisku (snad Robert) |
| 144 | „Gautier de **Sertigny**“ | editor sám glosuje „nom douteux“ |
| 144 | „Jean **Roenart**“, „Jehan **Besuquet**“, „Pierre le **Beautre**“ | čteno ze zvětšeného skenu, kurzíva je zřetelná |
| 299 | „vint **Soulz**“ (1. řádek čl. 4) | v tisku vypadá jako „Souiz“ (poškozené l), přepsáno „Soulz“ |
| 299 | „avoir **fait** toilles“ (čl. 8) | v tisku poškozené „fai·“, doplněno „fait“ |
| 299 | marginální záhlaví „d'Octobre **1392**“ | tisková chyba za 1398; záhlaví se na dalších stranách nepřepisuje, proto bez poznámky |
| 298 | „Loyc de Aureville“, „Guillaume du Bristoursel“, „Frosmont le Fevre“ | čteno ze zvětšeného skenu |
| 301 | „Eliot **Burgevin**“ (2×) | OCR čte poprvé „Bargevin“, na skenu je v obou místech spíše „Burgevin“ |
| 301 | pozn. (c) „un **espèce** de bouton“ | ponecháno podle tisku (za „une espèce“) |
| 302 | „jour **dOctobre**“ | ponecháno bez apostrofu, jak je v tisku |

## Sporná místa překladu
- **s. 299, čl. 6** – „lichier fors de blanc estaim sans sain & aux lames qui sont du Boujon … pourra avoir sa lame
  refachon jusques à la moitié … sans coulleur“. Editor (pozn. s. 297) přiznává, že některé výrazy nenašel.
  Překlad „navádět [osnovu] {lichier} … bílou česanou přízí {estaim} bez tuku {sain} a do paprsků {lames} …
  upravit {refachon} … bez podvodu {sans coulleur}“ je jen pravděpodobný a vysvětluje ho poznámka 1. Doporučuji odbornou kontrolu
  (dějiny tkalcovství).
- **s. 299–300, čl. 13** – „entreprendre à faire aucune œuvre … s'il ne l'a ourdie“. Podle výkladu editora
  (pozn. (c) s. 300) jde o převzetí rozdělané práce k dokončení, proto překlad zní „převzít k dokončení“.
- **s. 301, pozn. (b)** – editor vykládá „Chausses“ jako „Bas“ (punčochy). V textu listiny jsem podle kniha.yaml
  a glosáře ponechal „nohavice“, v poznámce editora je „Bas“ přeloženo jako „punčochy“.
- **s. 142, čl. 1** – „les cardes rivetées du cuir de quoy laditte assiete sera“ (věta bez slovesa). Překlad:
  „česla [budou] přinýtována kůží, z níž bude onen podklad“. Editor odkazuje na výklad ve sv. 6, s. 273.
- **s. 142 a 145, „Gardes“** – glosář řadí „gardes“ pod heslo *přísežný*, kniha.yaml ale uvádí Gardes = strážci.
  Použil jsem „strážci {Gardes}“ (kniha.yaml má přednost), pro „Jurez“ jsem použil „přísežní“.
- **„Lieutenant“** – glosář má jen *policejní lieutenant*. U bailliho a prévôta jsem překládal „zástupce“ bez
  `{…}` a „Lieutenant général“ jako „generální zástupce“.
- **s. 143, čl. 13** – „à la vielle tour ou marché“: „ou“ = „en le“, tj. „u Staré věže na tržišti“ (rouenská
  Vieille Tour; poznámka 2).
- **s. 300, čl. 17** – glosa „Cet article paroît inutile“ se týká členu „le“ (le rapporteront), proto „Tento člen
  se zdá nadbytečný [le]“.

## Návrhy do glosáře (fr → cs)
| id | cs | tvary (fr) | kategorie | pozn. |
|---|---|---|---|---|
| ceslo | česlo (mykadlo) | carde, cardes | nástroj | deska s koženým podkladem a drátěnými zuby k česání vlny |
| vyroba-cesel | výroba česel | carderie | řemeslo | v Rouenu 1377 a 1397 |
| strazce | strážce (cechu) | garde, gardes | úřad | řeší rozpor s heslem *přísežný* (gardes); kniha.yaml uvádí „strážci“ |
| zastupce | zástupce (bailliho, prévôta) | lieutenant, lieutenant général | úřad | odlišit od *policejní lieutenant* (18. stol.) |
| vstupni-poplatek | vstupní poplatek (hanse) | hanse, hansse, hanlse | cech | platil nový mistr při vstupu do řemesla |
| tkadlec-platna | tkadlec plátna | tisserant en linge, tisserans en linge | řemeslo | kniha.yaml už uvádí, glosář zatím ne |
| tkani-platna | tkaní plátna | tistre en linge | řemeslo | |
| snovat | snovat (osnovu) | ourdir, ourdie | technika | podle Savaryho: připravit nitě osnovy |
| osnova | osnova | cheanne, cheannes | technika | „cheannes de fil“ |
| paprsek | paprsek (brdo) | lame, lames | tkalcovství | nejisté, viz s. 299 |
| boujon | Boujon (rouenská míra šíře) | boujon | míra | úředníci *boujonneurs* |
| ubrousek | ubrousek | doublier, doubliers | textil | podle editora (Borel) „serviettes“ |
| rucnik | ručník | touaille, touailles | textil | |
| tkanice | tkanice (s hroty) | aiguillette, aiguillettes | oděv | glosář má *tkanice* jen pro *lacet* |
| reminek | řemínek | laniere, lanieres, lanière | oděv | |
| uzlik | uzlík (k připnutí nohavic) | nouet | oděv | podle editora uzel nebo knoflík na kalhotách |
| dilna-ouvreur | dílna | ouvreur, ouvreurs | dílna | doplnit tvar k heslu *dílna*; „ouvreur“ = ouvroir (glosa editora) |
| prestupky | přestupky | mesprenture, mesprentures | právo | v glosáři už je, jen potvrzuji |
| soudni-pecet | velká soudní pečeť | grant Séel aux Causes | listina | |
| soudni-sin | soudní síň (cohue) | cohue | místo | normandské označení soudní síně |

## Osoby a místa pro rejstřík
- **Panovníci a úředníci:** Karel VI.; Karel V. (listina z 7/1377); Jehan de la Tuille, bailli rouenský a
  gisorský; Jehan, pán z Foleville, správce pařížského prévôtství; Nicolas Leconte (prokurátor) a Thomas Poingnant
  (advokát a rada), Rouen; Guillaume Blancbaston, generální zástupce bailliho; sekretáři CHALIGANT a J. de Crespy.
- **Výrobci česel, Rouen 1397:** Clairot Thierry, Jean Dumesnil, Guillaume Massis, Robet de Londemaire (strážci);
  Guillaume le Cauchoiz, Jean Legouge, Gautier de Sertigny, Jehan Oscurre, Robin Helluin, Guillaume le Roux,
  Jehan Lisse, Jean Asselin, Jean Oursel, Michel Morel, Jean Roenart, Rogier Desquenes, Thomas de Baucorne,
  Colin Petit-Roy, Jean de Rue, Pierre Eude, Guillot le Cauchois, Michel Helluin, Arnoulet le Carbonier, Guillaume
  Lisse, Jourdain le Comte, Jehan de la Mare, Pierre le Beautre, Thomas le Conte, Jehan Besuquet, Guillaume Dupré.
- **Tkalci plátna, Rouen 1398:** Jehan Pinel, Raoul le Chandelier, Ricart aux Buefz, Guillaume du Bristoursel,
  Robin Porquet, Loyc de Aureville, Maciot Bannier, Guillaume Ymbert, Frosmont le Fevre, Ricart Guillebert, Ricart
  Taillot, Estienne Nouel, Jehan Blondel, Jehan Girault, Raoul Marc, Jehan le Marchant, Guillaume le Mire, Jehan
  Courtaille, Jehan Des Essars, Jehan Du Roual, Colin le Vavasseur, Guillaume Adam, Robert Terrien, Jehan Doullon,
  Jaquet le Conte, Michaut Trenchant, Vincent le Normant, Michault Du Montihart, Jehan de Grigny, Rogier Manessier.
- **Nohavičkáři, Paříž 1398:** Girart Megret, Jehan Hardou, Geuffrin Hervieu, Olivier Fouques, Estienne le Goux,
  Eliot Burgevin.
- **Místa:** Rouen (hrad a jeho „petite Cohue“, Vieille Tour, předměstský okrsek, vikomtství); Gisors; Paříž
  (Châtelet).
- **Literatura citovaná editorem:** Trésor des Chartres, Reg. 152 a 153; Livre Rouge vieil du Châtelet; Savary,
  Dict. du Commerce; Borel, Trésor.
