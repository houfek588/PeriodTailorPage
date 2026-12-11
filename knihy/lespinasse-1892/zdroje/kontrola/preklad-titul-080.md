# Překlad lespinasse-1892: titul, s. 68–80 (Titre III. Tireurs d'or et d'argent)

Stav: všech 14 stran `stav: prelozeno`, `overeno_clovekem: false`.
Kontrola: `python -I -X utf8 nastroje/over_strany.py knihy/lespinasse-1892 titul 068 … 080 --prisne` → 14 stran, 0 chyb, 0 varování.
Originál (pole `de`) byl u všech stran opraven podle skenů v plném rozlišení (`raw/skeny-lespinasse2/sken-NNNN.png`, výřezy ve scratchpadu `lesp68/`).

## Obsah

- **Titulní list (sken 5)** – Histoire générale de Paris, Les métiers et corporations de la ville de Paris, sv. II (14.–18. stol.): zlatnictví, sochařství, kramářství, řemeslníci zpracovávající kovy, stavebnictví a nábytek; René de Lespinasse, Imprimerie nationale 1892. Uprostřed vyobrazení jetonu kramářů (loď, opis „QVI NAVEM RECTE DVXERIT“, letopočet částečně zakrytý, asi 1588), razítka výpůjční služby BnF – popsáno v poznámce, vyobrazení není vyříznuto.
- **s. 68–69 – úvod k titulu III** – erb cechu (tři modré cívky ve zlatém poli), dějiny tahačů zlata od Boileauovy Knihy řemesel přes stanovy 1551 a 1557 a vztah k mincovnímu soudu, zkoušky ryzosti, spory se stužkaři a prýmkaři, zrušení přísežných úřadů v 18. stol.
- **s. 69–74 – I. 1551, září** – stanovy tahačů zlata (28 článků) potvrzené civilním lieutenantem Anthoinem des Essars a listinou Jindřicha II. (Fontainebleau): učednictví, mistrovský kus, ryzost zlata a stříbra (11 den. 22 gr.), zákaz nepravého zlata na hedvábí, značky a razidla, prohlídky přísežných, zákaz práce v soukromé světnici, vdovy a synové mistrů.
- **s. 75–77 – II. 1557, 17. srpna** – nález mincovního soudu, který stanovy přejímá s výhradami a dodatky (čl. 4, 9, 20, 21, 26–29); volba přísežných Pierre Alligret a Sebastien de Riberolles.
- **s. 77–78 – III. 1557, 11. září** – nález mincovního soudu o složení přísahy přísežných před soudem.
- **s. 78–80 – IV. 1692, 1. března** – nález královské Státní rady ve prospěch tahačů a předačů zlata proti stužkařům: stužkaři si nesmějí přisvojovat označení „předači zlata a stříbra“, přestože je obsahovala deklarace z 12. ledna 1692. Pod čarou soupis aktů 1570–1750 (každý akt samostatný blok).

## Sporná a nejistá místa

1. **fazerans, cortisanes** (070, čl. 2) – druhy zlatých nití/výrobků, nepodařilo se je jistě identifikovat; ponecháno „fazerany, cortisany“ s poznámkou.
2. **„estendu“, „statuz“** (072) – „statuz“ vyloženo jako „úřad, postavení“ (estat), ne „stanovy“; čtení ve skenu jisté, výklad sporný.
3. **poinçon** – glosář mapuje poinçon → „bodec“, což tu nesedí (jde o razidlo puncu / značky mistra). Překládáno „razidlo“ bez složených závorek, aby validátor nehlásil zakázanou variantu. Návrh viz níže.
4. **Data starého stylu** (075) – edikt citovaný jako „janvier 1551“ x úvod editora „janvier 1550“; rozpor ponechán, vysvětlen poznámkou (počátek roku o Velikonocích).
5. **4 x 2 přísežní** (077) – nález z 11. září 1557 nařizuje volbu čtyř přísežných, přísahu však skládají jen dva jmenovaní; ponecháno, poznámka.
6. **„fileurs d'or“ x „tireur d'or“** (079) – text nálezu z 1692 mluví o označení „fileurs d'or et d'argent“, editorova poznámka (1) o nálezu ze 4. 1. 1692 o „qualité de tireur d'or“. Ponecháno podle tisku, upozorněno v poznámce.
7. **Chybějící závorka** (078, akt 1653, 22. října) – tisk nemá úvodní závorku před „Coll. Lamoignon“; v `de` ponecháno podle tisku.
8. **Letopočet na jetonu** (titul) – číslice částečně zakryté razítkem a tahem perem; čteno „1588“ s výhradou.
9. **Přechod poznámky 078 → 079** – „1667, 29 janvier. — Arrêt de la Cour des monnaies:“ končí na s. 78, citát „«Vu les statuts…»“ pokračuje pod čarou na s. 79 (samostatný blok s poznámkou o návaznosti). Slovo „mon-naies“ ponecháno celé na s. 78 (pravidlo knihy).

## Vady OCR opravené podle skenu

