# Zadání pro agenty – thierry-1853

Kniha: Augustin Thierry, *Recueil des monuments inédits de l'histoire du Tiers État*, 1re série, Région du Nord, t. II
(Paříž 1853) – výběr třiceti kusů (listin s komentáři editora) pro textilní a oděvní řemesla v Amiens 1400–1578.
Jazyk originálu **francouzština** (`jazyk: fr`). Závazné jsou `PRAVIDLA_PREKLADU.md`, `PROFIL_OBORU.md` (§ 2.3)
a `poznamky_k_prekladu` v `kniha.yaml` (přepis, struktura, poznámky, terminologie). Tento soubor je doplňuje
o praktické pokyny.

## Stav stran a úkol
Strany jsou založené **bez bloků** (`stav: chybi_original`, `bloky: []`). Tvůj úkol pro každou stranu dávky:
1. **přepsat originál ze skenu** do bloků (`de`) s přesným členěním podle `kniha.yaml`,
2. **přeložit** (`cs`), poznámky překladatele `[^n]` do `poznamky` strany jen tam, kde jsou opravdu třeba
   (vysvětlení reálie, nejistota čtení, oprava tiskové chyby),
3. nastavit `stav: prelozeno`, `overeno_clovekem: false`, a spustit
   `python -I -X utf8 nastroje/over_strany.py knihy/thierry-1853 <id> … --prisne` (0 CHYB).

## Skeny a OCR
- Plné rozlišení: `raw/skeny-thierry2/sken-NNNN.png`, kde NNNN = pole `sken` strany (strana PDF = strana tisku + 84).
  Sken je oříznutý na zrcadlo sazby (cca 2550 × 3130 px, šedotón). Pro čtení si ho rozřež do svého scratchpadu na
  **4 vodorovné pruhy s překryvem**:

  ```
  python -I -c "from PIL import Image; import sys; im=Image.open(sys.argv[1]); w,h=im.size; n=4; [im.crop((0,max(0,i*h//n-90),w,min(h,(i+1)*h//n+90))).save(f'{sys.argv[2]}/p{i}.png') for i in range(n)]" raw/skeny-thierry2/sken-0460.png <scratchpad>/thi
  ```
- Pomocný text: `knihy/thierry-1853/zdroje/ocr/<id>.txt` (textová vrstva Gallica, `pdftotext -layout`). V souvislém
  textu je většinou dobrá – hodí se jako výchozí text, ale **každý řádek porovnej se skenem**: OCR slepuje slova
  („condempnéen“), plete číslice a římská čísla (xi.v = xlv), akcenty, ſ/f, a hlavně **promíchává řádky** tam, kde
  je sazba ve dvou sloupcích (poznámky pod čarou) nebo kde jsou kurzívní vsuvky – takové úseky jsou v OCR nečitelný
  shluk písmen a musí se přepsat ze skenu.
- Náhled v knize (`obrazky/sken-NNNN.png`, 1100 px) je jen pro web.

## Kusy edice (strany tisku)
Hranice jsou určené z OCR (číslo kusu a nadpis), **ověř je na skenu**. Číslo kusu je římské (u několika kusů
ho OCR nezachytilo – doplň ze skenu).

