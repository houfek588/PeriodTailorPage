# Překlad s. 224–239 (lespinasse-1897)

Stav: všech 16 stran (224–239) má `stav: prelozeno`, `overeno_clovekem: false`. `over_strany.py --prisne`: 0 chyb,
1 varování (236, blok 1 končí tiskovou výpustkou „.....“ → „…“; jde o editorovu výpustku v tisku, ne o hranici strany).
Pole `de` jsem opravil a přečlenil podle skenů v plném rozlišení (raw/skeny-lespinasse/sken-0250–0265.png), vždy celou stranu.

## Obsah

- **Titul XIV. Nohavičkáři (konec), s. 224–230**
  - s. 224–225: listina IV (1493): rozhodnutí pařížského prévôta potvrzující 7 článků stanov nohavičkářů. Upravuje
    učení (2 roky, nejvýš 2 učni), zápis učebních smluv u královského prokurátora, uprchlé učně, vdovy, tovaryše
    a mistrovské syny. Pod čarou je výtah žádosti z roku 1524 o nohavičkářské tržnici (lákání kupců, nošení zbraní,
    zákaz dávat nohavice šít fušerům).
  - s. 225–227: listina V (srpen 1572): patentní listina Karla IX. s 8 články. Pod čarou listiny z let 1582 a 1626:
    soukeníci-nohavičkáři jsou jako první ze Šesti sborů vyňati z mistrovských listů.
  - s. 228–230: listina VI (17. 2. 1633): Ludvík XIII. potvrzuje smlouvu o spojení soukeníků a nohavičkářů
    (7 článků o volbě strážců, shromážděních, účtech, inventáři, pohřbech a zkoušce).
- **Titul XV. Švadleny, s. 231–239**
  - s. 231–233: erb a úvod editora o dějinách cechu (1675–1781).
  - s. 233–236: listina I (30. 3. 1675): 12 článků prvních stanov a patentní listina Ludvíka XIV. Pod čarou nález
    z roku 1675, bratrstvo z roku 1677 a deklarace z roku 1693 (33 000 liber).
  - s. 237–239: listina II (21. 9. 1745): nález rady o připojení úřadů inspektorů a kontrolorů za 40 000 liber.
  - s. 239: začátek listiny III (19. 2. 1781): nové stanovy švadlen-vystřihovaček, čl. 1, 2 a 8; obsah čl. 3–7 je
    pod čarou.

## Hranice stran a vady OCR

- **s. 223/224:** slovo „publicque“ je celé na s. 223 (podle pokynu koordinátora). S. 224 začíná „les articles…“.
- **s. 228/229:** „resolution“ je celé na s. 228.
- **s. 234/235:** „empescher“ je celé na s. 234.
- **s. 236/237:** „deliberation“ je celé na s. 236, ve sloupcové poznámce pod čarou.
- **Pokračující poznámky pod čarou.** Poznámka (1) z s. 227 pokračuje na s. 228 a poznámka z s. 236 na s. 237–238.
  Pokračování jsou samostatné bloky s `pokracovani: true` uprostřed strany, za hlavním textem. Validátor to přijímá.
- **Promíchané sloupce.** OCR tyto sloupce na s. 228, 236, 237, 238 a 239 promíchalo do hlavního textu
  („unio16n9à3,la2c8…“, „…en exécution de laquelle reso[corps de ladite marchandise…]“). Pořadí jsem opravil podle skenu.
- **Opravená čtení OCR:**
  - 1676 → 1675 (s. 231);
  - estai → estal;
  - certifier → certiffier (tisk);
  - uparavant → auparavant;
  - Arch, nat, → Arch. nat.;
  - Y 6⁶ / Y 6³ → Y 66 / Y 63;
  - slepená slova;
  - odstavce, které OCR slilo (např. čl. 5 a 6 na s. 230, čl. 6 a 7 na s. 224).
  - Ponechal jsem tvary tisku: „Livre nair neuf“, „unq“, „autmoins“, „s'il na esté“, „fol. 128-124“, „les jurez“
    (s. 233, místo jurées).
