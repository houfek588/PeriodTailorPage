# Zadání pro agenty – bar-1898

Kniha: M. Bär, *Urkunden und Akten zur Geschichte der Verfassung und Verwaltung der Stadt Koblenz bis zum Jahre
1500* (Bonn 1898) – oddíl VIII „Einige Quellen aus dem Bereiche des Handwerks“, s. 225–241. Jazyk originálu
**němčina** (`jazyk: de`): úvod a poznámky editora (1898), koblenzská nařízení 15. stol. ve **středoněmčině**
(moselská franština), v poznámkách **latina**. Závazné jsou `PRAVIDLA_PREKLADU.md`, `PROFIL_OBORU.md` (§ 2.2)
a `poznamky_k_prekladu` v `kniha.yaml`. Tento soubor je doplňuje o praktické pokyny. Sesterská kniha je
**loesch-1907** (kolínské cechovní listiny) – terminologii drž shodnou s ní a s glosářem
(`python -I nastroje/glosar_io.py knihy/bar-1898`; německá vrstva `glosar/jazyky/de.yaml` už existuje).

## Stav stran a úkol
Strany jsou založené **bez bloků** (`stav: chybi_original`, `bloky: []`). Pro každou stranu dávky:
1. **přepiš originál ze skenu** do bloků (`de`) s členěním podle `kniha.yaml`,
2. **přelož** (`cs`); poznámky překladatele `[^n]` do `poznamky` strany jen tam, kde jsou opravdu třeba
   (vysvětlení reálie, nejasného slova, nejistota čtení),
3. nastav `stav: prelozeno`, `overeno_clovekem: false` a spusť
   `python -I -X utf8 nastroje/over_strany.py knihy/bar-1898 <id> … --prisne` (0 CHYB).

## Skeny a OCR
- Plné rozlišení: `raw/skeny-bar/sken-NNNN.png`, NNNN = pole `sken` strany (strana PDF = strana tisku + 26),
  1620 × 2464 px (300 dpi, šedotón z 1bit skenu), oříznuto na sazbu. Čti ve **3 vodorovných pruzích s překryvem**;
  poznámky pod čarou (petit) si v nejistotě vyřízni zvlášť a zvětši 2×. Dočasné soubory jen do **vlastní podsložky**
  scratchpadu (`<scratchpad>/bar-<prvni strana dávky>/`), nikdy do repozitáře:

  ```
  python -I -c "from PIL import Image; import sys; im=Image.open(sys.argv[1]); w,h=im.size; n=3; [im.crop((0,max(0,i*h//n-60),w,min(h,(i+1)*h//n+60))).save(f'{sys.argv[2]}/p{i}.png') for i in range(n)]" raw/skeny-bar/sken-0258.png <tvoje složka>
  ```
- Než stranu přepíšeš, **zkontroluj číslo strany v záhlaví skenu** proti `id` strany.
- Pomocné OCR (Tesseract, model eng): `knihy/bar-1898/zdroje/ocr/<id>.txt`. Je dobré, ale plete ä/ö/ü (ä → a, ü → ii),
  ß → B/fi, zlomky („3^/2“, „2V2“ = 2¹/₂), indexy poznámek (® ² ^ = horní indexy), čísla řádků vkládá do textu.
  Každý řádek porovnej se skenem. Titulní list: `sken-0009`.

## Struktura stránek
| strany | obsah |
|---|---|
| 225–228 | nadpis oddílu VIII (úroveň 1), úvod editora (ševci podle celních rolí 1104 a 1209, hostina ševců, ceny a mzdy); poznámky ¹ ² s latinskými výpisy z Mittelrhein. U.-B. |
| 228 | č. 1 Bestimmungen über Gewicht und Preis des Brodes. 1405 (úroveň 2) |
| 228–234 | č. 2 Bestimmungen des Raths zur Sicherung des Eigenthums in Wald und Feld und über die Höhe der Handwerkerlöhne. 1416 – články 1.–42., poznámky a) b) … o pozdějších změnách. Krejčí § 25–30 (s. 232), kožešník § 21 (s. 231) |
| 234–236 | č. 3 Ordnung der Wollenweber. 1432 – údaj o prameni, nadpis „Ordenonge der wever, daruf sy swerent.“ (úroveň 3), text; pozdější změna z r. 1495 („Item dieser ytzgenant artikel ist verändert …“) |
| 236–238 | č. 4 Ordnung des Raths über die Meisterprüfung der Schneider. 1454, Mai 25 |
| 238 | č. 5 Der Rath bestimmt die eheliche Geburt als Vorbedingung für die Aufnahme in das Schneideramt. 1459, Juni 24 |
| 238–241 | č. 6 Ordnung der Hutmacher. 1471 (poznámka ¹ o kolínském řádu kloboučníků 1397) |
| 241 | **jen konec č. 6** (po „… secundum stilum treverensem.“); č. 7 „Ordnung für die Urtzel-Führer und Schröder“ (vinní šroťáci) **nepřepisuj** |

Záhlaví listiny (číslo, název, na dalším řádku rok/datum) = jeden blok `nadpis` úrovně 2; datum v `cs` česky
(„1454, 25. května“). Číslované články („25. Item sal man …“) = samostatné odstavce, číslo ponech. Úvod editora po
odstavcích podle sazby. Poznámky pod čarou každá zvlášť, `de` i `cs` začínají značkou z tisku (`a)`, `¹`).

## Jazyk nařízení
*Item* = dále / také (v `cs` „Dále …“ nebo „Také …“), *sal / sullent* = má / mají, *ensal / insal* = nemá, *ind /
und* = a, *ader / oder* = nebo, *abe / ab* = jestli, *nyt / nit* = ne, *eyn yclich* = každý, *vurgeschrieven /
vurgenant* = výše psaný / řečený, *herna geschrieven* = níže psaný, *zu virstain* = totiž, *aen / ain argelist* = bez
lsti, *heymsch ind fremde* = domácí i cizí, *vurrechtes* = bez stravy (mzda bez jídla), *in der koste / mit koste* =
se stravou, *dageloyn* = denní mzda, *mitbroit* = příkrm (jídlo k chlebu), *festeldag* = postní den, *fleischdag* =
masitý den, *lichtmisse* = Hromnice, *sente Remeistag* = sv. Remigius (1. 10.), *sente Mertins dach* = sv. Martin,
*halfasten* = polovina půstu. Neznámá slova vykládej z kontextu a z poznámek editora a nejistotu zapiš do zprávy
(případně i poznámkou `[^n]`).

## Zpráva
`knihy/bar-1898/zdroje/kontrola/preklad-<prvni>-<posledni>.md` – přehled stran, nejistá čtení (s citací a číslem
strany), nejasná slova a jak jsi je přeložil, návrhy do glosáře (de → cs, se všemi pravopisnými variantami z tisku).
