# Zadání revize – loesch-1907

Revize přepisu a překladu po stranách. Závazné jsou `PRAVIDLA_PREKLADU.md`, `PROFIL_OBORU.md`, `poznamky_k_prekladu`
v `kniha.yaml` a `zdroje/ZADANI_AGENTUM.md` (struktura, marginálie, poznámky, krajní strany). Překladatelské zprávy jsou
v `zdroje/kontrola/preklad-*.md` – projdi u svých stran uvedená nejistá místa. Překládalo 11 agentů souběžně, hlavním
úkolem revize je proto vedle kontroly proti skenu **sjednocení** přepisu a terminologie podle tabulek níže.

## Co kontrolovat
1. **Přepis `de` proti skenu** (`raw/skeny-loesch/sken-NNNN.png`, NNNN = pole `sken`; čti ve 3 vodorovných pruzích,
   poznámky pod čarou zvětšené). Pracuj jen ve **vlastní podsložce scratchpadu** (sdílí ho více agentů) a u každého
   výřezu ověř číslo strany v živém záhlaví. Hlídej: vynechané nebo zdvojené řádky, ü/u/ii, ö/o, c/e, n/u, rn/m, čísla
   (data, částky, čísla listin a paragrafů), horní indexy poznámek a jejich přiřazení, hranice oddílů na krajních
   stranách (jiné řemeslo vynechat), čísla řádků z okraje (nemají být v textu), záhlaví stran a paty archů.
2. **Věrnost a plynulost `cs`**: posuny smyslu, vynechávky, negace, čísla, částky a data; formule listin; latinské
   pasáže přeložené. Datum v záhlaví listiny česky („31. srpna 1373“), svátky přeložené.
3. **Struktura**: nadpis oddílu = úroveň 1, záhlaví listiny = úroveň 2 (celé záhlaví jedním blokem), části listin
   („I.“, „II.“ s datem a obsahem) a mezititulky = úroveň 3; marginálie = samostatný odstavec před odstavcem, k němuž
   patří (je-li u nadpisu úrovně 3, stojí za ním); údaj o prameni = samostatný odstavec; poznámky pod čarou na konci
   strany (písmenné, pak číselné), každá zvlášť, začínají značkou z tisku. `pokracovani: true` jen u skutečně
   pokračujícího odstavce (ověř návaznost na sousední stranu i přes hranici dávek).
4. **Terminologie** podle tabulky níže a `kniha.yaml`; při prvním výskytu na straně termín z tisku ve `{…}`.
5. Po úpravách `python -I -X utf8 nastroje/over_strany.py knihy/loesch-1907 <id…> --prisne` → 0 chyb, pak
   `stav: zkontrolovano` (`overeno_clovekem` zůstává false).

## Sjednocení přepisu
| v tisku | přepis |
|---|---|
| u s nadepsaným kroužkem / malým o | ů (ne û, uͦ) |
| o s nadepsaným kroužkem | o̊ |
| i s nadepsaným e | iͤ; u s nadepsaným e: uͤ (jen je-li e ve skenu zřetelné, jinak bez znaménka) |
| libra (℔) | ℔ |
| svislá čára editora (konec řádku / folia v předloze) | ponech v `de`, v `cs` vynech |
| kurzíva editora | nevyznačuje se |

## Sjednocení termínů
| tisk | cs | pozn. |
|---|---|---|
| ampt, Amt | cech | lijnenampt = plátenický cech, sijdeampt = cech hedvábnic, wullenampt = cech tkalců vlny |
| amptzmeister, Amtsmeister | cechmistr | |
| broiderschaft, broderschaf, fraternitas | bratrstvo | broedere = bratři (členové) |
| verdient(e) broedere, magistri deserviti | vysloužilí bratři / mistři | bývalí cechmistři; unverdient = nevysloužilý |
| meisterknecht | stárek | |
| knecht; leirknecht; leirjunge; leirdochter | tovaryš (pacholek dle souvislosti); učeň; učeň; učednice | |
| meistersse, meisterssen | mistrová, mistrové (ženské cechy) | moene, moengin = učitelka (editor: Lehrmeisterin) |
| Gewandschneider, gewantsnider, Waitmenger, pannicida | kupec se suknem | |
| gewantsnit, snit, ze snede | prodej sukna na střih (na loket) | |
| Wollenweber, wullenwever; Gewandmacher | tkadlec vlny; soukeník | |
| Tuchscherer, schorre, scherre | postřihač sukna | |
| slichter; slichthuis | hladič sukna; hladírna | |
| zeuwer | upravovač sukna | podle editora (s. 495) |
| volre, voller, wollre | valchář | |
| verwer; roeder; blaeverver | barvíř; barvíř mořenou (na červeno); modrý barvíř | |
| weide, Waid; weidener | boryt; obchodník s borytem | |
| stricher, strijcher | měřič sukna | |
| underkeufer, ůndercoufere, mecheler | dohodce | underkouf, voringe = dohodné (zprostředkovatelský poplatek) |
| vurstender | prodejní zmocněnec | podle editora (s. 498) |
| keufer, keufersche | překupník, překupnice | |
| kremer, kremersche | kramář, kramářka | |
| gadem, gedeme, geddeme, cubicula | krám (kramy) | |
| halle; hallmeister | (soukenická) hala; správce haly | |
| zange; blij, blijen; blijer | plombovací kleště; olověná plomba, plombovat; plombovač | |
| zeichen | značka | |
| gezauwe, gezouwe | tkalcovský stav | |
| boisse, boesse, bruche, pene | pokuta | boisboich = kniha pokut, boissekiste = pokladnice pokut |
| assise, assijse | akcíza | |
| rentkamer; rentmeister | rentovní komora; rentmistr | |
| Wollküche | vlnařská kuchyně | |
| Rat; unse herren v. r. | rada; naši páni z rady | |
| Vierundvierziger | Čtyřicet čtyři | |
| gaffel | gaffel | |
| huismeister | správce domu | |
| bijgeswoiren, bigeswoirene | přísežní | |
| magister memoriarum | mistr pamětních knih | |
| Schreinsbuch | šrajnová kniha | |
| Schickung | komise | |
| paiment, paiement | platidlo | |
| mark, schillinc, pennink, gulden, albus, wijspennink | marka, šilink, peník, zlatý, bílý peník | oeverlensche gl. = rýnský zlatý |
| elle; loet | loket; lot | |
| hoisen, haesin; hoismecher | nohavice; nohavičkář | glosář: nohavice, nohavickar |
| kotzen | houně | |
| schroeder, Schröder; schroedersse; schroederampt | krejčí; švadlena; cech krejčích | |
| wammes, wambois, Wams; underwambois | kabátec (ne „dublet“); spodní kabátec | |
| heuke, mansheuke; tabbart | huka (mužská huka); tabard | |
| rock; vrauwenrock | suknice; ženská suknice | „šat“ jen pro obecné cleit / cleider |
| cleit, cleider; undercleider | šat, šaty; spodní šaty | |
| kogel, kappe; mutze | kukla, kápě; čepice | |
| sardoich, sartuch | barchet | |
| zieche | cícha | |
| sleyer | závoj | |
| sijdelijnen | polohedvábné plátno | |

Zprávu zapiš do `zdroje/kontrola/revize-<prvni>-<posledni>.md`: opravy (strana, co a proč), sporná místa, která
zůstávají, a návrhy do glosáře. Měň jen svoje strany (u návaznosti přes hranici dávek jen příznak `pokracovani`);
glosář a `kniha.yaml` nech beze změny.
