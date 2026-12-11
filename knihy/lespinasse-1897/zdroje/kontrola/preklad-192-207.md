# Překlad s. 192–207 (lespinasse-1897)

Přeloženo 16 stran (sken 218–233), všechny `stav: prelozeno`, `overeno_clovekem: false`.
`over_strany.py` (i `--prisne`): 0 chyb, 9 varování – všechna jsou „..... na hranici“ u editorských výpustek
v listinách („confirmons(1)..... Donné“, „A ces causes..... Donné“), které jsou v tisku; ponechány záměrně
(stejně jako na již přeložené s. 112).

Pole `de` bylo u všech stran přepsáno podle skenu v plném rozlišení (raw/skeny-lespinasse) a přečleněno:
živá záhlaví a archové signatury (III. / 25, 26 / IMPRIMERIE NATIONALE) vynechány, články stanov a položky
soupisů aktů jsou samostatné bloky, dvousloupcová sazba (s. 194, 202, 203, 204 a poznámky pod čarou)
seřazena levý sloupec → pravý sloupec, poznámky pod čarou na konci strany.

## Obsah

- **s. 192–193 – TITUL XII (krejčí), listina VI (1583, červen)**: závěr stanov krejčích oděvů Jindřicha III.,
  čl. 21–30 (dokončování cizí práce, prohlídky s komisařem, tříleté učení, jeden učeň, tovaryši a písař cechu,
  zákaz zbraní a shromažďování, pokladnička bratrstva z roku 1402, čtyři přísežní). Poznámka pod čarou: registrace
  a dlouhý výtah z listiny z října 1583 o pomoci bakalářů při prohlídkách (pokračuje na s. 194).
- **s. 194–201 – listina VII (1660, květen)**: společné stanovy krejčích oděvů a kabátcářů o 34 článcích
  (volba přísežných a mistra bratrstva, spojení obou cechů 1655, mistrovský kus, jakost práce „po vlasu, po niti
  a podle vzoru“, mzdy tovaryšů, vycpávky a obručové spodnice, punčochy a nohavice, privilegovaní krejčí knížat,
  šestnáct mladých bakalářů, volba přísežných 120 voliteli, roční příspěvek do pokladnice) a potvrzující listina
  Ludvíka XIV. Na s. 194 soupis aktů 1601–1658 (mj. nález z r. 1641 o rozhraničení krejčích a kabátcářů);
  na s. 201–202 soupis aktů 1647–1692 (Frères tailleurs, vetešníci, úřady přísežných 1692).
- **s. 202–204 – listina VIII (1694, 25. září)**: deklarace Ludvíka XIV. zakazující knoflíky ze sukna a látek
  (na ochranu hedvábnictví v Languedoku) a další akty 1712–1784 (knoflíky, vlasové sáčky, čtyřhranné čepice,
  vetešníci, mistři bez kvalifikace, úřady inspektorů-kontrolorů, domina, livreje, krejčí-vetešníci).
  Konec titulu XII (s. 204 je jen do poloviny potištěná).
- **s. 205–206 – TITUL XIII (kabátcáři), úvod editora**: původ kabátcářů, statuty 1323 a 1382, souvislost
  s výrobou prošívané zbroje (gamboison, jupon, jaque), houppelanda, šarlatové lemy, listiny 1467–1614,
  rozhraničení 1641 a spojení s krejčími 1655/1660 (proto nemají erb ani žetony).
- **s. 207 – listina I (1323, 20. června)**: úvodní část listiny prévôta Jehana Loncla se stanovami
  kabátcářů (pokračuje na již přeložené s. 208).

## Sporná místa

1. **Terminologie pourpointier** – glosář (`glosar_io.py`) má `kabátečník ← pourpointier`, kdežto
   `kniha.yaml` → TERMINOLOGIE i ZADANI_AGENTUM („TITUL XIII. KABÁTCÁŘI.“) a zadání dávky určují **kabátcář**.
   Použito „kabátcář“ (výjimka knihy má přednost; souhlasí i s již přeloženou s. 208). Navrhuji sjednotit glosář.
2. **Terminologie boursier** – glosář `vačkář ← boursier`, kniha.yaml `boursier = měšťák`. Na s. 203 použito
   „měšťák“ („měšťáci-tobolkáři {boursiers gibeciers}“). K rozhodnutí.
3. **jupe / jupon u mužských oděvů (s. 194, 205, 206)** – glosář má `sukně ← jupon`, ale v nálezu z r. 1641
   a v textu z r. 1614 jde o mužské oděvy kabátcářů („juppes, juppons … non excedans les genoux“). Přeloženo
   „kazajky {juppes} a krátké kazajky {juppons}“, ve 14. stol. (s. 205) „jupon {juppon}“ = prošívaný kabátec;
   vysvětleno poznámkami. Navrhuji v glosáři u `jupon` doplnit poznámku o mužském významu (16.–17. stol.).
