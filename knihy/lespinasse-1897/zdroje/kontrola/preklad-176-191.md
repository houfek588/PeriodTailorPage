# Překlad s. 176–191 (lespinasse-1897)

Strany 176–191 (skeny 202–217): originál opraven a přečleněn podle skenů v plném rozlišení
(`raw/skeny-lespinasse/sken-0202.png` … `sken-0217.png`, čteno po vodorovných pruzích), přeloženo, `stav: prelozeno`.
`over_strany.py` (i `--prisne`): 0 chyb, 1 varování – s. 182, blok 7 končí „…“. Text listiny I je v tisku
nedokončený („baille argent (2).....“), editor to sám uvádí v poznámce (2); nejde tedy o pokračování na další straně.

## Obsah
- **s. 176–177 (konec titulu Soukeníci):** konec čl. 13 stanov soukeníků z roku 1646 (zákaz prodeje o nedělích a svátcích);
  listina XIV z roku 1691 (připojení úřadů přísežných ke sboru soukeníků za 100 000 liber, zvýšení poplatků z prohlídek
  a přijetí); soupis aktů z let 1697–1746 v poznámce (1) – lisování za horka, Šest sborů, měřiči, barvení látek,
  trh v Saint-Denis a další.
- **s. 178–181 (titul XII Krejčí, úvod editora):** erb krejčích; přehled oděvních řemesel 13. století (upravovači rouch,
  krejčí rouch, šiči, kabátcáři doubletiers a pourpointiers, jupkaři, nohavičkáři atd.); dělba práce mezi mistrem krejčím,
  který stříhá, a šiči, kteří šijí; vývoj stanov od Boileaua přes roky 1294, 1358, 1366, 1402, 1467 a 1583; spojení
  s kabátcáři (1655/1660); švadleny; bratrstvo Nejsvětější Trojice; reorganizace roku 1776; spory s prýmkaři o knoflíky.
  Na s. 181 je žeton cechu z roku 1714.
- **s. 182:** listina I (1292) – řád pro upravovače popelčinových rouch (zákaz přetahovat pacholky a učně).
- **s. 183–184:** listina II (15. 2. 1294) – nové stanovy krejčích rouch o 5 článcích se jmény 80 mistrů (krejčí krále,
  královny, „krejčí marmousetů“); práce jen na ponku na očích veřejnosti, zákaz práce o svátcích, oddělení krejčích od
  vetešníků, tři přísežní.
- **s. 184–185:** listina III (září 1358) – regent Karel povoluje šičům zhotovovat a prodávat kabátce (doublets).
- **s. 186–188:** listina IV (1. 12. 1366) – stanovy krejčích a šičů rouch o 9 článcích (4 přísežní, zkouška
  způsobilosti, sváteční klid, náhrada škody za špatně skrojený oděv, kabátce na prodej vyplněné jen hedvábím nebo lnem,
  zákaz vlny a koudele).