- **Erb švadlen na s. 231:** nůžky v modrém štítě. Soubor s obrázkem neexistuje, proto vyobrazení popisuje jen
  poznámka strany.

## Sporná místa

1. **s. 224, čl. 3:** „ad ce qu'il y ait fraulde“ → „aby se tu nedělo podvodu“. V tisku chybí zápor; překládám
   podle smyslu a vysvětluji v poznámce.
2. **s. 225:** „l'an mil quatre cens vingz et treize“. Vypadlo „quatre“, takže jde o rok 1493 (souhlasí nadpis
   i den v týdnu). Vysvětleno v poznámce.
3. **s. 225, žádost z roku 1524:** „jurez et gardes“ → „přísežní {jurez} a strážci {gardes}“. Kniha.yaml má
   garde = přísežný, ale u dvojice by vzniklo „přísežní a přísežní“. Stejně (strážci) překládám „maistres et gardes“
   u soukeníků. Ostatní dávky jsou nejednotné (přísežní / strážci).
4. **s. 226 a 225:** „chambrelans“ a „cameristes“ → „fušeři“, s poznámkou. Navrhuji heslo do glosáře.
5. **s. 232, editorova věta:** „les tailleurs-fripiers pourront réparer les mêmes vieux vêtements et faire, en
   concurrence avec les robes de chambre d'hommes, les dominos…“ je zjevně porušená. Přeložil jsem ji podle čl. 1–2
   stanov z roku 1781, s doplňky v [ ], a vysvětlil v poznámce.
6. **s. 232 a 233:** „corps (de robes)“ → „šněrované živůtky šatů“; „corps de jupes“ → „živůtky k sukním“;
   „bas de robes“ → „sukně dvorských šatů“. Vysvětleno v poznámkách. V čl. 2 stanov z roku 1781 (s. 239) je
   „corps“ podle glosáře „šněrovačky“.
7. **s. 234 a 232, „droit fil“:** překládám „po nitích“ (směr osnovy), záměrně bez `{…}`. Glosář má
   droit-fil = „výztužný proužek“ (Garsault), takže odkaz by čtenáře zavedl ke špatnému významu.
   Návrh: rozlišit v glosáři oba významy.
8. **s. 236, nález z 31. 5. 1675:** „sinon elles paieront trente sols…“ → „přičemž jinak zaplatí jen…“, tedy
   „sinon“ ve významu „kromě, jen“. Poznámka odkazuje na editorovo shrnutí na s. 231. Pro kontrolora: alternativou
   je čtení „jinak“.
9. **s. 238:** „recevoir leur permission de paier“. Tisk má nejspíš chybu místo „soumission“; ponecháno,
   s poznámkou.
10. **s. 228:** „le 17 febvrier dernier“ v listině z května 1633 → „letos 17. února“, s poznámkou.
11. **s. 232:** „dix sols par an pour les jurées“ → „deset sou ročně k rukám přísežných“. Podle čl. 12 stanov
    platí deset sou každá mistryně a vybírají je dvě poslední přísežné.
12. **Výpustky:** tiskové „.....“ jsem v `cs` převedl na „…“. Jinak validátor hlásí falešná varování.

## Místa ověřená ve skenu

- Ověřil jsem všechny strany celé. Zvlášť jsem kontroloval data a čísla:
  - 1493, 1524/1523, 1572, 1582, 1626, 1633, 1675, 1677, 1691, 1692, 1693, 1727, 1745, 1749, 1776, 1781;
  - částky 88 liber, 30 sou, 33 000, 40 000, 150, 600, 200/125 liber;
  - 3 l. 16 s. 6 d. + 16 l. 3 s. 6 d. = 20 l. Součet sedí, uvedeno v poznámce.
