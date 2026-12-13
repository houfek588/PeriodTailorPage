# Zadání pro agenty – loesch-1907

Kniha: H. von Loesch, *Die Kölner Zunfturkunden nebst anderen Kölner Gewerbeurkunden bis zum Jahre 1500*, sv. II
(Bonn 1907) – výběr oddílů textilních a oděvních řemesel. Jazyk originálu **němčina** (`jazyk: de`): záhlaví
a poznámky editora (1907), listiny v **kolínské středohornoněmčině** 13.–15. stol., místy **latina**. Závazné jsou
`PRAVIDLA_PREKLADU.md`, `PROFIL_OBORU.md` (§ 2.2) a `poznamky_k_prekladu` v `kniha.yaml` (přepis, struktura, poznámky,
terminologie). Tento soubor je doplňuje o praktické pokyny. První německá kniha edice – jazyková vrstva glosáře `de`
je zatím prázdná, terminologii ber z `kniha.yaml`.

## Stav stran a úkol
Strany jsou založené **bez bloků** (`stav: chybi_original`, `bloky: []`). Tvůj úkol pro každou stranu dávky:
1. **přepsat originál ze skenu** do bloků (`de`) s přesným členěním podle `kniha.yaml`,
2. **přeložit** (`cs`), poznámky překladatele `[^n]` do `poznamky` strany jen tam, kde jsou opravdu třeba
   (vysvětlení reálie nebo nejasného kolínského slova, nejistota čtení),
3. nastavit `stav: prelozeno`, `overeno_clovekem: false`, a spustit
   `python -I -X utf8 nastroje/over_strany.py knihy/loesch-1907 <id> … --prisne` (0 CHYB).

## Skeny a textová vrstva
- Plné rozlišení: `raw/skeny-loesch/sken-NNNN.png`, kde NNNN = pole `sken` strany (strana PDF = strana tisku + 7),
  1550 × 2108 px (400 dpi, malý oktáv), oříznuto na sazbu. Čti ji ve **3 vodorovných pruzích s překryvem**
  (poznámky pod čarou jsou drobným písmem – v případě nejistoty si je vyřízni zvlášť a zvětši 2×):

  ```
  python -I -c "from PIL import Image; import sys; im=Image.open(sys.argv[1]); w,h=im.size; n=3; [im.crop((0,max(0,i*h//n-60),w,min(h,(i+1)*h//n+60))).save(f'{sys.argv[2]}/p{i}.png') for i in range(n)]" raw/skeny-loesch/sken-0392.png <scratchpad>/loe
  ```
- Textová vrstva PDF (OCR Google): `knihy/loesch-1907/zdroje/ocr/<id>.txt`. Je to dobrý výchozí text, ale **neopisuj ho
  naslepo**: plete ü/ü/ii/u, ö/o, ä/a, rn/m, c/e, n/u, ſ, f/t, čísla řádků a horní indexy poznámek vkládá do textu,
  záhlaví stránky čte jako text, marginálie vkládá doprostřed řádků a slova rozdělená spojovníkem nespojuje. Každý řádek
  porovnej se skenem.
- Náhled v knize (`obrazky/sken-NNNN.png`, 1100 px) je jen pro web. Titulní list: `sken-0005`.

## Struktura stránky (doplněk ke kniha.yaml)
- **Nadpis oddílu** (řemeslo, centrovaný, tučně: „Schneider (Schröder)¹.“) = `nadpis` úroveň 1. V dodatcích (s. 572–585)
  stejně, jen v `cs` připoj „ – dodatky“: „Kožešníci (Buntwörter a Pelzer) – dodatky“.
- **Záhlaví listiny** („610. (1397—1409) um September 1³. Das Domkapitel bekundet, …“, větší písmo) = `nadpis`
  úroveň 2, celé záhlaví jako jeden blok (i když je na několika řádcích). Číslo listiny a případné písmeno („591 A.“)
  ponech. Datum v `cs` česky: „610. (1397–1409) kolem 1. září³. Dómská kapitula osvědčuje, že …“.
