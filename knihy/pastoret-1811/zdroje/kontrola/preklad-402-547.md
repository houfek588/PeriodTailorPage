# Překlad pastoret-1811, s. 402–405 a 544–547

Strany jsou přepsané ze skenu (`raw/skeny-pastoret/sken-0487` až `0490` a `0629` až `0632`, čtené po pruzích; OCR sloužilo jen
jako vodítko) a přeložené. Všechny mají `stav: prelozeno` a `overeno_clovekem: false`.
`over_strany.py --prisne` hlásí 0 chyb a 2 varování o nepoměru délek. Obě jsou neškodná: krátký blok poznámky na s. 404
(„(a) Faire sortir de chez son maître.“ / „Odvést od jeho mistra [fortraire].“) a datum na s. 547, kde jsou římské číslice
přepsané arabskými.

## Obsah stran
- **402–405 – Poitiers (Bordeaux, březen 1461 = 1462 n. st.).** Ludvík XI. potvrzuje stanovy řemesla krejčovství
  a kabátcářství (taillenderie, pourpointerie). Do listiny je vložena listina starosty, měšťanů a konšelů města Poitiers
  z 29. 6. 1458 s 11 články:
  - čtyři přísežní mistři se volí každoročně o svátku Nejsvětější Trojice;
  - před zřízením dílny je zkouška a přísaha;
  - nové bratrstvo Nejsvětější Trojice v kapli sv. Markéty v kostele dominikánů;
  - zákaz práce o svátcích (s výjimkami);
  - pacholci nesmějí odejít a nesmějí se přetahovat;
  - náhrada za špatně ustřižený oděv;
  - zákaz vycpávat kabátce vlnou nebo koudelí;
  - zákaz zastavovat svěřené oděvy;
  - přijímání mistrů;
  - povinná účast na pohřbu mistra.

  Následuje královské potvrzení s příkazem senešalovi v Poitiers.
  - S. 402: první řádky (konec předchozí listiny, „force et vertu … Contentor.“) jsou vynechané.
  - S. 405: přepsaný je jen první odstavec a závěrečné formule. Listina pro ostrov Oléron i její poznámka (a) „registre 220,
    pièce 118“ jsou vynechané.
- **544–547 – Rouen (srpen 1462).** Král schvaluje dva články, které převádějí obvyklé pitky tkalců sukna na peněžité
  příspěvky bratrstvu (charité) Nejsvětější svátosti u kostela Saint-Nicaise:
  - tovaryš místo výdělku prvního dne zaplatí 2 s. 6 d. t.;
  - mistr při zřízení dílny zaplatí 10 s.

  Vloženy jsou dvě listiny Pierra Darona, generálního zástupce rouenského bailliho Guillauma Cousinota:
  - 24. 9. 1460: souhlas 55 mistrů; námitky „bons ouvreurs“ rouenského soukenictví; výhrada ve prospěch valchářů,
    pradláků a postřihačů;
  - 28. 10. 1460: souhlas dalších 25 mistrů.
  - S. 547: od nadpisu „(a) Nouvelles Lettres en faveur des Chartreux de la Rose-Notre-Dame“ je vše vynechané, včetně
    poznámek NOTES. Poznámka (a) „registre 198, pièce 377“ a (b) patří kartuziánům, ne rouenské listině; ta má všechny
    poznámky (a)–(c) na s. 544.

Hranice listin jsem ověřil ve skenu: linka, marginální záhlaví a kurzivní nadpis.

**Struktura:**
- Závěrečné formule (Donné… / Ce fut fait… a Ainsi signé…) jsou podle `kniha.yaml` samostatné odstavce, ačkoli v tisku
  navazují na text.
- Bod „Et premierement…“ (s. 402) nemá v tisku číslo (1); číslování začíná až od (2).

