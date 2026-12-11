# Překlad s. 112–127 (lespinasse-1897)

Strany 112–127 (skeny 138–153) jsou přeložené a mají `stav: prelozeno`. `over_strany.py --prisne` hlásí 0 chyb a 0 varování.
Pole `de` jsem celé přečetl proti skenům v plném rozlišení (`raw/skeny-lespinasse/sken-0138…0153.png`, po čtyřech pruzích), přečlenil ho a OCR opravil.

## Obsah
- **s. 112**: konec listiny IV titulu IX (postřihači, 1531): učení se prodlužuje na tři roky a listina je datována v Nantouillet.
- **s. 113–116, TITUL X. BARVÍŘI**: erb (sv. Mořic na koni) a úvod editora. Editor popisuje tři skupiny barvířů (trvalé barvy, netrvalé barvy, hedvábí/vlna/příze) a spory s tkalci od 13. století. Dále stanovy z let 1375, 1542 a 1575, manufaktury v 17. století, slučování úřadů v 18. století a sloučení s valcháři a postřihači v roce 1776. Pod úvodem jsou jetony (Cabinet des médailles).
- **s. 116**: listina I (1288), kterou prévôt prodlužuje učení barvířů na pět let. V poznámce jsou nálezy z let 1279, 1285 a 1302.
- **s. 117–118**: listina II (1292): přísaha tkalců, že nebudou dávat barvit mimo Paříž, a přísaha barvířů, že budou barvit poctivě a levně. V poznámce je seznam jmen a regest patentní listiny regenta Karla (1359).
- **s. 118–119**: listina III (1364): prévôt Jehan Bernier upravuje barvení „kotlovou černí“ (moulée).
- **s. 119–121**: listina IV (1375): stanovy Huguese Aubriota o 15 článcích (barviva, hauban, prkna, území krále, biskupa, komořího a Templu). V poznámce je rozhodnutí z roku 1383 o barvení moulée a soupis aktu z roku 1420.
- **s. 121–126**: listina V (1542): stanovy barvířů hedvábí a plátna o 36 článcích. Tisk uvádí čl. 1, 2 a 12–34 a 37, ostatní jen ve shrnutí v poznámkách. K tomu dodatky z roku 1559 v poznámkách.
- **s. 126**: listina VI (1559, Jindřich II., jen regest) a listina VII (1575): stanovy barvířů netrvalých barev, začátek žádosti.
- **s. 127**: pokračuje listina VII (úvod žádosti, čl. 1, 16 a 17). Shrnutí čl. 2–15 je v poznámce.

## Rozhodnutí o úpravě textu
- **Slova rozdělená přes hranici stran** jsem podle kniha.yaml nechal celá na straně, kde začínají:
  - *teinture;* (114, včetně středníku; s. 115 tak začíná „les autres commerçants“)
  - *nommez* (120)
  - *emprimer* (122)
  - *chauldières* (123, v poznámce pod čarou)
  - *neantmoins* (127; s. 128, kterou přeložil jiný agent, začíná „que la dicte tainture“, takže strany navazují)
- **Poznámky pod čarou, které pokračují na další stranu**, jsou samostatné bloky bez `pokracovani` (pole patří jen prvnímu bloku strany). Na cílové straně je vysvětluje poznámka překladatele:
  - 117 → 118 (seznam jmen a akt z roku 1359)
  - 120 → 121 (rozhodnutí z roku 1383 a akt z roku 1420)
  - 123 → 124 (čl. 23 z roku 1559)
- **Výpustky editora** („.....“, „...“) jsou v `de` jako v tisku, v `cs` jako „…“.
- **Horní indexy v signaturách**: Y 6⁵ (121) a Y 6⁶ (126).
- **Uvozovky**: « » v `de`, „ “ v `cs`.
- **Poznámky pod čarou s víc položkami** (shrnutí článků 3–11 na s. 122, 2–15 na s. 127, 14–15 na s. 120, 35–36 na s. 126) mají každý článek jako samostatný blok, jak jsou sázené v tisku.
- **Obrázky**: v knize nejsou soubory obrázků, proto jsem bloky `obrazek` nezakládal. Erb (113) a tři jetony (116) jsou popsané v poznámce strany, včetně přepisu a překladu opisů:
  - LOUIS LE GRAND PROTECTEUR DES ARTS
  - DE TE LUX DE LUCE COLORES / MARCH. TEINTU. DE BON TEINT
  - SANS VOUS JE NE PUIS VIVRE / 1704

