# Překlad s. 384–399 (lespinasse-1897, titul XXVII Courroyers-ceinturiers)

Stav: všech 16 stran (384–399) `stav: prelozeno`, `overeno_clovekem: false`. Pole `de` opraveno a přečleněno podle skenů
v plném rozlišení (`raw/skeny-lespinasse/sken-0410` až `sken-0425`), každá strana čtena po pruzích.
`over_strany.py --prisne`: 0 chyb, 12 varování – všechna typu „…“ na hranici a všechna se týkají skutečných
výpustek editora („.....“) uprostřed textu nebo v poznámkách, nikoli hranic stran; ponecháno.

## Obsah
- **s. 384–386 (listina I, 1371, 23. září)**: závěr stanov řemenářů, které schválil prévôt Hugues Aubriot (čl. 8–27):
  noční práce, svátky, poplatek za trh u Saint-Germain, zákaz řemenů ze dvou kusů, cínového a olověného kování,
  šití jen nití nebo jen hedvábím, prohlídka přespolního zboží, volba tří poctivých mužů; závěrečná formule.
  Poznámka (1) na s. 386: rozhodnutí z 29. 5. 1372 o rozbití forem na přezky.
- **s. 386–388 (listina II, 1486, 20. prosince)**: spor výrobců bandalírů španělského způsobu (Ferrand Rodrier aj.)
  s přísežnými výrobci opasků; prévôt Jacques d'Estouteville povoluje žalobcům řemeslo bandalírů, „esquertz“ a tašek.
- **s. 388–391 (listina III, 1493, 14. srpna)**: stanovy výrobců pasů a kožených měšců o 14 článcích (materiál, zlato
  a hedvábí, tobolky a barjolety, kušové pasy, učni, mistrovský kus, vdovy, přespolní zboží). Poznámky pod čarou:
  rozhodnutí z let 1496 (cínové polopasy, značka), 1511, 1513 (zákaz pro měšťáky).
- **s. 391–393 (listina IV, 1551, březen)**: patentní listina Jindřicha II. – výrobci cínových opasků nebudou
  samostatným řemeslem, jejich články se připojí ke stanovám řemenářů a výrobců opasků. Poznámky pod čarou: 1555
  (dva přísežní cínařů), 1566 (bakaláři u mistrovské zkoušky), 1571 (mistrovský kus „ceinture à croupière“), 1588
  smír mezi výrobci železných a cínových opasků (čl. 1–6) a 1590 jeho schválení.
- **s. 394–398 (listina V, 1595, prosinec)**: stanovy výrobců opasků o 37 článcích potvrzené Jindřichem IV.
  (učení 4 + 4 roky, synové mistrů, materiály – zákaz ovčiny, zaječiny, jirchy, litinového kování na mužských
  opascích –, pracovní doba, značky, rozdělování přespolního zboží, tři přísežní, písař, bratrstvo sv. Jana Křtitele,
  sametové opasky po přímé niti). Pozn. (1) na s. 398: registrace 29. 11. 1596.
- **s. 398–399 (listina VI, 1598, prosinec)**: patentní listina Jindřicha IV. se 13 články pro výrobce cínových
  opasků (čl. 1–12 začátek; pokračování na s. 400, kterou přeložil jiný agent).

## Vady tisku a OCR, místa ověřená ve skenu
- s. 384: spodní polovina strany je v tisku prázdná (po čl. 16), text pokračuje čl. 17 na s. 385 – nejde o vadu skenu.
- OCR slučovalo články do jednoho odstavce (s. 384–399) – rozděleno 1 : 1 podle tisku; na s. 391–392 OCR
  promíchalo dva sloupce poznámek („escarpes de mousqdu'eestpse…“) – přepsáno ze skenu.
- Opravená čísla podle skenu: s. 388 Coll. Lamoignon t. V, **fol. 292** (OCR 892), Y **6²**; s. 391 t. VIII **fol. 229**
  (OCR 239); s. 398 X¹ᵃ 8644 **fol. 72 v°** (OCR 73), registrace **29e novembre 1596** (OCR 39e … 1696); s. 390
  Y 6², Y 6³; s. 392 Y 6⁶.
- Ponechané tiskové zvláštnosti (s poznámkou): s. 387 „appoinclement“; s. 389 pozn. (1) „boiserie“ (snad za
  „broderie“); s. 391 „fol. 123-119“; s. 392 odkaz v textu „(2)“, poznámka číslovaná „(1)“; s. 395 „toutes sortede“;
  s. 396 „en poine“; s. 399 „e td'anneletz“, „basses à bastons à feu“ (snad za „balles“).
- Rozdělená slova a odstavce přes hranice stran: slovo ponecháno celé na straně, kde začíná (386 „entencion“,
  387 „besoingner“, 389 „mestier“, 390 „proposée“, 394 „lesdites“); následující strany upraveny (387, 388, 390,
  391, 395 začínají bez zlomku slova). Pokračování poznámky z s. 390 (1513) je na s. 391 samostatný blok na místě
  poznámek (nikoli první blok strany, proto bez `pokracovani`) – vysvětleno poznámkou překladatele.
- Vynechány kustody/signatury („III. 49 IMPRIMERIE NATIONALE“, „49.“, „50“, „50.“, „m.“).

## Sporná místa
1. **ceinture / sainture / ceinturier** – glosář (`pasek` ← ceinture) má „pásek“ ve smyslu pasu kalhot (Garsault).
   V tomto titulu jde o opasek jako samostatný výrobek, proto „opasek {ceinture}“, ceinturier = „výrobce opasků“
   (podle kniha.yaml courroyer-ceinturier = „řemenář a výrobce opasků“). Návrh: výjimka v knižním glosáři.
2. **boursier** – kniha.yaml: „měšťák“, glosář fr: `vackar` ← boursier („vačkář“). Použito „měšťák“ (kniha má přednost);
   doporučuji sjednotit.
3. **esquertz / esquerots** (s. 387, 389) – „povolujeme … řemeslo bandalírů, esquertz a tassectes“: přeloženo
   pracovně „šerpy“ (écharpes, srov. „escarpes / escharpes de mousquets“ 1588/1595); možné i „torby“. Nejisté.
4. **ceinture à croupière / ceintures à croupiers** (s. 391, 394) – „opasek se zadním řemenem“; doslova
   „s podocasníkem“, výklad nejistý.
5. **tabouretz** (s. 392, 393) – drobný předmět zavěšený na polopasu nebo z taženého cínu; ponecháno „taburety“
   v uvozovkách s poznámkou.
6. **au petit mestier** (s. 395, čl. 7) – „na malém stávku“; snad vyšívací rám.
7. **playon** (s. 396, čl. 21) – „destička“, podle souvislosti.
8. **estraintes** (s. 399, čl. 4) – „spony“, nejisté.
9. **or de bassin** – „kotlové zlato“ (napodobenina z tepané mosazi); **soie de capiton** – „odpadové hedvábí“.
10. **Item** – překládám „Dále,“; v knize se střídá „Item“ (cca 440×) a „Dále“ (cca 300×), s. 400 (jiný agent) má
    „Item“. **preud'hommes** – „poctiví muži“ (s. 385); s. 400 má „bezúhonní muži“. Doporučuji sjednotit při revizi.
11. **ceinturiers d'étain / de fer** – „výrobci cínových / železných opasků“ (opasky s cínovým, resp. kovaným
    kováním); vysvětleno poznámkou na s. 391.

