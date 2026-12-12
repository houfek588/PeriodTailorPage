# Zadání pro agenty – pastoret-1811

Kniha: *Ordonnances des rois de France de la troisième race*, sv. XV (vyd. Pastoret, Paříž 1811) – výběr pěti
listin Ludvíka XI. pro krejčí a soukeníky. Jazyk originálu **francouzština** (`jazyk: fr`), stanovy z Bordeaux
**gaskonsky**. Závazné jsou `PRAVIDLA_PREKLADU.md`, `PROFIL_OBORU.md` (§ 2.3) a `poznamky_k_prekladu` v `kniha.yaml`
(přepis, struktura, poznámky, terminologie). Tento soubor je doplňuje o praktické pokyny.

## Stav stran a úkol
Strany jsou založené **bez bloků** (`stav: chybi_original`, `bloky: []`). Tvůj úkol pro každou stranu dávky:
1. **přepsat originál ze skenu** do bloků (`de`) s přesným členěním podle `kniha.yaml`,
2. **přeložit** (`cs`), poznámky překladatele `[^n]` do `poznamky` strany jen tam, kde jsou opravdu třeba
   (vysvětlení reálie, nejistota čtení, oprava tiskové chyby),
3. nastavit `stav: prelozeno`, `overeno_clovekem: false`, a spustit
   `python -I -X utf8 nastroje/over_strany.py knihy/pastoret-1811 <id> … --prisne` (0 CHYB).

## Skeny
- Plné rozlišení: `raw/skeny-pastoret/sken-NNNN.png`, kde NNNN = pole `sken` strany (strana PDF = strana tisku + 85),
  2596 × 3920 px, šedotónový (původně 1 bit), oříznutý na sazbu s marginálií. Celá strana je na čtení příliš
  zmenšená: rozřež ji do svého scratchpadu na **5 vodorovných pruhů s překryvem** a čti po pruzích; marginální sloupec
  (Louis XI, místo, datum) je vlevo u sudých a vpravo u lichých stran. Sloupce poznámek dole si v případě nejistoty
  vyřízni zvlášť a zvětši:

  ```
  python -I -c "from PIL import Image; import sys; im=Image.open(sys.argv[1]); w,h=im.size; n=5; [im.crop((0,max(0,i*h//n-90),w,min(h,(i+1)*h//n+90))).save(f'{sys.argv[2]}/p{i}.png') for i in range(n)]" raw/skeny-pastoret/sken-0145.png <scratchpad>/pas
  ```