## Opravy OCR ověřené ve skenu (výběr)
- 114: Étienne Boileau („EtienneRoileau“), 1375 (OCR „1875“), „dans l'avenir“ („clans“), „tainturiers, faiseurs, foullons“ v pozn. 2.
- 115: 1575 (OCR „1675“), 25 000 liber (OCR „20,000“), Savary 1750 (OCR „1760“), „noir de chaudière ou moulée“, „reteints“.
- 117: ms. Sorbonne fr. **24069** (OCR „34069“), Jehan de **Marle** („Marie“). V seznamu jmen: Mahi Lechapelier, Henri Daundi, Jehan de Biauvez, Estiene de Chalon.
- 118: OCR úvod listiny III zcela rozházel, rekonstruováno ze skenu. Opraveno KK. 1336, fol. **72** (OCR „7a“) a Coll. Lamoignon t. **II** (OCR „Il“, „t. ,“).
- 120–121: pořadí sloupců v poznámkách opraveno; M CCC IVxx III = 1383.
- 121: „mallefaçons“ („mailefaçons“), „pourroient“.
- 124: „thoilliers, lingères“, „bougrans taincts“.
- 126: sloučen údaj o prameni listiny VII (OCR ho rozdělil do tří bloků a vložil „1er“ a „1"“).

## Sporná místa
1. **114 a 120: „4 sols pour les planches“** („4 sou za prkna“). Přesný význam poplatku je nejistý (nejspíš lávky nebo stánky u řeky), vysvětleno poznámkou. **Hauban** jsem ponechal jako „haulban/hauban“ s poznámkou.
2. **114 a 119: barviva „galine“ a „galoire“.** Galine jsou podle editorovy poznámky (4) na s. 119 duběnky. „Galoire“ jsem nechal nepřeložené jako tříslovinné barvivo, význam je nejistý.
3. **114: „georget“** (podle pozn. 3 na s. 122 „petit bleu“) a **„fleurée“ / „inde“**. Nechávám jako termíny s poznámkou: fleurée = borytová modř, inde/indée = indigo.
4. **118: technická pasáž o osnovách.** „chaisnes de seze et diz huit cens en laine plate … titure de laine blanche et noire neifve“ překládám jako „osnovy o šestnácti a osmnácti stech [nití] z ploché vlny … útek z bílé a přirozeně černé vlny“. Výklad „plate“ = česaná a „ronde“ = mykaná vlna je odborný odhad. **Gacheis** jsem nechal nepřeložené.
5. **121 a 127: „fustaines brouellées“, „chambres noires“, „bureau“.** Druhy látek a smuteční čalounění jsou vysvětleny poznámkou, „brouellées“ je nejisté.
6. **123: „fil à esguillettes et coutouères“.** „Coutouères“ nedokážu určit, nechávám v originální podobě s poznámkou.
7. **123 a 125: „carryer“ (čl. 21 a 29) a druhá část čl. 29** („desvider fil en long s'il n'est de lin et le chanvre en long et le fil à nappes carryer en menues escaignes“). Originál je syntakticky nejasný. Překlad volí výklad, že každý druh příze se navíjí obvyklým způsobem, s poznámkou. Doporučuji ověření člověkem.
8. **125: „embonger“** (čl. 28). Překládám „spojovat“, nejisté.
9. **124: pozn. (2) „Trop bien en façon comme garde robbes et tabliers“.** Překlad: „Ovšem dovoleno, jsou-li zpracovány, například jako zástěry a zástěrky“. „Garde robbes“ chápu jako ochranný oděv nebo zástěru.
10. **116: datum listiny I.** Edice dává 16. dubna 1288, ale text uvádí „le dimanche avant Pasques flories“ roku 1287. Velikonoce 1288 (juliánsky) připadly na 28. března, takže ani 16. duben, ani Květná neděle přesně nesedí. Editorovo datum v nadpisu ponecháno, ke kontrole.
11. **127: odkaz „Ci-dessus, pièce IV, note 6“.** Míněno rozhodnutí z roku 1383 v pozn. (2) na s. 120. Číslování „note 6“ zřejmě počítá poznámky průběžně přes s. 119–120. Poznámka překladatele s odkazem [[120]] a [[121]].
12. **113: „Nous rangeons tous leurs actes…“** v tisku není samostatný odstavec (řádek bez odsazení), proto je spojen s předchozím odstavcem.

## Návrhy do glosáře (vrstva fr nebo kniha)

| id | cs | fr tvary | kategorie | pozn. |
|---|---|---|---|---|
| teinturier | barvíř | teinturier, tainturier, taincturier | řemeslo | v kniha.yaml už je, do glosáře zatím ne |
| petit-teint | netrvalé barvy (barvíř netrvalých barev) | petit teint, teinturier de petit teint | řemeslo | protiklad grand/bon teint |
| grand-teint | trvalé barvy | grand teint, bon teint, grand et bon teint | řemeslo | |
| moulee | moulée (kotlová čerň) | moulée, molée, moullée, noir de chaudière | barvivo | kal z brusných kamenů, levné černé barvení |
| guede | boryt (pastel) | guède, guesde, pastel | barvivo | Isatis tinctoria, modř |
| garance | mořena | garance | barvivo | červeň |
| galle | duběnky | noix de galle, galle, galine | barvivo | čerň |
| bresil | brazilské dřevo, brazilka | brésil, bresil; bresiller | barvivo | červeň; „bresiller“ = přibarvovat brazilkou |
| couperose | skalice | couperose | barvivo | |
| gaude | rezeda barvířská | gaude; gaulder | barvivo | žluť, s modrou dává zelenou |
| treillis | mřížkovina | treillis | látka | hrubé plátno |
| ostade | ostada | ostade, demie ostade, ostadine | látka | lehká česaná vlna (Hondschoote) |
| samit | samit | samyt, samyctz | látka | |
| etamine | etamín | estamyne | látka | doplnit tvar do existujícího hesla |
| aumusse | almuce, almužka | aumusse, aumussette, aulmusette; aumussier | oděv | |
| esguillette | tkanice (s agletou) | esguillette, aiguillette | oděv | |
| hauban | hauban | hauban, haulban | daň | dávka králi |
| mercier | kramář | mercier, mercerie | řemeslo | v textu ve dvojici „mistr kramář“ |
| marchand-forain | přespolní kupec | marchand forain | cech | forain už v kniha.yaml je |
| gardes | strážci (přísežní a strážci) | gardes, jurez et gardes | cech | |
| essoine | řádná omluva | essoine | právo | omluva z nedostavení se k soudu |
| calendrer | kalandrovat | calendrer, callandrer; calendre | technika | |

## Osoby a místa pro rejstřík
- **Osoby**:
  - prévôtové a úředníci: Étienne Boileau, Pierre Saumiau (strážce prévôtství 1288), Jehan de Marle (prévôt 1292), Jehan Bernier (prévôt 1364), Hugues Aubriot (prévôt 1375), Audoin Chauveron (prévôt 1383), Gilles de Clamecy (prévôt 1420)
  - přísežní tkalců 1364: Jehan de Lyons, Gaucher Giraume, Pierre Menessier
  - tkadlec Michel (1268), Gieffroy Boichet / Boschet
  - panovníci: Blanka Kastilská, Karel (V.) jako regent, Jan II. Dobrý, František I., Jindřich II., Jindřich III., Jindřich IV., Ludvík XIII., Ludvík XIV.
  - autoři a díla: Savary (statistika 1750), d'Hozier (Armorial), Lebeuf, Beugnot (Olim)
  - seznam asi 80 tkalců a barvířů z roku 1292 na s. 117–118
- **Místa**: Paříž (Châtelet, Saint-Marcel, Temple, kostely Saint-Sépulcre a Saint-Barthélemy), Nantouillet, Meaux, Claye, Villers-Cotterêts, Saint-Just-sur-Lyon, Orléans (generální stavy), Bonneval, Auvergne, Tournai, Lyon, Bologna (Boulongne), Milán, Benátky, Avignon, Arménie, Bruggy.

## Vady skenu a tisku
Žádný chybějící ani zdvojený snímek. Text mezi stranami navazuje (111→112 i 127→128).