4. **s. 196, čl. 12: „à leurs gages, pin, pot, lict et maison“** – „pin“ je v tisku (zřejmě za „pain“). V `de`
   ponecháno, přeloženo „za mzdu, chléb, nápoj, lůžko a byt“, poznámka.
5. **s. 207: „nostre commandement, en sus ycelle requeste grant deliberacion …“** – věta je v tisku neúplná
   (chybí sloveso, patrně „eue“). Přeloženo „[jsme] na náš rozkaz [vedli] o této žádosti důkladnou poradu“,
   poznámka.
6. **s. 196, čl. 7: „à peine d'estre saisy comme chambrelan“** – přeloženo „jinak jim bude [zboží] zabaveno
   jako pokoutníkům {chambrelan}“ (zabavuje se zboží, ne osoba); totéž na s. 197, čl. 14.
7. **s. 199, čl. 24: „modernes“** – přeloženo „střední mistři {modernes}“ (mistři s více než 10 lety praxe,
   kteří nebyli přísežnými), poznámka. Navrhuji do glosáře.
8. **s. 194, 1641: „hauts et bas de chausses“** – přeloženo „svrchní a spodní nohavice“; na s. 197 (čl. 15)
   samostatné „bas“ = punčochy (z plátna, barchetu – poznámka editora „non en tricot“) a „haultz de chausses“
   = svrchní nohavice. Případně sjednotit s překladem titulu nohavičkářů.
9. **s. 201, 1667: „Recueil de 1767, p. 100“** – tisk má zřetelně 1767, ač jinde editor cituje „Recueil de 1763“;
   ponecháno podle tisku (možná tisková chyba editora).
10. **s. 203, 1737 (23. ledna)**: pramen „(Recueil de 1763, p. 137.) — Coll. Lam., t. XXXII, fol. 284.)“ má
    v tisku nadbytečnou závorku; ponecháno.
11. **s. 194, čl. 1 a pokračování poznámky z s. 193**: poznámka pod čarou (výtah z listiny z října 1583)
    přechází z s. 193 na s. 194 a je na s. 194 označena `pokracovani: true` uprostřed strany (za hlavním textem),
    podle vzoru s. 033.

## Opravy OCR ověřené ve skenu

- s. 192: „voulions“ → „voullons“, „gardesjurez“ → „gardes jurez“, „Deffendous“ → „Deffendons“; odstraněno
  živé záhlaví „LES METIERS DE PARIS;“ (bylo samostatným blokem).
- s. 193: „parleur“, „remonstrerque“, „plu s“, „III.“ (signatura uvnitř poznámky) – opraveno/vypuštěno;
  doplněny výpustky „.....“ podle tisku.
- s. 194: „Coll. Delamare, fr. 21799, fol. 132“ → **fol. 122**; „habitspourpointiers“ rozděleno; regest,
  prameny a čl. 1 odděleny; poznámková část (pokračování výtahu z 1583 a akty 1601–1658) přeřazena za hlavní text.
- s. 195: „année M“ → „année(1)“.
- s. 199: rozdělené akty v poznámce (2) 21–23 rozděleny na samostatné bloky.
- s. 201: odstavec listiny Ludvíka XIV. byl v OCR rozdělen uprostřed věty („privilèges; il leur a esté…“) – spojen;
  doplněny výpustky „.....“; signatura „III.“ vypuštěna.
- s. 202: OCR promíchalo hlavní text (2 sloupce) s pokračováním poznámky z s. 201 (akty 1676 a 1692);
  rozpleteno podle skenu; nadpis „VIII.“ doplněn datem do jednoho nadpisu.
- s. 203: OCR mělo **prolnuté dva řádky** v pasáži „prejudiciables aux maistres passementiers boutonniers,
  auxquels suivant les statuts et reglemens de leur communauté il n'est permis d'en faire…“ (nesmyslný řetězec
  „boutonndieerlseu, arucxoqmumelusnsuauivtéanitllens…“) – přepsáno ze skenu; „celle communauté“ → „cette
  communauté“; 1737 (30. července) „fol. 210“ → **fol. 240**.
- s. 204: „l'édit d'août 1768“ → **1758** (sken).
- s. 205: „Au XIIIe siècle“ správně; „colon“ → „coton“, „traites“ → „traite“.
- s. 206: „Au XVIIIe siècle“ → **XVIIe** (sken; jde o 17. století – nález 1641, spojení 1655); OCR rozdělilo
  tento odstavec za „(2)“ – spojen; „excer dans“ → „excedans“.
- s. 207: „ouques“ → „onques“.