- **Mezititulky v listině** („Van dem gare.“, „I.“, „II.“, nadpisy článků v nařízeních) = `nadpis` úroveň 3.
- **Marginálie editora** (drobné obsahové poznámky na okraji vedle odstavce: „Prüfung der Tuchfarbe.“) = samostatný
  `odstavec` hned PŘED odstavcem, u jehož začátku stojí; `de` přesně podle tisku, `cs` překlad, bez dalších značek.
- **Text listiny**: odstavce podle sazby (odsazení), články („1.“, „2. Vort …“, „§ 3“) samostatně. Čísla řádků na okraji
  (5, 10, 15 …) vynech.
- **Údaj o prameni** (petitem pod listinou: „Bürgeraufnahmebuch C 655 f. 23'. Ohne näheres Datum gedruckt Quellen I
  S. 172.“) = samostatný odstavec. Signatury a citace v `cs` ponech, vysvětlující slova přelož.
- **Poznámky pod čarou**: nejdřív textové s písmeny („a) et slichteren ist …“), pak věcné s čísly („¹ Vgl. n. 23 § 2 …“),
  každá jako samostatný `odstavec`; v `de` i `cs` začínají značkou z tisku (`a)`, `¹`). Odkazy v textu piš horními
  indexy Unicode (¹ ² ³ ⁴ ⁵ ⁶ ⁷ ⁸ ⁹ ⁰, ᵃ ᵇ ᶜ ᵈ ᵉ ᶠ ᵍ ʰ ⁱ ʲ ᵏ ˡ ᵐ ⁿ ᵒ ᵖ ʳ ˢ ᵗ ᵘ ᵛ ʷ ˣ ʸ ᶻ). Nadpis „POZNÁMKY“ nepřidávej.
- **Pokračování**: odstavec nebo poznámka přecházející z předchozí strany = `pokracovani: true`. Slovo rozdělené přes
  hranici stran ponech celé na straně, kde začíná.
- Kurzívu editora (v poznámkách citované slovo pramene) nevyznačuj.

## Oddíly a krajní strany
Na krajních stranách je i konec nebo začátek **jiného řemesla** – ten nepřepisuj ani nepřekládej (ani jeho poznámky).
Hranice jsou určené podle obsahu svazku a OCR – **ověř je na skenu** (nadpis oddílu je centrovaný tučný řádek).

| strany tisku | oddíl | krajní strany |
|---|---|---|
| 98–102 | Decklaken- und Scharzenweber | 98: nahoře konec Dachdecker – vynech; 102: od nadpisu „Drechsler“ vynech |
| 104–108 | Färber | 104: nahoře konec Drechsler – vynech |
| 152–162 | Garnmacherinnen | 152: nahoře konec Fleischer – vynech |
| 163–210 | Gewandschneider (Waitmenger) | 162/163 hranice s Garnmacherinnen; 210: konec před „Goldschmiede“ |
| 261 | Goldspinnerinnen | nahoře konec Goldschmiede, dole začátek Gürtelmacher – vynech |
| 288–292 | Hutmacher | 288: nahoře konec Harnischmacher – vynech |
| 307–313 | Kürschner (Buntwörter und Pelzer) | 307: nahoře konec Kupferschläger; 313: od „Lederzurichter“ vynech |
| 322–331 | Leineweber; 331 Leinwandhändler (Leinengewandschneider) | 322: nahoře konec Lederzurichter; 331: od „Lohgerber“ vynech |
| 355–359 | Sacktuchweber (Ziechenweber) | 355: nahoře konec Riemschneider – vynech |
| 360–375 | Sartuchweber (Baumwoll- oder Barchentweber) | |
| 376 | Schleier-(Kopftuch-)weber | od nadpisu „Schmiede“ vynech |
| 385–394 | Schneider (Schröder) | 385: nahoře konec Schmiede (je-li) – vynech |
| 418–420 | Seidspinnerinnen | 418: nahoře konec Schwertfeger – vynech |
| 421–434 | Seidweberinnen (Seidmacherinnen) | 434: od „Steinmetzen“ vynech (je-li) |
| 456 | Tirteiweber (Tircherchmacher) | nahoře konec Taschenmacher – vynech |
| 457–463 | Tuchscherer (Schorren) | |
| 463 | Waidhändler (Waidner) | |
| 464–470 | Wappensticker | 470: od „Weinknechte“ vynech (je-li) |
| 478–528 | Wollenweber (Gewandmacher) | 478: nahoře konec Gesellschaft Windeck – vynech; 528: od „Nachträge“ vynech |
| 572 | dodatky: Kürschner, Leineweber | ostatní řemesla na straně vynech |
| 576 | dodatky: Seidfärber (keine Zunft), Seidweberinnen | ostatní vynech |
| 580–585 | dodatky: Tirteiweber, Tuchscherer, Wappensticker, Wollenweber | 580: Steinmetzen vynech; 585: od „Bäcker“ vynech |