## Návrhy do glosáře (knižní vrstva lespinasse-1897, kategorie v závorce)
| id | cs | fr tvary | kategorie | pozn |
|---|---|---|---|---|
| opasek | opasek | ceinture, ceintures, sainture, saintures, saincture, sainctures | odevy | Výjimka ke `pasek`: u řemenářů/výrobců opasků samostatný opasek, ne pas kalhot. |
| polopas | polopas | demy ceint, demy-ceinctz, demy saincts, demy-seints, demy ceyntz | odevy | Dámský opasek s kovovou přední částí a závěsy (klíče, měšec, nůžky). |
| pas-ceint | pas | ceint, ceints, ceintz, sainctz, seinctz, sains | odevy | Starší název opasku / pasu. |
| bandalir | bandalír | baudrier, baudriers, bauldriers | odevy | Závěsný pás přes rameno (na meč). |
| rement | řemen | courroie, courroye, courroyes, courroys | dily | |
| remenar | řemenář | courroyer, corroier, corroyer, courroier, couroiers | remesla | Sjednotit s kniha.yaml (courroyer-ceinturier). |
| vyrobce-opasku | výrobce opasků | ceinturier, sainturier, saincturier, ceincturier | remesla | |
| prezka | přezka | boucle, boucles, bloucles | dily | |
| nakonci | nákončí | mordant, mordans, mordants | dily | Kovové nákončí opasku. |
| trn-prezky | trn přezky | ranguillon, renguillon, ardillon | dily | |
| kovani | kování | ferrure, ferrures, ferreures | dily | Kovové části opasku. |
| tobolka | (existuje) | + esquarcelle | – | doplnit tvar. |
| barjoleta | barjoleta | barjolette | odevy | Vak z kůží různých barev (pozn. editora s. 388). |
| taska-tasse | taška | tasse, tasses, tassette, tassete, tassectes | odevy | tassetier = tašnář. |
| kordovan | kordován | cordouan, cordouen | latky | Kozí kůže činěná córdobským způsobem. |
| bazena | bazéna | bazenne, basenne, basane | latky | Ovčí kůže činěná tříslem. |
| maroken | marokén | maroquin, marocquin | latky | |
| jircha | jircha | megeys, megis, mégis | latky | Kůže činěná kamencem. |
| mastna-kuze | mastná kůže | cuir gras | latky | |
| zlatohlav | zlatohlav | drap d'or, draps d'or | latky | |
| stribrohlav | stříbrohlav | toile d'argent, thoille d'argent | latky | |
| pasek-tissu | pásek (tkaný) | tissu, tissus, tissuz | latky | Podle kniha.yaml tissu = pásek; v glosáři zatím chybí. |
| ecu | écu | escu, escus, escuz | mince | |

## Osoby a místa pro rejstřík
- Osoby: Hugues Aubriot (pařížský prévôt, 1371–1372); Jacques (Jaques) d'Estouteville (správce pařížského
  prévôtství, 1486, 1493); Ferrand Rodrier, Alfonse l'aisné (výrobci bandalírů, 1486); Simon Frolo, Raoul Duhammel
  (zástupci stran, 1486); Jehan de Mès (1372); Antoine Marlet, Guillaume Tellier (výrobci cínových opasků, 1551);
  Jindřich II. (1551, 1555); Jindřich IV. (1595, 1598).
- Místa: Paříž – Châtelet, Halles (haly kramářského zboží), Palais (galerie Paláce), předměstí (faubourgs);
  trh u Saint-Germain (foire Saint-Germain), trh u Saint-Ladre (Saint-Lazare); Blois (1551); Saint-Germain-en-Laye
  (s. 400).
- Prameny: Arch. nat. KK 1336; Livre jaune petit Y 5; Livre bleu Y 6²; Livre gris Y 6³; Y 6⁶; Livre noir neuf; Y 85;
  X¹ᵃ 8617, 8642, 8644; Bannières 5e vol. Y 10; Coll. Lamoignon t. II–X; Livre des Métiers tit. XIV.