- Signatury archiválií: X1a 8630, 8650, 8652, 8672, 8686; Coll. Lamoignon; Coll. Delamare fr. 21794;
  AD XI 16 a 26.

## Návrhy do glosáře (vrstva fr / kniha)

| id | cs | fr tvary | kategorie | pozn |
|---|---|---|---|---|
| nohavickar | nohavičkář | chaussetier, chaussetiers | řemeslo | výrobce a prodejce nohavic; od 1633 spojen se soukeníky |
| nohavickarstvi | nohavičkářství | chausseterie, chausseterye | řemeslo | řemeslo i cech nohavičkářů; halle de la chausseterie = nohavičkářská tržnice |
| fuser | fušer | chambrelan, chambrelans, camériste, cameristes | cech | nemistr pracující načerno ve své světnici |
| mistryne | mistryně | maîtresse, maistresse, maitresse | cech | ženský protějšek mistra; v dávkách kolísá mistrová / mistryně |
| prisezna | přísežná | jurée, jurées | cech | ženská podoba přísežného |
| ucnice | učnice | apprentie, apprentisse | cech | |
| starsi-mistryne | starší mistryně | anciennes; modernes = střední, jeunes = mladé | cech | třídy podle stáří mistrovství |
| zivutek-saty | šněrovaný živůtek šatů | corps de robe | oděv | vyhrazen krejčím; srov. corps = šněrovačka |
| zivutek-sukne | živůtek k sukni | corps de jupe | oděv | volnější živůtek k domácím šatům, šily švadleny |
| hongrelina | hongrelina | hongreline | oděv | ženský kabátek s velkými šosy (podle Lespinasse: chemisette à grandes basques) |
| domino | domino | domino, dominos | oděv | plesový maškarní plášť s kápí |
| vystrizky | výstřižky | découpure, découpures | ozdoba | ozdobně vystřihované lemy; découpeur/-euse = vystřihovač/-ka |
| sukne-spodni | spodní sukně | jupon | oděv | odlišit od jupe = sukně (glosář má jupon = sukně) |
| po-nitich | po nitích | droit fil (ve významu směru) | střih | odlišit od droit-fil = výztužný proužek |
| po-vlasu | po vlasu | à poil | střih | díly kladené tak, aby vlas běžel týmž směrem |
| tovarysky | tovaryška / krámská dívka | compagne, fille de boutique | cech | |
| sindicka | syndička, přísedící, výběrčí | syndique, adjointe, receveuse | cech | správa cechu po roce 1776 |
| delegatka | delegátka | députée | cech | |

## Osoby a místa pro rejstřík

- **Osoby:**
  - Jacques d'Estouteville (prévôt, 1493, uveden na s. 223);
  - Phelippe Auboust, Pierre Barne, Jehan Garelle, Gillet du Four (přísežní nohavičkářů, 1524);
  - Karel IX., Jindřich III., Ludvík XIII., Ludvík XIV., Ludvík XVI., Ludvík XI., Filip VI., Filip V. (jako dauphin);
  - Gabriel Nicolas de La Reynie („sieur de la Reynie“, generální policejní lieutenant);
  - Vaucigne (výběrčí, 1675); Thaboué a Dionis (notáři v Châteletu); Damond (pokladník nahodilých příjmů);
  - Turgot; Savary (Dictionnaire du commerce); Félibien (Histoire de Paris); d'Hozier (Armorial);
  - tiskaři Baudry, vdova Lotin, Paulus Dumesnil.
- **Místa:**
  - Paříž: Châtelet, nohavičkářská tržnice (halle de la chausseterie), dům a sál Carneaux v ulici des Bourdonnois,
    kostely Grands-Augustins a Saint-Gervais-Saint-Protais, Všeobecná nemocnice (Hôpital général);
  - Fontainebleau, Versailles.
- **Instituce:** Šest sborů (Six Corps), bratrstvo sv. Ludvíka švadlen, třetí bratrstvo soukeníků (Narození Panny Marie).