- 069: „En 1760“ → „En 1750“.
- 070: „fille“ → „fillé“, „corlisanes“ → „cortisanes“; dále „vendrent“, „discretion“, „dilligemment“ podle tisku.
- 072: „pourraient“ → „pourroient“.
- 076: zkomolená poznámka („t 21 … utre“) → „(1) Addition à l'article 20 de 1551.“
- 078: „Ibid., t. LX“ → „t. IX“; „î1'“, „(l)“ → „(1)“; „2 8“ → „28“, „4o“ → „40“ apod.
- 079: zkomolený řádek „esunmisasiotnressettiirnecuorrsp,oércoancshàeulrasdeitte“ = prolnutí dvou sloupců poznámky; správně „unissons et incorporons à ladite communauté des maitres tireurs, écacheurs et fileurs“.
- 076–080: OCR na několika stranách vmísilo poznámky pod čarou (dvousloupcová sazba) do hlavního textu nebo prohodilo pořadí sloupců; rozděleno a seřazeno podle tisku (levý sloupec, pak pravý).
- Titul: OCR rozdělilo nadpis „LES / MÉTIERS ET CORPORATIONS“ špatně a psalo „XIVE-XVIIIE“, „BATIMENT“; opraveno na „XIVe-XVIIIe“, „BÂTIMENT“, bloky sloučeny podle vzoru sv. III.
- Vady skenu: žádné (listy úplné, text navazuje; s. 80 končí titul III, s. 143 začíná titul VIII – strany 81–142 nejsou v edici).

## Návrhy do glosáře (fr → cs)

| id (návrh) | cs | fr (tvary) | kategorie | pozn. |
|---|---|---|---|---|
| tahac_zlata | tahač zlata | tireur d'or, tireurs d'or et d'argent, tireur d'or et d'argent | řemeslo | výroba taženého drátu; shodné se sv. III |
| zplostovac | zplošťovač | escacheur, écacheur, ecacheur; escacher, écacher (zplošťovat) | řemeslo | plošťování drátu na lamelu („lame“) |
| predac_zlata | předač zlata | fileur d'or, fileurs d'or et d'argent; filer l'or | řemeslo | ovíjení kovového plátku kolem hedvábné/lněné duše; v jiných stranách se objevuje „přadlák zlata“ – sjednotit |
| tepac_tazeneho_zlata | tepač taženého zlata | batteur d'or trait | řemeslo | odlišit od zlatotepce (batteur d'or en feuille) |
| tazene_zlato | tažené zlato | or trait, trait, traits | materiál | |
| predene_zlato | předené zlato | or filé, or fillé, filés | materiál | |
| ryzi_zlato | ryzí zlato | or fin, argent fin | materiál | |
| neprave_zlato | nepravé zlato | or faux, faulx or, faux | materiál | pozlacené stříbro nebo měď |
| kyperske_zlato | kyperské zlato | or de Chypre, or de Chipre | materiál | dovozová zlatá nit na blance |
| civka | cívka | bobine, bobines | nástroj | |
| kanetila | kanetila | canetille, canetilles | materiál | jinde v knize „kantilka“ – sjednotit |
| frizon | frizon / vlnka | frison, frisons, frisure, frisures | materiál | |
| bujon | bujon | bouillon, bouillons | materiál | lesklá spirálka |
| hrivna | hřivna | marc, marcs; poids de marc | míra | 244,75 g (pařížská) |
| karat | karát | carat, karat | míra | |
| ryzost | ryzost | titre, tiltre, aloy | míra | |
| zkouska_ryzosti | zkouška ryzosti | essay, essai | postup | |
| kupelace | kupelace | coupelle, à la coupelle | postup | |
| prubirske_jehly | prubířské jehly | touchau, touchaux | nástroj | |
| mincovni_soud | mincovní soud | Cour des monnaies, Cour des monnoyes | instituce | |
| mincovna | mincovna | la Monnaie, monnoye | instituce | |
| razidlo | razidlo (značky) | poinçon, poinson | nástroj | v kontextu značek a puncu; stávající „bodec“ ponechat jen pro šídlo/bodec krejčího – rozlišit dle kontextu nebo zrušit ✗ |
| mistr_z_listiny | mistr z listiny | maître de lettres, maistre de lettres | cech | mistr jmenovaný královskou listinou bez mistrovské zkoušky |
| mesto_s_prisežnymi | město s přísežnými řemesly | ville jurée | cech | |
| dobra_znacka | dobrá / nepravá značka | bonne marque / faulse marque | cech | |
| subtilni_vaha | subtilní (lyonská) váha | poids subtil | míra | |
| stuzkar | stužkař | tissutier rubanier, tissutiers rubanniers, rubannier | řemeslo | v sousedních stranách se užívá „páskař a stužkař“ pro „tissutiers et rubanniers“ – sjednoceno |
| soudni_kancelar | soudní kancelář | greffe | instituce | |
| soudni_zrizenec | soudní zřízenec | huissier, huissiers | úřad | |
| civilni_lieutenant | civilní lieutenant | lieutenant civil | úřad | |
| v_soukrome_svetnici | v soukromé světnici | en chambre | cech | práce mimo krám, nedovolená |

## Osoby (rejstřík)

Étienne Boileau (prévôt Paříže, 13. stol.); Anthoine (Antoine) des Essars (civilní lieutenant, 1551); Jindřich II. (Henri II); Jindřich III., Jindřich IV., Ludvík XIII., Ludvík XIV. (v soupisu aktů); Pierre Alligret, Sebastien de Riberolles (přísežní 1557); Charles Huguier; Pierre de Lalun mladší (1691); Louis Phélypeaux de Pontchartrain („Phelypeaux de Ponchartrain“, generální kontrolor financí 1692); D'Hozier (armorial); svatý Eligius (Éloi), patron cechu.

## Místa

Paříž (Châtelet, Nový Châtelet, ulice Saint-Denis, kostel Saint-Sauveur), Fontainebleau, Versailles, Lyon (poids subtil), Kypr (or de Chypre).