## Vady skenu / tisku

Žádné chybějící ani zdvojené listy; text mezi stranami navazuje (192←191, 207→208). S. 204 je potištěná jen
z poloviny (konec titulu XII). Titul XIII nemá erb (editor výslovně uvádí, že kabátcáři nemají erb ani žetony),
proto bez bloku `obrazek`.

## Návrhy do glosáře (vrstva fr / kniha)

| id | cs | fr tvary | kategorie | pozn |
|---|---|---|---|---|
| kabatcar | kabátcář | pourpointier, pourpoinctier | řemeslo | sjednotit s kniha.yaml (glosář má „kabátečník“) |
| pokoutnik | pokoutník | chambrelan, chambrelans | cech | řemeslník pracující bez mistrovství potajmu „v pokoji“ |
| privilegovany | privilegovaný (řemeslník) | privilegiez, privilégié, privilégiés | cech | pracuje mimo cech na základě královského privilegia, např. „suivant la Cour“ |
| bakalar | bakalář | bachelier, bacheliers, anciens bacheliers | cech | bývalý přísežný; „jeunes bacheliers“ = mladí bakaláři (pomocníci při prohlídkách) |
| stredni-mistr | střední mistr | modernes, maistres modernes | cech | mistr nad 10 let praxe, nebyl přísežným |
| mistr-bratrstva | mistr bratrstva | maistre de confrairie, maître de confrérie | cech | správce bratrstva, volený každoročně |
| mistr-bez-kvalifikace | mistr bez kvalifikace | maîtres sans qualité, maitres sans qualité | cech | mistr přijatý za úplatu bez učení a mistrovského kusu |
| vetesnik | vetešník | fripier, frippier, fripiers | řemeslo | (je v kniha.yaml, chybí v glosáři) |
| knoflikar | knoflíkář | boutonnier, boutonniers, passementiers boutonniers | řemeslo | prýmkař-knoflíkář |
| knoflik | knoflík | bouton, boutons | oděv | „boutons de drap“ = potažené knoflíky ze sukna |
| vycpany-val | vycpaný val | bourlet, bourrelet, bourrelets | oděv | vycpaný válec k lemování kápí a vyztužení sukní |
| vycpavka | vycpávka | emboutisseures | oděv | |
| hedvabna-cupanina | hedvábná cupanina | bourre de soie | látka | odpadové hedvábí jako výplň |
| kazajka | kazajka (mužská) | jupe, juppe, juppes | oděv | 16.–17. stol. mužský oděv se šosy, ne sukně |
| mandil | mandil | mandille, mandilles | oděv | krátký plášť s rukávy (lokajský) |
| ropilla | ropilla | roupille, roupilles | oděv | svrchní kabátec po španělsku |
| sajon | sajon | saie, saye, sayes, saies | oděv | krátký kabátec se šosy |
| kazak | kazak | casaque, casaques | oděv | volný svrchní kabátec |
| jaka | jaka | jaque, jacque, jaqué, jacqués | oděv | krátký prošívaný kabátec (14.–15. stol.) |
| gamboisovany | prošívaný (gamboisovaný) | gamboisé, gamboisié, gamboisées | technika | prošívaný a vycpaný jako gambeson |
| sarlat | šarlat | écarlate, escarlate | látka | jemné drahé sukno v různých odstínech |
| droguet | droguet | droguet | látka | lehká vlněná/polovlněná tkanina |
| domino | domino | domino, dominos | oděv | maškarní plášť s kapucí |
| vlasovy-sacek | vlasový sáček | bourse à cheveux, bourses à cheveux | doplněk | taftový sáček na cop paruky |
| pisar-cechu | písař (cechu) | clerc, clercs | cech | |
| hardes | šaty (obnošené) | hardes | oděv | zabavené šaty, svršky |

## Osoby a místa pro rejstřík

- Osoby: Jindřich III. (Henri III), Ludvík XIV. (Louis XIV), Ludvík XI., Jindřich II., Étienne Boileau,
  Jehan Loncle (pařížský prévôt 1323), Audoin Chauveron (pařížský prévôt 1382), d'Aubray (civilní lieutenant,
  1660), de Riantz (královský prokurátor při Châtelet, 1660), Blanchard (autor rejstříku listin), Douet d'Arcq
  (Comptes de l'argenterie), Henri-Michel Buch a Gaston de Renty (jen v poznámce – Frères tailleurs).
- Místa: Paříž (Châtelet, Hôpital général), Saint-Germain-en-Laye, Fontainebleau, Versailles, Lyon,
  Languedoc, Le Lude (droguet).
- Instituce: Frères tailleurs (řeholní společenství krejčích, 1647), bureau des arts et métiers,
  Requêtes de l'Hôtel, Grand Conseil.
