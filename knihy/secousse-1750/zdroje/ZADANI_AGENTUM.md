# Zadání pro agenty – secousse-1750

Kniha: *Ordonnances des rois de France de la troisième race*, sv. VIII (vyd. Secousse, Paříž 1750) – výběr jedenácti
listin Karla VI. pro textilní a oděvní řemesla. Jazyk originálu **francouzština** (`jazyk: fr`). Závazné jsou
`PRAVIDLA_PREKLADU.md`, `PROFIL_OBORU.md` (§ 2.3) a `poznamky_k_prekladu` v `kniha.yaml` (přepis, struktura,
marginálie, poznámky, terminologie). Tento soubor je doplňuje o praktické pokyny.

## Stav stran a úkol
Strany jsou založené **bez bloků** (`stav: chybi_original`, `bloky: []`). Tvůj úkol pro každou stranu dávky:
1. **přepsat originál ze skenu** do bloků (`de`) s přesným členěním podle `kniha.yaml`,
2. **přeložit** (`cs`), poznámky překladatele `[^n]` do `poznamky` strany jen tam, kde jsou opravdu třeba
   (vysvětlení reálie, nejistota čtení, oprava tiskové chyby),
3. nastavit `stav: prelozeno`, `overeno_clovekem: false`, a spustit
   `python -I -X utf8 nastroje/over_strany.py knihy/secousse-1750 <id> … --prisne` (0 CHYB).

## Skeny
- Plné rozlišení: `raw/skeny-secousse/sken-NNNN.png`, kde NNNN = pole `sken` strany (strana PDF = strana tisku + 25),
  2481 × 3508 px, šedotónový (původně 1 bit). Folio s drobnou sazbou: celá strana je na čtení příliš zmenšená.
  Rozřež ji do svého scratchpadu na **5 vodorovných pruhů s překryvem** a čti po pruzích; okrajový sloupec
  (marginálie: CHARLES VI., datum, glosy) je vlevo u sudých a vpravo u lichých stran – v případě nejistoty si ho vyřízni
  zvlášť a zvětši:

  ```
  python -I -c "from PIL import Image; import sys; im=Image.open(sys.argv[1]); w,h=im.size; n=5; [im.crop((0,max(0,i*h//n-90),w,min(h,(i+1)*h//n+90))).save(f'{sys.argv[2]}/p{i}.png') for i in range(n)]" raw/skeny-secousse/sken-0573.png <scratchpad>/sec
  ```
- Pomocné OCR (Tesseract, anglický model): `knihy/secousse-1750/zdroje/ocr/<id>.txt`. Hodí se jako výchozí text pro
  přepis, ale **neopisuj ho naslepo**: dlouhé ſ čte jako *f* (fouffifant → souffisant, meftier → mestier, Maiftres →
  Maistres; pozor, skutečné *f* zůstává: faire, fait, fil, foulon), zaměňuje e/c, n/u, rn/m, ztrácí akcenty
  (Réglement, à, é v příčestích), vkládá do řádků slova z okrajového sloupce („CHARLES“, „VI.“, „à Paris, en“, glosy)
  a míchá dva sloupce poznámek. Každý řádek porovnej se skenem.
- Náhled v knize (`obrazky/sken-NNNN.png`, 1100 px) je jen pro web.

## Listiny a krajní strany
| strany tisku | listina | poznámka |
|---|---|---|
| 141–145 | (a) Réglement pour les Ouvriers qui font des Cardes dans la Ville de Rouen (Août 1397; v tisku nadpis s odkazem „(c)“) | s. 141: nahoře konec latinské listiny pro opatství Cluny a její poznámky – vynech; s. 145: konec listiny (s. 146 začíná jiná listina) |
| 297–301 | (a) Confirmation d'un Réglement fait pour les Tisserands de la Ville de Rouen (Octobre 1398) | s. 297: nahoře konec listiny o pokutách Châteletu – vynech |
| 301–302 | (a) Lettres qui permettent aux Chaussetiers de Paris, de vendre des Chausses garnies d'aiguillettes & de lanieres (Octobre 1398) | s. 302: dole začátek listiny o věnných statcích královny – vynech |
| 332–334 | (a) Réglement pour la Draperie de Provins (Juillet 1399) | s. 332: nahoře konec listiny pro vévodu orleánského – vynech |
| 334–339 | (a) Réglement pour les Draps qui se fabriqueront & vendront dans la Ville d'Abbeville (Juillet 1399) | |
| 339–343 | (a) Réglemens pour les Tailleurs de la Ville de Rouen (Juillet 1399) | s. 343: konec listiny (s. 344 už patří listině pro Montpellier) |
| 384–389 | (a) Statuts pour les Tailleurs de la Ville de Troyes (Mai 1400) | s. 384: nahoře konec darování Château-Thierry – vynech; s. 389: konec listiny (Romans začíná až na s. 390) |
| 507–509 | (a) Confirmation des Statuts du Métier des Tondeurs de Draps de la Ville de Rouen (Avril 1402) | s. 509 až do „Donné…“ a podpisu |
| 513–514 | (a) Lettres qui reglent l'usage qui sera fait des deniers communs du métier de Foulons & des Lanneurs de la Ville de Lormoye (Mai 1402) | s. 513: nahoře konec listiny o daních (Aides) – vynech; s. 514: po podpisu začíná listina pro Chaumont sur Yonne – vynech |
| 548–553 | (a) Réglement pour la Communauté des Tailleurs de Paris (Décembre 1402) | s. 548: nahoře konec listiny pro Cerny – vynech; s. 553: dole listina pro Hôpital du Saint-Esprit – vynech |
| 606–611 | (a) Confirmation des Statuts des Tissutiers de la Ville de Rouen (Juillet 1403) | s. 606: nahoře konec listiny pro Grenoble – vynech; s. 611: dole listina pro Charlemesnil – vynech |

Hranice listin ověř na skenu (nadpis „(a) …“ v kurzívě, nad ním vodorovná linka). Poznámky v sazbě „NOTE(S)“ patří
k listině podle písmen odkazů; poznámky jiné listiny na téže straně vynech.

## Konzistence mezi dávkami
Překládá několik agentů souběžně. Terminologii ber **výhradně** z `kniha.yaml` (TERMINOLOGIE) a z glosáře
(`python -I nastroje/glosar_io.py knihy/secousse-1750`, vrstva fr). Termín, který tam není a opakuje se, přelož,
uveď při prvním výskytu na straně ve `{…}` a zapiš do zprávy (návrh do glosáře). Kde editor v poznámce vysvětluje
slovo (např. *Gipponniers*, *Estouffes*, *Bourres*, *Doublet*), drž se v překladu jeho výkladu.

## Zpráva
`knihy/secousse-1750/zdroje/kontrola/preklad-<prvni>-<posledni>.md` – přehled stran, nejistá čtení (s citací
a číslem strany), tiskové chyby, návrhy do glosáře (fr → cs) a místa, kde se marginálie / poznámky nedaly jistě
přiřadit. Dočasné soubory jen do vlastního scratchpadu, nikdy do repozitáře.