| strany | kus | poznámka |
|---|---|---|
| 26–30 | XIII. Ordonnances de l'échevinage d'Amiens relatives aux métiers des maçons, des tisserands et des savetiers | přepiš a přelož celý kus (všechna tři řemesla); s. 26 nahoře konec XII. – vynech; s. 30 od XIV. vynech |
| 49–52 | XX. Statuts des parmentiers d'Amiens (1408) | s. 52 od XXI. patří další kus |
| 52–53 | XXI. Ordonnance … relative au métier des tondeurs de draps | |
| 53–54 | XXII. Ordonnance … relative aux drapiers d'Amiens | s. 54 od XXIII. vynech |
| 58–59 | XXVII. Ordonnance complémentaire … sur le métier de draperie | s. 58 nahoře jiný kus – vynech; s. 59 od XXVIII. vynech |
| 91–92 | XXXIII. Statuts complémentaires de la corporation des tisserands | s. 92 od XXXIV. vynech |
| 110–112 | XLIV. Statuts de la corporation des pourpointiers (1429) | s. 113 začíná XLV. |
| 150–151 | LIX. Ordonnance … sur le métier de la draperie (1442) | s. 151 od LX. vynech |
| 178–183 | LXXIII. Ordonnance … sur le métier de bonneterie | s. 183 od LXXIV. vynech |
| 193–195 | LXXX. Seconde ordonnance … sur le métier des chaussetiers | s. 195 od LXXXI. patří další kus |
| 195–197 | LXXXI. Ordonnance … sur le métier des pareurs de draps (1449) | s. 197 od LXXXII. vynech |
| 216–218 | XCI. Statuts additionnels des chaussetiers d'Amiens | s. 218 od XCII. vynech |
| 245–248 | CIII. Statuts des tapissiers d'Amiens (1461) | s. 248 od CIV. vynech |
| 278–282 | CXIII. Statuts des tondeurs de draps (1464) | s. 282 od CXIV. vynech |
| 376–384 | CXLIV. Statuts des sayeteurs d'Amiens (1480) | s. 376 nahoře konec CXLIII. – vynech; s. 384 od CXLV. vynech |
| 440–445 | CLXIII. Statuts des chapeliers d'Amiens (1491) | s. 445 od CLXIV. (pigniers) vynech |
| 453–457 | CLXVII. Statuts des hautelisseurs d'Amiens (1492) | s. 458 začíná CLXVIII. |
| 459–463 | CLXIX. Nouveaux statuts des drapiers et pareurs d'Amiens (1494) | s. 463 od CLXX. vynech |
| 472–475 | CLXXIII. Statuts des fabricants de houppes à faire sayette (1496) | s. 475 od CLXXIV. patří další kus |
| 475–480 | CLXXIV. Ordonnance … sur le métier de draperie (1498) | s. 480 od CLXXV. vynech |
| 488–493 | CLXXIX. Nouveaux statuts des tisserands d'Amiens (1502) | kus končí na s. 493 (s. 494 vyřazena) |
| 540–550 | CLXXXIX. Nouveaux statuts des sayeteurs d'Amiens (1511) | s. 540 nahoře konec předchozího kusu – vynech; s. 550 od CXC. vynech |
| 559–561 | CXCV. Ordonnance … pour interdire aux sayeteurs … (1518) | s. 561 od CXCVI. vynech |
| 595–598 | CCIX. Ordonnance de François Ier relative au commerce de sayeterie (1537) | s. 595 nahoře konec jiného kusu – vynech; kus končí na s. 598 (s. 599 vyřazena) |
| 708–711 | CCLIII. Ordonnance … portant réunion des métiers de couturier et de pourpointier | s. 711 od CCLIV. vynech |
| 782–789 | CCLXXV. Statuts des sayeteurs drapants (1570) | s. 782 nahoře konec předchozího kusu – vynech |
| 790–792 | CCLXXVI. Ordonnance … relative au métier de la draperie d'Amiens (1570) | kus končí na s. 792 |
| 804–806 | CCLXXXII. Édit royal qui exempte les sayeteries d'Amiens de l'apposition d'un nouveau sceau (1572) | s. 806 od CCLXXXIII. vynech |
| 809–815 | CCLXXXIV. Ordonnance … relative au métier de sayeterie (1573) | s. 816 začíná CCLXXXV. |
| 903–908 | CCXCVI. Ordonnance … relative aux sayeteurs (1578) | s. 908 od CCXCVII. vynech |

Strana, na které po ověření nezůstane nic z vybraného kusu (ani poznámka), dostane `bloky: []`, `stav: prelozeno`
a poznámku strany „Strana neobsahuje text vybraného kusu.“ – a zapiš to do zprávy (stranu pak editor vyřadí).
Patří-li poznámka pod čarou na krajní straně k cizímu kusu (podle čísla odkazu), vynech ji.

## Konzistence mezi dávkami
Překládá několik agentů souběžně. Terminologii ber **výhradně** z `kniha.yaml` (TERMINOLOGIE) a z glosáře
(`python -I nastroje/glosar_io.py knihy/thierry-1853`, vrstva fr + knižní `glosar.yaml`). Formule drž jako
v hotových listinách edice `knihy/secousse-1755` (stejné období, stejný typ textu): „Item.“ na začátku článků
ponech jako „Item,“ / „Item.“ podle tisku, „Premierement“ = „Předně“. Termín, který tam není a opakuje se, přelož,
uveď při prvním výskytu na straně ve `{…}` a zapiš do zprávy (návrh do glosáře). Kde editor v komentáři nebo
poznámce vysvětluje slovo, drž se v překladu jeho výkladu.

## Zpráva
`knihy/thierry-1853/zdroje/kontrola/preklad-<prvni>-<posledni>.md` – přehled kusů a stran, nejistá čtení
(s citací a číslem strany), tiskové chyby, návrhy do glosáře (fr → cs) a místa, kde se poznámky nedaly jistě
přiřadit. Dočasné soubory jen do vlastního scratchpadu, nikdy do repozitáře.
