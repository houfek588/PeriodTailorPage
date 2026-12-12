# Zadání pro agenty – thierry-1870

Kniha: Augustin Thierry (ed. F. Bourquelot a Ch. Louandre), *Recueil des monuments inédits de l'histoire du Tiers
État*, 1re série, Région du Nord, t. IV (Paříž 1870) – výběr listin s komentáři editorů pro textilní a oděvní řemesla
v Abbeville (a v Doullens a Rue), 13.–18. století. Jazyk originálu **francouzština** (`jazyk: fr`). Závazné jsou
`PRAVIDLA_PREKLADU.md`, `PROFIL_OBORU.md` (§ 2.3) a `poznamky_k_prekladu` v `kniha.yaml` (přepis, struktura,
poznámky, terminologie). Tento soubor je doplňuje o praktické pokyny.

Navazuje na hotovou knihu **`knihy/thierry-1853`** (týž edice, Amiens) – její přeložené strany jsou vzorem pro formu
bloků, formule a terminologii (viz `knihy/thierry-1853/zdroje/ZADANI_REVIZE.md`, tabulka sjednocených termínů).

## Stav stran a úkol
Strany jsou založené **bez bloků** (`stav: chybi_original`, `bloky: []`). Tvůj úkol pro každou stranu dávky:
1. **přepsat originál ze skenu** do bloků (`de`) s přesným členěním podle `kniha.yaml`,
2. **přeložit** (`cs`), poznámky překladatele `[^n]` do `poznamky` strany jen tam, kde jsou opravdu třeba
   (vysvětlení reálie, nejistota čtení, oprava tiskové chyby, výklad pikardského tvaru),
3. nastavit `stav: prelozeno`, `overeno_clovekem: false`, a spustit
   `python -I -X utf8 nastroje/over_strany.py knihy/thierry-1870 <id> … --prisne` (0 CHYB).

## Skeny a OCR
- Plné rozlišení: `raw/skeny-thierry4/sken-NNNN.png`, kde NNNN = pole `sken` strany (strana PDF = strana tisku + 15).
  Sken je oříznutý na zrcadlo sazby (1918 × 2491 px, šedotón). Pro čtení si ho rozřež do svého scratchpadu na
  **4 vodorovné pruhy s překryvem** (drobná sazba listin a poznámek klidně na 5–6):

  ```
  python -I -c "from PIL import Image; import sys; im=Image.open(sys.argv[1]); w,h=im.size; n=4; [im.crop((0,max(0,i*h//n-70),w,min(h,(i+1)*h//n+70))).save(f'{sys.argv[2]}/p{i}.png') for i in range(n)]" raw/skeny-thierry4/sken-0326.png <scratchpad>/thi
  ```
- Pomocný text: `knihy/thierry-1870/zdroje/ocr/<id>.txt` – strojové OCR (Tesseract, anglický model). Pořadí řádků
  je dobré, ale **chybí francouzská diakritika** (é → e, à → a), plete ſ/f, c/e, ii/u, římská čísla a číslice
  (xxiiii → xxum), horní indexy a kurzívu. Ber ho jen jako vodítko; **každé slovo ověř na skenu** a diakritiku
  doplň podle tisku (pozor: listiny mají archaický pravopis bez akcentů – „estre“, „eschevins“, „aprentis“, ale
  „passé“, „trouvé“ podle tisku).
- Náhled v knize (`obrazky/sken-NNNN.png`, 1100 px) je jen pro web.

## Kusy edice (strany tisku)
Hranice jsou určené z OCR, **ověř je na skenu**. Kusy jsou číslované římsky, **v každém století znovu od I.**
(oddíly „XIIᵉ et XIIIᵉ siècle“, „XIVᵉ siècle“, …); číslo opiš ze skenu (OCR ho často zkomolí nebo vynechá).

