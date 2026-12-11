# Překlad s. 157–170 (lespinasse-1892)

Strany 157–170 (skeny 169–182) jsou přeloženy, mají `stav: prelozeno` a `overeno_clovekem: false`.
Kontrola `python -I -X utf8 nastroje/over_strany.py knihy/lespinasse-1892 157 … 170 --prisne` skončila bez chyb a bez varování (0 chyb, 0 varování).
Originál jsem porovnal se skeny v plném rozlišení (`raw/skeny-lespinasse2/`) po vodorovných pruzích. Opravil jsem znění, členění a pořadí bloků podle tisku: každý článek stanov je samostatný blok, každá položka soupisu aktů i každá poznámka pod čarou také.

## Obsah

- **s. 157–159 (titul VIII, listina V, stanovy prýmkařů a knoflíkářů z roku 1653):** články 27–35 jsou dlouhé výčty výrobků, materiálů a nástrojů (šňůry, knoflíky, žaludy, kanetily, gimpy, ozdoby hlavy, kolovrat a další pomůcky). Následují články 39, 41 a 42 (účty přísežných, bratrstvo sv. Ludvíka) a obsah vynechaných článků 36–38, 40 a 43–44 v poznámkách pod čarou. Závěr tvoří potvrzovací patentní listina Ludvíka XIV. z dubna 1653.
- **s. 159–161, listina VI (1685, 3. března):** nález parlamentu mezi prýmkaři a tahači zlata. Tahači zlata smějí táhnout, plátovat a příst zlato a stříbro, ale nesmějí z něj dělat ozdoby. Dlouhá poznámka (2)–(3) obsahuje soupis aktů z let 1656–1751: knoflíky ze sukna a z látky, rohové a měděné knoflíky, spory s krejčími, slévači, zlatníky, kramáři a stužkaři, a dále připojování úřadů.
- **s. 162–165, titul IX, úvod editora:** erb cechu, dějiny stanov z let 1292–1704, bratrstvo v kostele Sainte-Opportune, postavení žen, techniky vyšívání (stínované zlato, druhy zlata), mistrovský kus a připojování úřadů. V roce 1776 byl cech spojen s prýmkaři-knoflíkáři, v roce 1784 se stužkaři. Na konci je žeton z roku 1704.
- **s. 166–167, listina I (1292–1303):** stanovy vyšívačů a vyšívaček o 12 článcích, které vydal prévôt Guillaume de Hangest, a volba přísežných v roce 1303.
- **s. 167–170, listina II (1316, 5. května):** stanovy o 19 článcích, které vydal prévôt Guillaume de la Magdeleine. Obsahují dodatečné povolení noční práce (čl. 12) a předpisy o učních, jejich prodeji a zápisu.
- **s. 170, listina III (1469, 7. listopadu):** nadpis, regest, pramen a úvod listiny Roberta d'Estouteville o bratrstvu vyšívačů. Články následují na s. 171.

## Hranice stran a dávky