- **s. 188–189:** listina V (červen 1467) – Ludvík XI. potvrzuje stanovy a přidává 2 články; v poznámce soupis aktů
  z let 1402–1566 (mj. zákaz tovaryšského „krále“ 1506, spor Simona Preud'homme o mistrovský kus 1511–1512).
- **s. 190–191:** listina VI (červen 1583) – Jindřich III. potvrzuje stanovy krejčích oděvů o 30 článcích:
  čl. 1, 7–9, 15–20 (výsada krejčích na všechny oděvy pro muže i ženy, péče o vojenské suknice a kazajky, krejčí
  knížat, špatně skrojené oděvy, výplň kabátců, poplatek za přijetí mistra), ostatní články editor shrnuje v poznámkách.

## Sporná místa a rozhodnutí
1. **couturier / cousturier** – kniha.yaml uvádí „krejčí (švec šatů, středověk)“. V titulu XII editor i listiny výslovně
   odlišují krejčího (tailleur, stříhá) od toho, kdo šije (couturier). Kdyby obojí bylo „krejčí“, text by nedával smysl.
   Překládám proto **„šič“** (pacholek-šič, šičovské řemeslo), vysvětleno poznámkou na s. 178. **Návrh:** zapsat to jako výjimku
   do kniha.yaml/glosáře. Couturière = švadlena beze změny.
2. **doubletier / pourpointier** – obojí je podle kniha.yaml „kabátcář“. Kde se objevují vedle sebe (s. 178–180),
   uvádím u obou původní termín ve `{…}` i opakovaně na téže stránce; vysvětleno poznámkou na s. 178.
   **Rozpor v terminologii:** glosář (vrstva fr) má `kabátečník ← pourpointier`, kniha.yaml a ZADANI_AGENTUM.md
   „kabátcář“ (TITUL XIII. KABÁTCÁŘI). Řídil jsem se kniha.yaml. Doporučuji glosář sjednotit.
3. **boursier** – glosář: „vačkář“, kniha.yaml: „měšťák“. Použito „měšťáci z kůže {boursiers de cuir}“ (s. 181)
   podle kniha.yaml. Doporučuji sjednotit.
4. **robe** (středověk) – „roucho“ (kniha.yaml to připouští); tailleur de robes = „krejčí rouch“. Poznámka na s. 178.
5. **juponnier** – „jupkař“. Jupon je ve 13.–14. stol. krátký vycpávaný kabátek, ne sukně (glosář: jupon = sukně platí
   pro 18. stol.). Poznámka na s. 178.
6. **en droit fil** (s. 180) a **mettre à poil, droict fil et figure** (s. 190, čl. 7) – „po rovné niti“, „po vlasu, po rovné
   niti a podle vzoru“. Záměrně bez odkazu na glosářové heslo `droit-fil` (= výztužný proužek u Garsaulta). Vysvětleno poznámkami.
7. **robes de corps** (s. 187, čl. 3 listiny 1366) – přeloženo „roucha pohřební“ (corps = mrtvé tělo, srov. „pour noces
   ou pour corps“). Editor v úvodu (s. 180) výraz vykládá jako „une assemblée de corps“ (tam přeloženo doslova:
   „shromáždění sboru“). Poznámka na s. 187.
8. **„hautes festes ennieux“** (s. 184, čl. 3 z roku 1294) – tak v tisku, nejspíš „annuex“ (výroční). Poznámka.
9. **Datum listiny II** – tisk: „mil deux cens quatre vingt et treize, le lundi après les Brandons“, editor uvádí
   15. 2. 1294. Pondělí po první postní neděli však podle mého přepočtu vychází na 16. 2. 1293 n. st. (Velikonoce 1293 = 29. 3.)
   nebo na 8. 3. 1294 (Velikonoce 1294 = 18. 4.). V poznámce na s. 184 jen uvádím, že přepočet není jistý. K ověření člověkem.
10. **Datum listiny XIV** – v nadpisu 2. 4. 1691, v závěrečné formuli „le 3 avril 1691“. Rozpor je v tisku, poznámka na s. 177.
11. **Listina III (1358)** výsadu šičům uděluje, editor však v úvodu (s. 179) píše „Cette faveur ne leur fut pas accordée“.
    Rozpor ponechán a zmíněn v poznámce na s. 185.
12. **Tignouville** (s. 188) – tisk „Tignouville“, v `cs` ustálená podoba Guillaume de Tignonville (kniha.yaml), poznámka.
13. **chambrelans** – „fušeři“ (s. 181), poznámka. **emboutissures** – „vycpávky“, význam nejistý, poznámka.
14. Měna **escu** – v překladu „écu“ (kniha.yaml ani glosář heslo nemají).
15. Pro text listin („ledit, ladicte“) volím „uvedený“. Sousední s. 192 (jiný agent) má „řečený“. Při revizi titulu
    by bylo dobré to sjednotit.

## Opravy OCR a členění (ověřeno ve skenu)
- s. 178: OCR „Jehan de Marle, en 1392“ → v tisku **1292** (ověřeno výřezem); „Roileau“ → Boileau; „ms. fr. 1.1709“ → 11709.
- s. 181 pozn. (2): OCR „Savary, vers 1760“ → v tisku **vers 1750** (ověřeno výřezem).
- s. 184: zdroj listiny III „fr. 36069“ → **24069**; „Ordonn. … III“ → „t. III“.
- s. 185: „enfourniez“ → enfourmez, „octroie“ → octroié; tisková chyba „conmun“ (s. 184) ponechána.
- s. 186: „t. Il“ → t. II; preambule, kterou OCR rozdělil na dva bloky, je v tisku jeden odstavec.
- s. 187: „variés“ → varlès; signatura „24.“ vypuštěna.
- s. 188: závěr listiny IV („Ce fu fait…“) a preambule listiny V jsou v tisku vždy jeden odstavec. Bloky jsou spojené
  podle tisku.
- s. 189: „Y 63“ → Y 6³ (Livre gris); „salins“ → satins.
- s. 191: „voulions“ → voullons.
- Rozdělená slova na hranici stran ponechána celá na straně, kde začínají: „chômage“ (179), „interdisant“ (180).
- Poznámky pod čarou se soupisy aktů jsou rozdělené: jeden akt = jeden blok, články shrnuté editorem = jeden blok na článek.
  Soupis z pozn. (1) ze s. 176 pokračuje na s. 177 (akty 1722–1746, poznámka překladatele). Pozn. (1) ze s. 189
  končí na s. 190 blokem „confirmant les statuts…“ (`pokracovani: true`, poznámka).
- Hlavní text na s. 184 (dole) a s. 185 je v tisku ve dvou sloupcích. Pořadí je ověřené, OCR je mělo správně.

## Vyobrazení (výřez v edici není, jen zmínka v poznámce)
- s. 178: erb krejčích (červený štít, stříbrné rozevřené nůžky do ondřejského kříže).
- s. 181: žeton cechu 1714 – líc hlava Ludvíka XIV., opis LUDOVICUS MAGNUS REX; rub Nejsvětější Trojice, opis
  MARCHANDS MAISTRES TAILLEURS.

## Návrhy do glosáře (vrstva knihy / fr)
| id | cs | fr tvary | kategorie | pozn |
|---|---|---|---|---|
| couturier-sic | šič | couturier, cousturier, couturiers, cousturiers | řemeslo | ve středověkých pramenech ten, kdo šije, × tailleur (stříhá) |
| doubletier | kabátcář (doubletier) | doubletier, doubletiers | řemeslo | výrobce kabátců doublet |
| doublet | kabátec (doublet) | doublet, doublez, doublés | oděv | krátký vycpávaný kabátec 14. stol.; též prošívaná přikrývka |
| juponnier | jupkař | juponnier, juponniers | řemeslo | jupon 13.–14. stol. = krátký vycpávaný kabátek |
| tailleur-de-robes | krejčí rouch | tailleur de robes, tailleurs de robes | řemeslo | |
| conreeur | upravovač rouch | conréeur, conreeur de robes (vaires) | řemeslo | úprava látek/kožešin |
| garnement | kus oděvu | garnement, garnemens, garnemenz | oděv | jeden díl úplného oděvu (robe o šesti kusech) |
| chambrelan | fušer | chambrelan, chambrelans | cech | nepřijatý řemeslník pracující v komoře |
| establie | ponk | establie, establye, establis | dílna | už v glosáři jako établi – doplnit staré tvary |
| saie | suknice | saie, saye, sayes | oděv | vojenská suknice 16. stol. |
| casaque | kazajka | casaque, casacque, cazacque | oděv | |
| housse | housse | housse | oděv | svrchní plášťový oděv 14. stol. |
| cloche | zvonový plášť | cloche (double, sengle) | oděv | |
| robe-linge | plátěné roucho | robe linge | oděv | spodní prádlo |
| bourrelet | boční valoun | bourrelet, bourrelets | oděv | |
| chaperonnier | výrobce chaperonů | chaperonnier | řemeslo | |
| braalier | výrobce nitěných opasků na spodky | bralier, braalier de fil | řemeslo | |
| fripier | vetešník | fripier, ferpier, ferperie | řemeslo | v kniha.yaml je, glosář nemá; staré tvary ferpier |
| escu | écu | escu, escus, écu | mince | |

## Osoby a místa pro rejstřík
Osoby: Jehan de Marle, Guillaume de Hangest, Jehan Bernier, Guillaume de Tignonville (Tignouville), Jacques de
Coulligny (pařížští prévôti); Étienne Boileau; Jehan Victor (krejčí krále), Lambert (krejčí královny), Robert de
Sanchevrel, Guillaume Roussel, Guillaume de Rouanz, Ymbert, Jehan „le tailleur des marmousez“ a dalších 66 jmen
mistrů z r. 1294 (s. 183, pozn. 2); Karel z Valois a hraběnka z Valois; Simon Preud'homme, Robert a Pierre du Mont,
Guillaume Jourdain, Hugues Marchant, Pierre Thiberge (1511); Ladvocat, Barbazan (1759); Savary, Rondonneau,
Lamoignon, Blanchard, Delamare, D'Hozier, Ménage, Richelet, Lalanne, Froissart; kardinál de Fleury; panovníci
Filip IV., Jan II., Karel V. (regent), Karel VI., Karel VII., Ludvík XI., Karel VIII., František I., Jindřich II.,
Karel IX., Jindřich III., Ludvík XIV.
Místa: Paříž (Châtelet, Cité, Grande Chambre du Palais, rue des Marmousets, hôpital de la Trinité, rue Greneta,
rue Saint-Denis, Sorbonne, Saint-Germain-des-Prés, Temple), Saint-Denis (trh), Saint-Maur, Saint-Lô, Mons (1691),
Chartres (1467), Blois (1551).
