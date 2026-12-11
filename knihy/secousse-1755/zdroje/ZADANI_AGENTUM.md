# Zadání pro agenty – secousse-1755

Kniha: *Ordonnances des rois de France de la troisième race*, sv. IX (vyd. Secousse, Paříž 1755) – výběr patnácti
listin Karla VI. pro textilní a oděvní řemesla. Jazyk originálu **francouzština** (`jazyk: fr`). Závazné jsou
`PRAVIDLA_PREKLADU.md`, `PROFIL_OBORU.md` (§ 2.3) a `poznamky_k_prekladu` v `kniha.yaml` (přepis, struktura,
marginálie, poznámky, terminologie). Tento soubor je doplňuje o praktické pokyny.

## Stav stran a úkol
Strany jsou založené **bez bloků** (`stav: chybi_original`, `bloky: []`). Tvůj úkol pro každou stranu dávky:
1. **přepsat originál ze skenu** do bloků (`de`) s přesným členěním podle `kniha.yaml`,
2. **přeložit** (`cs`), poznámky překladatele `[^n]` do `poznamky` strany jen tam, kde jsou opravdu třeba
   (vysvětlení reálie, nejistota čtení, oprava tiskové chyby),
3. nastavit `stav: prelozeno`, `overeno_clovekem: false`, a spustit
   `python -I -X utf8 nastroje/over_strany.py knihy/secousse-1755 <id> … --prisne` (0 CHYB).

## Skeny
- Plné rozlišení: `raw/skeny-secousse9/sken-NNNN.png`, kde NNNN = pole `sken` strany (strana PDF = strana tisku + 35),
  2481 × 3508 px, šedotónový (původně 1 bit). Folio s drobnou sazbou: celá strana je na čtení příliš zmenšená.
  Rozřež ji do svého scratchpadu na **5 vodorovných pruhů s překryvem** a čti po pruzích; okrajový sloupec
  (marginálie: CHARLES VI., datum, glosy) je vlevo u sudých a vpravo u lichých stran – v případě nejistoty si ho vyřízni
  zvlášť a zvětši:

  ```
  python -I -c "from PIL import Image; import sys; im=Image.open(sys.argv[1]); w,h=im.size; n=5; [im.crop((0,max(0,i*h//n-90),w,min(h,(i+1)*h//n+90))).save(f'{sys.argv[2]}/p{i}.png') for i in range(n)]" raw/skeny-secousse9/sken-0060.png <scratchpad>/sec
  ```
- Pomocné OCR (Tesseract, anglický model): `knihy/secousse-1755/zdroje/ocr/<id>.txt`. Hodí se jako výchozí text pro
  přepis, ale **neopisuj ho naslepo**: dlouhé ſ čte jako *f* (fouffifant → souffisant, meftier → mestier, Maiftres →
  Maistres; pozor, skutečné *f* zůstává: faire, fait, fil, foulon), zaměňuje e/c, n/u, rn/m, ztrácí akcenty
  (Réglement, à, é v příčestích), vkládá do řádků slova z okrajového sloupce („CHARLES“, „VI.“, „à Paris, en“, glosy)
  a míchá dva sloupce poznámek. Každý řádek porovnej se skenem.
- Náhled v knize (`obrazky/sken-NNNN.png`, 1100 px) je jen pro web.

## Listiny a krajní strany
Hranice jsou určené podle OCR a rejstříku, **ověř je na skenu**. Strana PDF = strana tisku + 35.