| strany | kus (oddíl; čísla ověřena na skenu) | krajní strany |
|---|---|---|
| 29 | XII. Ordonnance … relative au prix des draps (XIIᵉ–XIIIᵉ s.) | s. 29 nahoře konec XI. a od XIII. dole – vynech |
| 52–53 | XXVIII. Ordonnance … relative à la filature au rouet (XIIIᵉ s.) | s. 52 nahoře jiný kus – vynech; s. 53 od XXIX. vynech |
| 66–67 | II. Ordonnance … relative aux draps fabriqués dans cette ville (XIVᵉ s., 1300) | s. 67 od dalšího kusu (rozhodnutí o měšťanství žen) vynech |
| 69–70 | V. Ordonnance … relative à la draperie de cette ville et à celle de Saint-Riquier | s. 70 od „Sentence … violation d'un acte d'assurement“ vynech |
| 71–72 | VII. Jugements de l'échevinage … en matière de contravention industrielle | s. 71 nahoře jiný kus – vynech; s. 72 od „Charte d'Édouard Iᵉʳ“ vynech |
| 130–133 | XXII. Ordonnance … pour le règlement du métier de draperie | s. 130 začíná kus až dole – horní část vynech; s. 133 od XXIII. vynech |
| 233–237 | III. Lettre de Jean, dauphin et comte de Ponthieu, sur le métier des teinturiers (XVᵉ s.) | s. 233 nahoře kus II. – vynech; s. 237 od IV. vynech |
| 243 | IX. Ordonnance … sur le métier des chaussetiers | jen tento kus; nahoře konec VIII., dole X. – vynech |
| 249–254 | XVI. Statuts des bonnetiers d'Abbeville | s. 249 nahoře konec XV. – vynech; s. 254 od XVII. vynech |
| 311–314 | L. Statuts des parementiers, pourpointiers et tailleurs (vers 1480) | s. 311 nahoře „Ampliation … des serruriers“ – vynech; s. 314 od LI. vynech |
| 320–323 | LV. Statuts des chapeliers | s. 320 nahoře konec LIV. – vynech |
| 323–325 | LVI. Statuts des vayriers-fourreurs | s. 325 od „Délibération … relative au messager“ vynech |
| 332–334 | LXII. Statuts des drapiers-chaussetiers (konec XVᵉ s.) | s. 332 nahoře konec předchozího kusu – vynech; s. 335 začíná XVIᵉ siècle |
| 341–347 | III. Statuts des peintres, tailleurs d'images, plombiers verriers, brodeurs, tapissiers et enlumineurs (XVIᵉ s.) | s. 341 nahoře konec I. – vynech; s. 347 od IV. (zlatníci) vynech |
| 359–366 | VII. Statuts des sayeteurs (1518) | s. 366 od „Ordonnance … relative à l'exercice de diverses professions“ vynech |
| 504–510 | V. Statuts des tailleurs d'habits (1644) (XVIIᵉ s.) | s. 504 nahoře konec IV. (canonniers) – vynech |
| 510–511 | VI. Note relative à l'établissement … de la manufacture royale de draps fins d'Abbeville, dite de Van Robais | |
| 511–512 | VII. Délibération … relative aux ordonnances de Louis XIV sur les manufactures d'étoffes (1670) | s. 512 od dalšího kusu vynech |
| 524–525 | V. Budget d'un ouvrier tisseur d'Abbeville en 1764 (XVIIIᵉ s.) | s. 524 nahoře konec předchozího kusu (milice) – vynech; s. 525 od „Tableau des institutions“ vynech |
| 624–625 | II. Document relatif à une caisse de secours établie par les drapiers de Doullens | s. 624 nahoře případně konec charty – vynech; s. 625 od „Procès-verbal“ vynech |
| 668 | V. Note relative à la draperie de Rue | s. 668 od VI. „Décisions … en matière de droit civil“ vynech |

Titulní list (`titul`, PDF 6) přepiš a přelož jako v `knihy/thierry-1853/strany/titul.yaml`.

Strana, na které po ověření nezůstane nic z vybraného kusu (ani poznámka), dostane `bloky: []`, `stav: prelozeno`
a poznámku strany „Strana neobsahuje text vybraného kusu.“ – a zapiš to do zprávy (stranu pak editor vyřadí).
Patří-li poznámka pod čarou na krajní straně k cizímu kusu (podle čísla odkazu), vynech ji. Začíná-li kus na
předchozí (nezařazené) straně – číslo kusu nebo začátek komentáře –, napiš to do zprávy.

## Konzistence mezi dávkami
Překládá několik agentů souběžně. Terminologii ber **výhradně** z `kniha.yaml` (TERMINOLOGIE), z tabulky
sjednocených termínů v `knihy/thierry-1853/zdroje/ZADANI_REVIZE.md` a z glosáře
(`python -I nastroje/glosar_io.py knihy/thierry-1870`, vrstva fr + knižní `glosar.yaml`). Formule drž jako
v `knihy/thierry-1853`: „Item,“ na začátku článků ponech, „Premierement“ = „Předně“, „le dit / ledit“ = „řečený“.
Termín, který tam není a opakuje se, přelož, uveď při prvním výskytu na straně ve `{…}` a zapiš do zprávy (návrh do
glosáře). Kde editor v komentáři nebo poznámce vysvětluje slovo, drž se v překladu jeho výkladu.

Pikardské tvary 13.–14. století (le = la, se = sa, chil = celui, faiche = fasse, ki = qui, kief = chef, cose =
chose, as = aux, sen = son) překládej podle smyslu; nejistý výklad dej do poznámky a do zprávy.

## Zpráva
`knihy/thierry-1870/zdroje/kontrola/preklad-<prvni>-<posledni>.md` – přehled kusů a stran (s ověřeným číslem kusu),
nejistá čtení (s citací a číslem strany), tiskové chyby, návrhy do glosáře (fr → cs) a místa, kde se poznámky nedaly
jistě přiřadit. Dočasné soubory jen do vlastního scratchpadu, nikdy do repozitáře. Glosáře ani cizí strany neměň.