Strana, na které po ověření nezůstane nic z vybraného oddílu (ani poznámka), dostane `bloky: []`, `stav: prelozeno`
a poznámku strany „Strana neobsahuje text vybraného oddílu.“ – a zapiš to do zprávy.

## Jazyk listin
Kolínština 14.–15. stol.: *ind* = a, *of* = nebo / jestli, *neit / niet* = ne, *sall / soilen* = má / mají, *wilch* =
který, *so wat* = cokoli, *dat* = to / že, *vort* = dále, *vurs., vurg.* = výše řečený (zkratky ponech v `de`),
*v. r.* = *van raide* (z rady; *unse herren v. r.* = naši páni z rady), *b. m.* = *burgermeister*, *gaffel* = gaffel,
*ampt* = cech, *amptzmeister* = cechmistr, *broeder* = bratři (členové cechu), *boisse / boesse* = pokuta, *penninc* =
peník, *m.* = marka, *s.* = šilink, *d.* = peník, *gulden* = zlatý, *elle* = loket, *doich / tuch* = sukno, *gewant* =
sukno (zboží), *wullen* = vlněný, *lijnen* = lněný, *ferwen / verwen* = barvit, *weide* = boryt, *roede* = mořena,
*alluin* = kamenec. Neznámá slova vykládej z kontextu a z poznámek editora, nejistotu zapiš do zprávy (a v překladu
případně poznámkou `[^n]`). Latinu překládej také. Pravopis tisku (včetně velkých a malých písmen a editorovy
interpunkce) zachovej.

## Konzistence mezi dávkami
Překládá několik agentů souběžně. Terminologii ber **výhradně** z `kniha.yaml` (TERMINOLOGIE) a z glosáře
(`python -I nastroje/glosar_io.py knihy/loesch-1907`). Termín, který tam není a opakuje se, přelož, uveď při prvním
výskytu na straně ve `{…}` v podobě z tisku a zapiš do zprávy (návrh do glosáře). Stejné formule (záhlaví listin,
„unse herren v. r. hain verdragen“ = naši páni z rady se usnesli, „Actum …“, „Datum …“) překládej stejně. Opakující
se editorovy zkratky: R.-V. = nařízení rady, Urk. = listina, Abschr. = opis, Orig. = originál, Perg. = pergamen,
Pap. = papír, Bl. = list, f. = fol., S. = s., n./nn. = č., Vgl. = srov., Vorl. = předloha.

## Zpráva
`knihy/loesch-1907/zdroje/kontrola/preklad-<prvni>-<posledni>.md` – přehled stran, nejistá čtení (s citací a číslem
strany), nejasná kolínská slova a jak jsi je přeložil, návrhy do glosáře (de → cs, včetně všech pravopisných
variant z tisku) a místa, kde se poznámky nedaly jistě přiřadit. Dočasné soubory jen do vlastního scratchpadu, nikdy
do repozitáře.
