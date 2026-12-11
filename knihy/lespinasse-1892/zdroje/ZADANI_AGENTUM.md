# Zadání pro agenty – lespinasse-1892

Kniha: René de Lespinasse, *Les métiers et corporations de la ville de Paris*, sv. II (1892), výběr titulů
III, VIII, IX, XII, XIII, XXVIII, XXIX a XXXVIII (textilní a příbuzná řemesla). Stejný editor a stejná sazba jako
sv. III (kniha `knihy/lespinasse-1897`, už přeložená) – její strany jsou vzorem stylu a terminologie. Jazyk originálu **francouzština** (`jazyk: fr`). Závazné jsou `PRAVIDLA_PREKLADU.md`,
`PROFIL_OBORU.md` a `poznamky_k_prekladu` v `kniha.yaml` (struktura, terminologie, překlad listin a erbů).

## Originál
- Pole `de` ve stranách je **hrubý import OCR Gallica** (`nastroje/archiv/import_lespinasse2.py`): odstavce jsou
  odhadnuté, sloupcová sazba (soupisy aktů, poznámky pod čarou) bývá promíchaná, poznámky pod čarou jsou na konci.
  Text OCR je většinou správný, ale obsahuje chyby (u/n, l/t, f/s, slepená slova, „î1'“ místo „(1)“, chybějící
  iniciály). Originál vždy **porovnej se skenem** a oprav znění, členění i pořadí bloků podle tisku.
- Sken v plném rozlišení: `raw/skeny-lespinasse2/sken-NNNN.png`, kde NNNN = pole `sken` strany (číslo strany PDF,
  strana tisku + 12, od s. 233 + 14, od s. 467 + 16), cca 2500 × 3670 px, černobílý. Celá strana je pro čtení příliš zmenšená – rozřež ji do
  svého scratchpadu na 3–4 vodorovné pruhy (s překryvem) a čti po pruzích, např.:

  ```
  python -I -c "from PIL import Image; import sys; im=Image.open(sys.argv[1]); w,h=im.size; [im.crop((0,max(0,i*h//4-80),w,min(h,(i+1)*h//4+80))).save(f'{sys.argv[2]}/p{i}.png') for i in range(4)]" raw/skeny-lespinasse2/sken-0260.png <scratchpad>/lesp
  ```
- Náhled v knize (`obrazky/sken-NNNN.png`, 800 px) je jen pro web; na čtení nestačí.
- Dlouhé listiny přecházejí přes strany: první odstavec strany, který pokračuje z předchozí, má `pokracovani: true`;
  slovo rozdělené přes hranici stran ponech celé na straně, kde začíná.

## Struktura (viz kniha.yaml)
- `nadpis` uroven 1 = „TITRE XII. MERCIERS.“ / „TITUL XII. KRAMÁŘI.“
- `nadpis` uroven 2 = listina: římské číslo + datum v jednom nadpisu („IV. 1404, 4 janvier.“ / „IV. 1404, 4. ledna.“).
- `nadpis` uroven 3 = jiné vnitřní nadpisy editora (pokud jsou v sazbě samostatně).
- Erb, úvod editora, regest listiny, údaj o prameni, jednotlivé články stanov, jednotlivé položky soupisu aktů a
  poznámky pod čarou „(1) …“ = samostatné bloky `odstavec`. Údaj o prameni (Arch. nat., …; Coll. Lamoignon, …;
  Bibl. nat., ms. fr. …) se nepřekládá – do `cs` zkopíruj stejný text.
- Obrázky (jetony, pečeti) na stranách: pokud v sazbě je vyobrazení, přidej blok `obrazek` jen tehdy, když
  existuje soubor; jinak vyobrazení jen zmiň v poznámce strany. (Výřezy obrázků se nedělají.)

## Konzistence mezi dávkami
Překládá 14 agentů souběžně. Terminologii ber **výhradně** z `kniha.yaml` (TERMINOLOGIE) a z glosáře
(`python -I nastroje/glosar_io.py knihy/lespinasse-1892`, vrstva fr). Když narazíš na termín, který tam není a
opakuje se, zvol překlad, uveď ho při prvním výskytu na straně ve `{…}` a zapiš ho do zprávy (návrh do glosáře).
Názvy řemesel v nadpisech TITRE překládej přesně podle seznamu v kniha.yaml (např. „TITUL XII. KRAMÁŘI.“, „TITUL XXXVIII. ČALOUNÍCI.“).

## Zpráva
`knihy/lespinasse-1892/zdroje/kontrola/preklad-<prvni>-<posledni>.md` – obsah, sporná místa, místa ověřená ve skenu,
vady skenu/OCR, návrhy do glosáře (id, cs, fr tvary, kategorie), osoby a místa pro rejstřík.

## Zvláštnosti 2. svazku
- Tabule s erby merciers (`232a`, sken 245) je samostatná strana: popisek tabule přelož; erby jen popiš v poznámce
  strany (blason vrchního strážce a šesti strážců, rytina z brožury 1674, Carnavalet).
- Kramáři (merciers) obchodovali se vším zbožím, které sami nevyráběli – v listinách jsou dlouhé výčty zboží (látky,
  prýmky, kovové drobnosti, koření). Výčty překládej úplně; neznámé zboží ponech ve {…} a uveď ve zprávě.
- Kde se v listině objevuje stejné ustanovení jako ve sv. III (např. stanovy hedvábníků, stužkařů, krejčích),
  podívej se na tamní překlad (grep v `knihy/lespinasse-1897/strany/`) a drž stejné řešení.