## Sporná místa a tiskové chyby (ověřeno ve skenu)
| strana | originál | překlad / řešení | proč sporné |
|---|---|---|---|
| 403 | „lesditz Savoye, Derenier, Tristant et Yvonnet“ | „řečené Savoye, Dereniera…“ + pozn. | „řečení“, ale předtím nejmenováni; asi zkrácená příjmení nebo přezdívky z registru |
| 403 | „pour l'absolution d'aucuns … pourroient cheoir en sentence de payement“ | „na rozhřešení … mohli by propadnout rozsudku pro nezaplacení dluhu“ + pozn. | výklad jako zproštění církevní klatby za dluhy je pravděpodobný, ale ne jistý |
| 403 | „pourra achever garniment ou autrement (a)“ | „nesmí dokončovat oděv ani jinak [pracovat] (a)“ | editor sám uvádí, že chybí „un jour de fête, un dimanche“ |
| 404 | „à applicquer comme.“ | „jež připadne jako [výše]“ + pozn. | věta je v tisku useknutá |
| 404 | „conservent et facent desdits maistres … qui les ont promis garder“ | „zachovávali a dávali je [zachovávat] mistry…“ + pozn. | porušená syntax, chybí sloveso |
| 404 | „en pourpoint et doublet“ | „kabátce a prošívaného kabátce {doublet}“ | glosář má pro obě slova „kabátec“, proto jsem kvůli rozlišení použil „prošívaný kabátec“ jako secousse-1755 |
| 402 | „icélluy“ (ve skenu je nad e znaménko) | přepsáno „icelluy“ | patrně skvrna nebo chyba sazby |
| 402 | „seront esleuz·“ na konci strany | přepsáno s čárkou | věta pokračuje na s. 403 („commis, depputez…“) |
| 544 | „ouvriez dudit mestier“ | ponecháno | tisková chyba za „ouvriers“ |
| 544 | pozn. (b) „pages 55 et suiv. 68 et suiv.; et le tome XIV…“ | spojeno, pozn. | poznámka je rozdělená do dvou sloupců a mezi čísly stran chybí čárka |
| 545 | „se requierent que“ | „Žádají proto“ + pozn. | patrně „et/si requierent“ |
| 545 | „en la plus grant et seine partie“ | „v jejich větší a zdravější části“ + pozn. | „seine“ = saine |
| 545 | „Pourquoy, et que mencion est faicte desdiz articles et ordonnances generalles…“ | „protože se o uvedených článcích zmiňují [i] obecná nařízení…“ | nejasná syntax: buď „articles ès ordonnances“, nebo „articles et ordonnances“ |
| 545–546 | „bons ouvreurs“ | „dobří řemeslníci“ v uvozovkách + pozn. | patrně zvláštní sbor znalců rouenského soukenictví, ne obecně „dobří řemeslníci“ |
| 546 | „par les consulz et procureur du Roy“ | „rádci“ + pozn. | rádci a poradci bailliho |
| 546 | „laveurs“ | „pradláci [sukna]“ | specializovaná práce při úpravě sukna, v glosáři chybí |
| 546–547 | „Jehan Lefevre, Jean / Gaultier“ | jméno rozdělené mezi strany, ponecháno | tisk má zde „Jean“, jinde všude „Jehan“ |
| 547 | „avoir agréables, seauves et estables“ | „za milé, platné a stálé“ + pozn. | „seauves“ = saulves? |

Datum „Mars 1461“ (s. 402) vysvětluje poznámka 1: březen předcházel Velikonocům 18. 4. 1462, jde tedy o březen 1462 n. st.

## Terminologie a návrhy do glosáře (fr → cs)
Glosář jsem neměnil. Návrhy:
- `taillenderie` → krejčovství (krejčovské řemeslo), kategorie řemeslo. Je v `kniha.yaml`, v glosáři chybí.
- `taillendier, taillendiers` → krejčí. Doplnit tvary k heslu „krejčí“.
- `pourpointerie` → kabátcářství. V glosáři chybí.
- `garnimens, garniment` → kus oděvu / oděvy. Doplnit tvary k heslu „kus oděvu“, které má zatím jen garnement, garnemens.
- `doublet` → prošívaný kabátec. Glosář má teď doublet = kabátec; pro texty, které rozlišují „pourpoint et doublet“,
  navrhuji samostatné heslo.
- `mestier de tistre en draps`, `tistre` → tkaní sukna, tkalcovské řemeslo sukna.
- `charité` → bratrstvo (normandská charité). V `kniha.yaml` je, do glosáře by se hodilo heslo s poznámkou o prévôtovi
  a échevins bratrstva.
- `vinaige, vinaiges` → pitné (dávka na víno, „zapíjení“ přijetí do řemesla).
- `boisson, boissons` → pitka (zapíjení).
- `laveur, laveurs` → pradlák (sukna).
- `forfaicture, forfaictures`: `kniha.yaml` uvádí „propadnutí“, ale na s. 403 („toutes les forfaictures, abuz et
  mesprentures qu'ilz trouveront estre commises“) jde zřejmě o přečiny. Přeložil jsem „přečiny {forfaictures}“.
  Navrhuji v glosáři obě podle kontextu.
- `grand scel aux causes` → velká soudní pečeť (k heslu „soudní pečeť“).
- `seneschal` → senešal. `kniha.yaml` ho uvádí, v glosáři není.
- `ouvroir` (zvláštní tvar) je v glosáři pod „dílna“ jako `ouvroir`; v textu je i „ouvroirs“, které chybí.

Výraz „en tant que mestier est“ (s. 405, 547) znamená „pokud je toho třeba“, nejde o řemeslo, proto je bez `{mestier}`.
Pozor na to při automatickém propojování glosáře.

## Osoby a místa pro rejstřík
- **Poitiers:**
  - mistři krejčí Perrin Apostelle, Mathurin Regnault, Jehan Garzonyn, Jehan Ragneau, Jehan Taupinet, Guillaume
    Georget, Guillaume Nan, François Frapera, Macé Renouart, Machan Jalite;
  - přísežní Savoye, Derenier, Tristant, Yvonnet;
  - M. Artimbert Herbert (prokurátor), Jehan Touchant (registr);
  - kostel bratří kazatelů (dominikánů) s kaplí sv. Markéty.
- **Bordeaux:** podepsáni Rolant a J. Duban.
- **Rouen:**
  - Guillaume Cousinot, rytíř, pán z Montereul-sur-le-Bois, rada a komoří krále, rouenský bailli;
  - Pierre(s) Daron, jeho generální zástupce;
  - Jehan d'Auteny (podpis);
  - kostel a farnost Saint-Nicaise; bratrstvo Nejsvětější svátosti;
  - 55 mistrů tkalců jmenovaných na s. 545 (Mahiet Halles … Lucas le Rouge) a 25 na s. 546–547 (Robin de Cauchy …
    Jehan le Prince).