| strany tisku | listina | krajní strany |
|---|---|---|
| 23–25 | (a) Confirmation des Statuts des Tailleurs de la Ville de Meaux (Paris, 23 Juillet 1404) | s. 23: nahoře konec předchozí listiny – vynech; s. 25: konec až po „Par le Roy … R. CAMUS.“ a NOTES |
| 34–35 | (a) Lettres qui confirment les Statuts de la Communauté des Chaussetiers de la Ville de Pontoise (1404) | s. 35: konec listiny „Donné à Paris, ou mois de Novembre…“; zkontroluj, zda podpis/poznámky nepřecházejí na s. 36 (Humbert – nepatří sem) |
| 90–92 | (a) Lettres qui portent que les Estoffes qui seront achetées par les Tailleurs de Paris… ne seront point sujettes aux droits d'Aides | s. 90: nahoře listina pro Carcassonne a poznámky o praporech Châteletu – vynech; s. 92: od „(a) Lettres qui portent qu'à l'exception des huit Sergens…“ vynech |
| 167–168 | (a) Lettres qui portent qu'à Paris, les Compagnons Tailleurs qui entreront au service des Maîtres, payeront … huit deniers (bratrstvo) | s. 167: nahoře konec latinské listiny – vynech; s. 168: od „(a) Confirmation de l'exemption de Prises…“ vynech (pozor na přiřazení poznámek NOTES) |
| 170–174 | (a) Lettres qui confirment les Statuts des Drapiers de la Ville d'Évreux | s. 170: nahoře konec jiné listiny – vynech; s. 174: listina končí královskou latinskou konfirmací „Datum Parisius…“; od další listiny (Benoît XIII.) vynech |
| 210–214 | (a) Réglemens pour la Communauté des Megissiers à Paris (Mai 1407) | s. 214: konec po „Par le Roy … MAULOUE“ a poznámkách; zkontroluj, zda NOTES na s. 215 nepatří ještě k jirchářům (pak to zapiš do zprávy) |
| 269–274 | (a) Statuts pour la Communauté des Esmouleurs de grandes Forces à tondre les Draps | s. 269: listina začíná dole – vše nad ní vynech; s. 274: konec „Visa. Contentor. FRERON.“ |
| 274–275 | (a) Lettres qui ordonnent que dans la Ville d'Auxerre, on ne pourra vendre que des draps bien apprêtés & bien mouillés (Décembre 1406?) | s. 275: od „(a) Confirmation des Priviléges de la Ville de Peyreuse“ vynech |
| 300–301 | (a) Lettres qui en modifiant celles du 16. de Décembre précédent, portent que dans la Ville d'Auxerre on pourra vendre en gros des draps qui ne seront ni apprêtés ni mouillés (Paris, 19 Mars 1407) | s. 301: od „(a) Lettres confirmatives de celles de Louis Duc d'Anjou…“ vynech |
| 303–309 | (a) Lettres de Charles VI. qui confirment les Statuts du Corps des Marchands Merciers de la Ville de Paris | s. 303: nahoře konec jiné listiny – vynech; s. 309: od „(a) Lettres par lesquelles il est ordonné de contraindre…“ vynech |
| 353–354 | (a) Lettres confirmatives des Statuts & Réglemens des Teinturiers à Paris | s. 353: nahoře konec latinské listiny – vynech; s. 354: jen případné pokračování poznámek, od „(a) Lettres de Charles VI. par lesquelles, en confirmant…“ vynech |
| 437–439 | (a) Lettres de Charles VI. confirmatives des Statuts & Réglemens faits pour la Draperie de la Ville d'Amiens | s. 437: nahoře konec listiny o solních dohodcích – vynech |
| 442–444 | (a) Réglement pour les Draps fabriqués dans la Ville de Louviers | s. 442: nahoře konec jiné listiny – vynech; s. 444: od „(a) Lettres de Charles VI. qui portent que le Siege Royal…“ vynech |
| 536–538 | (a) Lettres par lesquelles Charles VI. rétablit les Drapiers de Saint-Omer dans le droit de vendre leurs draps dans toutes les foires & marchés de son Royaume (Août …) | s. 536: nahoře konec jiné listiny – vynech; s. 538: od „(a) Lettres par lesquelles Louis Dauphin…“ vynech |
| 603–605 | (a) Confirmation des Statuts des Tailleurs de la Ville de Pontoise | s. 603: nahoře konec latinské listiny – vynech; s. 605: od „(a) Réglement pour les Archers de la Ville de Paris“ vynech |

Strana, na které po ověření nezůstane nic z vybrané listiny (ani poznámka), dostane `bloky: []`, `stav: prelozeno`
a poznámku strany „Strana neobsahuje text vybrané listiny.“ – a zapiš to do zprávy.

Hranice listin ověř na skenu (nadpis „(a) …“ v kurzívě, nad ním vodorovná linka). Poznámky v sazbě „NOTE(S)“ patří
k listině podle písmen odkazů; poznámky jiné listiny na téže straně vynech.

## Konzistence mezi dávkami
Překládá několik agentů souběžně. Terminologii ber **výhradně** z `kniha.yaml` (TERMINOLOGIE) a z glosáře
(`python -I nastroje/glosar_io.py knihy/secousse-1755`, vrstva fr). Termín, který tam není a opakuje se, přelož,
uveď při prvním výskytu na straně ve `{…}` a zapiš do zprávy (návrh do glosáře). Kde editor v poznámce vysvětluje
slovo (např. *Gipponniers*, *Estouffes*, *Bourres*, *Doublet*), drž se v překladu jeho výkladu.

## Zpráva
`knihy/secousse-1755/zdroje/kontrola/preklad-<prvni>-<posledni>.md` – přehled stran, nejistá čtení (s citací
a číslem strany), tiskové chyby, návrhy do glosáře (fr → cs) a místa, kde se marginálie / poznámky nedaly jistě
přiřadit. Dočasné soubory jen do vlastního scratchpadu, nikdy do repozitáře.

## Návaznost na 8. svazek a Lespinasse
Terminologii sjednocuj s knihou `secousse-1750` (stejná edice, stejné formule) – při pochybnosti se podívej, jak je
formule přeložena tam (`knihy/secousse-1750/strany/*.yaml`). Pařížští kramáři: termíny jako v `lespinasse-1892`
(mercier = kramář, mercerie = kramářství, gardes = strážci, jurés = přísežní). Mladší znění stanov kramářů,
barvířů, krejčích a jirchářů otiskuje Lespinasse – smíš se o ně opřít při výkladu nejasných slov, ne při přepisu.