- Pomocné OCR (Tesseract, anglický model): `knihy/pastoret-1811/zdroje/ocr/<id>.txt`. Hodí se jako výchozí text pro
  přepis, ale **neopisuj ho naslepo**: chybí nebo jsou zkomolené akcenty a cedily (Priviléges, à → „4“/„2“, ç),
  zaměňuje l/I/{/f, e/c, n/u, rn/m, vkládá do řádků slova z marginálního sloupce („Louis XI,“, „a Paris,“, „Septembre
  1461.“) a míchá dva sloupce poznámek. Každý řádek porovnej se skenem.
- Náhled v knize (`obrazky/sken-NNNN.png`, 1100 px) je jen pro web. Titulní list: `sken-0003`.

## Listiny a krajní strany
Hranice jsou určené podle OCR a tabulek svazku, **ověř je na skenu**.

| strany tisku | listina | krajní strany |
|---|---|---|
| 30–33 | (a) Confirmation des Priviléges et Statuts des Marchands Drapiers de Montivilliers (Paris, 23 Septembre 1461) – vložena listina Karla VII. z 12. 3. 1435 se stanovami | s. 30: nahoře konec předchozí listiny (výsady, „Donné à …“) – vynech; s. 33: od „(a) Confirmation des Priviléges accordés aux trois États de la ville…“ vynech (pozor na poznámky NOTES – patří podle písmen) |
| 60–64 | (a) Lettres de Louis XI portant confirmation des Priviléges des Tailleurs et Pourpointiers de la Rochelle (b) (Paris, Septembre 1461) – vložena listina Karla VII. (leden 1450) a listina starosty Raoula Esclumeaua se starými a novými stanovami | s. 60: nahoře konec listiny pro arbalestriery v Rouenu – vynech; s. 64: od „(a) Permission de tester accordée à l'Évêque de Tournay“ vynech |
| 402–405 | (a) Statuts et Ordonnances pour l'exercice de la profession de Tailleur à Poitiers, et pour la police intérieure de leur corporation (Bordeaux, Mars 1461 = 1462 n. st.) | s. 402: nahoře konec předchozí listiny – vynech; s. 405: od „(a) Lettres patentes qui assurent aux Habitans de l'île d'Oléron…“ vynech |
| 474–478 | (a) Statuts et Réglemens de police, pour l'exercice du métier de Tailleur à Bordeaux (Bordeaux, Mai 1462) – stanovy jurade v GASKONŠTINĚ | s. 474: nahoře listina pro La Réole – vynech (i její NOTE „Trésor des chartes, registre 198, pièce 341“, patří-li k ní); s. 478: od další listiny (latinská listina pro Saint-Denis) vynech, poznámky jen podle písmen této listiny |
| 544–547 | (a) Approbation de quelques Articles ajoutés aux Statuts des Drapiers à Rouen (b), sur l'argent donné ou dépensé par les Maîtres nouvellement reçus (Rouen, Août 1462) | s. 547: od „(a) Nouvelles Lettres en faveur des Chartreux de la Rose-Notre-Dame“ vynech |

Strana, na které po ověření nezůstane nic z vybrané listiny (ani poznámka), dostane `bloky: []`, `stav: prelozeno`
a poznámku strany „Strana neobsahuje text vybrané listiny.“ – a zapiš to do zprávy.

Hranice listin ověř na skenu (nadpis „(a) …“ v kurzívě, nad ním vodorovná linka a marginální záhlaví Louis XI).
Poznámky v sazbě „NOTE(S)“ patří k listině podle písmen odkazů; poznámky jiné listiny na téže straně vynech.

## Gaskonské stanovy (s. 474–478)
Přepisuj gaskonský text přesně podle tisku (cordureys, mestey / meyster, juratz, sotz-mayer, avem, establissem et
ordenam, deudeyt). Editor vysvětluje slova poznámkami pod čarou s písmeny (a), (b), (c)… – přepiš je do bloku NOTES;
v překladu je přelož s gaskonským slovem v hranatých závorkách („(a) Přišlo [bengud].“). Překládej do češtiny
z gaskonštiny; kde si nejsi jistý, opři se o vysvětlivku editora, francouzské potvrzení krále a o paralelní stanovy
krejčích v Poitiers a La Rochelle. Nejistá místa zapiš do zprávy.

## Konzistence mezi dávkami
Překládá několik agentů souběžně. Terminologii ber **výhradně** z `kniha.yaml` (TERMINOLOGIE) a z glosáře
(`python -I nastroje/glosar_io.py knihy/pastoret-1811`, vrstva fr). Termín, který tam není a opakuje se, přelož,
uveď při prvním výskytu na straně ve `{…}` a zapiš do zprávy (návrh do glosáře). Formule listin (úvod „LOYS, par la
grace de Dieu…“, potvrzovací a závěrečné formule, podpisy) překládej shodně s knihami `secousse-1750`
a `secousse-1755` (stejná edice) – při pochybnosti se podívej, jak je formule přeložena tam
(`knihy/secousse-1755/strany/*.yaml`).

## Zpráva
`knihy/pastoret-1811/zdroje/kontrola/preklad-<prvni>-<posledni>.md` – přehled stran, nejistá čtení (s citací
a číslem strany), tiskové chyby, návrhy do glosáře (fr → cs) a místa, kde se poznámky nedaly jistě přiřadit. Dočasné
soubory jen do vlastního scratchpadu, nikdy do repozitáře.