- s. 156 končí celým článkem 26, s. 157 proto začíná článkem 27 bez `pokracovani`.
- Článek 33 je rozdělen „comme ils ont ac-|coutumé“. Celé slovo „accoutumé“ jsem podle zadání nechal na s. 157 a s. 158 začíná `pokracovani: true` slovy „toutes sortes de moules…“.
- Listina Ludvíka XIV. přechází ze s. 158 („… pour d'autant“) na s. 159 („plus obliger…“).
- Pokračování poznámek pod čarou mají `pokracovani: true` i tehdy, když nejsou prvním blokem strany (podle vzoru 1897/286). Týká se to poznámky (3) ze s. 159 na s. 160 a soupisu aktů ze s. 160 na s. 161 („… d'aucuns moules | de bois“).
- Odstavec úvodu „L'achat du métier…“ ze s. 162 pokračuje na s. 163 („Par une mesure exceptionnelle…“, ve skenu bez odsazení). Import to neměl.
- s. 170 končí úvodem listiny III, který je uzavřený dvojtečkou. s. 171 začíná článkem 1, tedy bez pokračování.

## Vady OCR opravené podle skenu (výběr)

- s. 158: pozn. (2) „art. 20“ (OCR 30). Vynechané články 36–38 jsou v tisku tři samostatné odstavce poznámky (1). V importu chyběla část textu s. 158 a 159 a pořadí bloků bylo promíchané.
- s. 159: „23e mars 1558“, „Coll. Lamoignon, t. XVII, fol. 241“ (OCR 211). Pozn. (2) byla v OCR rozházená (prohozená slova, „d'en con,tinuerle“), pozn. (3) byla zkomolená. Opraveno podle skenu.
- s. 160: v OCR byly promíchané oba sloupce poznámek. Opraveno záhlaví citací („Lamoignon, 1718, 3 t. XXV, fol. janvier…“ → rozděleno na položky 1712 a 1718, správně „1718, 31 janvier“).
- s. 161: položka 1745 (11. ledna) je v tisku rozdělena do dvou sloupců, sloučil jsem ji do jednoho bloku. Opravil jsem i rozdělené značky „d, éfendant“ a „c,ontre“.
- s. 162: „fêtes“ (OCR „fêles“), „p. 70 et 74“.
- s. 163: „sentence … du 7 novembre 1469“ (OCR 1669), „vendue en 1792 et démolie en 1797“ (OCR 1799). Poznámky (1) a (2) byly v OCR vlepené do hlavního textu.
- s. 164: „en 1551 et en 1567“ (OCR 1667). Poslední poznámka je v tisku (4), ne (1).
- s. 166 a 167: „ms. Sorbonne, fr. 24069“ (OCR 21069). Listina I měla v OCR regest, pramen i preambuli slité v jednom bloku.
- s. 167: „registre de la Cour des comptes, fol. 149“ (OCR 169).
- s. 168: „de cuer de soye“ (OCR „de citer de soye“). Římské číslice ve střední francouzštině jsou v tisku kapitálky, přepsal jsem je malými písmeny jako v tisku: „xv sols“, „xl sols“, „mil ccc et seize“.
- s. 170: „Livre gris, Y 6³, fol. 178 v°“ (OCR „Y 63, foi. 178 V°“), „Louis XI“ (OCR „Louis XL“).
- Všude ligatury „œ“ podle tisku (chef-d'œuvre, nœuds), uvozovky « » podle tisku. Živá záhlaví, signatury („II.“, „21“, „22 IMPRIMERIE NATIONALE“) a falešný blok „159:“ jsem vynechal.

## Sporná a nejistá místa

1. **s. 158, čl. 39, „porter aux toises leurs ouvrages“:** čtení „toises“ sken potvrzuje. Přeložil jsem „nosit své výrobky k měření sáhem {aux toises}“ s poznámkou. Smysl je nejasný, možná jde o tiskovou chybu za „aux foires“ (na trhy).
2. **s. 158, čl. 34, „tarq … gets … tocques“:** tarq čtu jako talc (slída), gets jako jais (gagát). Výraz „tocques“ je nejasný, ponechal jsem ho v původní podobě s poznámkou.
3. **s. 157, výčty článků 27–31:** mnoho dobových obchodních názvů má jen přibližný překlad, vysvětlený v poznámkách 1–13: „à jonchées“, „affeutemens“, „bardures“, „resne“, „grappé“, „millerets“, „frizades“, „chapelets garnis de boutonnières“.
4. **s. 161, „1748, 34 mai“:** tisková chyba předlohy, ponechal jsem ji a doplnil poznámku.
5. **s. 163, „Guillaume d'Estouteville, en 1483“:** v letech 1479–1509 byl pařížským prévôtem Jacques d'Estouteville. Jde patrně o omyl editora, je k tomu poznámka.
6. **s. 167, datum listiny II:** „le vendredi avant la Saint-Nicolas en may“ odpovídá 7. květnu 1316 (sv. Mikuláš 9. května připadl na neděli). Editor uvádí 5. května, tedy středu. Rozpor je vysvětlen v poznámce.
7. **s. 167, čl. 12 listiny I:** předepisuje čtyři přísežné, ale jmenováni jsou jen tři. Ponechal jsem to a doplnil poznámku.
8. **s. 169, konec čl. 15** („aucuns, si tiennent ouvrouers, ne mainent leur aprentis…“): překlad „i když mají dílnu, své učně s sebou neberou“. Text lze chápat i jako „[řádně] nevedou“, je k tomu poznámka.
9. **s. 162 a 167, „broché d'or“:** přeložil jsem „zlatá práce“. Editor to vykládá jako „zlatý brokát celý v hedvábí“, je k tomu poznámka.
10. **s. 164, „broderies d'uniforme“ (16. stol.):** přeložil jsem „jednotné výšivky“ (pro celou setninu), ne „uniformy“.

## Vyobrazení

- s. 162: erb cechu v tisku vyobrazen není (vysvětluje to tisková poznámka (1)).
- s. 165: žeton z roku 1704 (líc a rub) jsem popsal v poznámce strany. Výřez se nedělá. Líc: oválný štít s erbem, opis MARCHANDS BRODEURS CHASUBLIERS. Rub: slunce s tváří nad květinovými záhony, opis SANS VOUS IE NE PUIS VIVRE, letopočet 1704. Popisek „Cabinet de France et Collections de la Ville.“ je samostatný blok.

## Návrhy do glosáře (fr → cs)

| id | cs | fr tvary | kategorie | pozn. |
|---|---|---|---|---|
| zdobnik | zdobník | enjoliveur, enjoliveurs | remeslo | jako ve sv. III (1897); passementiers boutonniers enjoliveurs |
| kanetila | kanetila | cannetille, cannetilles, canetille, canetilles | materialy | spirálovitě stočený kovový drátek |
| gimpa | gimpa | guipure, guipures | materialy | opředená nit/šňůra (sv. III: gimpa) |
| bujon | bujon | bouillon, bouillons | materialy | lesklá spirálová kanetila |
| milanka | milánka | milanoise, milanoises, milanaise, milanaises | materialy | opřádaná šňůra milánského typu |
| kartizana | kartizána | cartisane, cartisanne, cartisannes | materialy | proužek pergamenu ovinutý nití |
| zalud | žalud (střapec) | gland, glands | prymky | ozdobný střapec nebo knoflík tvaru žaludu |
| forma-knofliku | forma (jádro) knoflíku | moule, moules, moules à boutons | prymky | dřevěné jádro knoflíku |
| cepicka-knofliku | čepička (knoflíku) | calotte, calottes | prymky | kovový plíšek nasazovaný na formu |
| kolovrat | kolovrat | rouet, rouets | nastroje | |
| skana-nit | skaná nit | retord, retords, tord et retord | materialy | |
| trasen-crepine | třáseň | crépine, crespine, crépines | prymky | sv. III překládá třásně {crespines}; frange = třáseň |
| stinovane-zlato | stínované zlato | or nué | materialy | technika kladeného zlata přichyceného barevným hedvábím |
| kotlove-zlato | kotlové zlato | or de bassin | materialy | podle sv. III |
| tazene-zlato | tažené zlato | or trait | materialy | podle kniha.yaml |
| tycinka | tyčinka (zlaté nitě) | bâton, baton, baston | miry | jednotka prodeje zlaté nitě |
| nejlepsi-hedvabi | nejlepší hedvábí | cœur de soie, cuer de soye | materialy | |
| filozela | filozela | filoselle, filozelle | materialy | odpadové hedvábí (vedle floret) |
| mecir | mečíř | fourbisseur, fourbisseurs | remeslo | podle sv. III |
| slevac | slévač | fondeur, fondeurs | remeslo | |
| civilni-lieutenant | civilní lieutenant | lieutenant civil | urady | glosář dnes mapuje „lieutenant civil“ na „policejní lieutenant“, což je věcně nepřesné. Sv. III i tato dávka používají „civilní lieutenant“. Navrhuji tvar přesunout do samostatného hesla. |
| nahodile-prijmy | pokladna nahodilých příjmů | parties casuelles | urady | podle sv. III |
| zadatel | žadatel | exposans, exposants | pravo | podle sv. III |

Poznámka ke glosáři: tvar „bureau“ je mapovaný na „stříhací stůl“. V listinách 18. století znamená úřadovnu cechu (s. 161), proto jsem ho tam nedal do `{…}`. Tvar „poinçon“ (glosář: bodec) znamená na s. 161 puncovní značku zlatníka. Navrhuji obě hesla doplnit o poznámku o dvojím významu.

## Osoby a místa pro rejstřík

- **Osoby:** Ludvík XIII. (jen jako „feu Roy“), Ludvík XIV., Ludvík XI., Ludvík XVI., Filip IV. Sličný („Roy Phelippe“), Ludvík Koktavý (Louis le Bègue); Étienne Boileau; prévôti Guillaume de Hangest, Guillaume de la Magdeleine (Madeleine), Robert d'Estouteville, „Guillaume“ (správně Jacques) d'Estouteville; Turgot; Passault (krejčí, 1743); Forgeais; Géraud; Lebeuf, Cocheris; De Laborde; Trévoux (slovník); D'Hozier; tiskaři Cuissard a Josse.
- **Vyšívači 1303/1316:** Jehan de Largi, Jehan d'Argenteil (d'Argentaeil), Ysabel, manželka Guillauma Lebretona, Étienne Chevalier, Jean Daubent, Nicolas de Losanne, Girart du Mail, Jaques le Broudeur, Pierre du Mail, Étienne de Ruilly, Jehan de Serisy, Jehan Le Fournier.
- **Místa:** Paříž: kostel Sainte-Opportune, ulice de l'Aiguillerie, Courtalon a Saint-Denis, place Sainte-Opportune, Châtelet. Corbie (Somme), Lyon (lyonské kolovraty), Janov, Benátky, Milán, Florencie, Lucca, Kypr.
