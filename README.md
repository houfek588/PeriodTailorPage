# Dobové krejčovství – dvojjazyčné edice

Digitální edice krejčovských knih a střihových příruček 14.–17. století – konstrukce kabátců (dubletů), nohavic,
plášťů a dalších oděvů, spotřeba látek a dobové míry: originál (podle skenu tisku či rukopisu – španělsky, německy,
italsky nebo francouzsky) a český překlad, čtené vedle sebe, s poznámkami překladatele, věcným rejstříkem, odkazy
na skeny a exportem do PDF. Seznam knih a zdrojů: [KNIHY.md](KNIHY.md).

Projekt vychází z kódu edice Vojenské manuály (MilitaryManuals); dokumentace postupů (PRAVIDLA_PREKLADU.md,
PRIDANI_KNIHY.md, GLOSAR.md) proto v příkladech občas odkazuje na tamní knihy.

Kód a postupy nejsou vázané na obor: oborová a jazyková specifika jsou v [PROFIL_OBORU.md](PROFIL_OBORU.md),
v glosáři a v `projekt.yaml`. Jak z repozitáře založit edici z jiné oblasti: [NOVY_PROJEKT.md](NOVY_PROJEKT.md).

Web je čistě statický (HTML + CSS + JS, data vložená jako `<script>`), takže:
- **offline**: sestav web (`python -I nastroje/build.py`) a otevři `docs/index.html` dvojklikem,
- **GitHub Pages**: web sestavuje a nasazuje GitHub Actions (`.github/workflows/pages.yml`) při každém pushi do `main`:
  zkontroluje data všech knih (`over_strany.py`; chyba = nenasadí se), spustí `build.py` a nasadí `docs/`.
  Nastavení repozitáře: Settings → Pages → Build and deployment → Source: **GitHub Actions**.
  Na ostatních větvích (`develop`, revize…) a v pull requestech běží stejná kontrola, build a testy bez nasazení
  (`.github/workflows/kontrola.yml`) – chyba se tak ukáže dřív, než se větev sloučí do `main`.
  Lokálně se `docs/` dál sestavuje příkazem `python -I nastroje/build.py` (náhled, offline použití).

## Požadavky
- **Python ≥ 3.9** (CI používá 3.11) a `pip install -r requirements.txt` (PyYAML) – build, kontroly, testy.
- Volitelně `pip install -r requirements-dev.txt` (navíc Pillow pro `optimalizuj_obrazky.py`).
- **Node.js ≥ 18** v PATH pro paritní testy JS × Python (`testy/test_parita_py_js.py`); bez Node se lokálně
  přeskočí, v CI (`VYZADOVAT_NODE=1`) musí proběhnout.
- Testy: `python -m unittest discover -s testy -t .` (testy bez dat – knih, glosáře, `docs/` – se přeskočí;
  v CI `VYZADOVAT_DOCS=1` vyžaduje čerstvě sestavený web).

## Struktura

```
README.md                   tento přehled: struktura, nástroje, postup práce, licence
KNIHY.md                    katalog knih edice a zdroje originálů (instituce, odkaz, licence)
PRIDANI_KNIHY.md            postup přidání nové knihy (podklady → import nebo založení stran → glosář → agenti → build)
PRAVIDLA_PREKLADU.md        obecná pravidla překladu a popis datového formátu (závazné pro lidi i agenty)
PROFIL_OBORU.md             oborový a jazykový profil projektu (terminologie, OCR podle jazyka, dobové reálie, persona agentů)
GLOSAR.md                   architektura třívrstvého sdíleného glosáře
NOVY_PROJEKT.md             kontrolní seznam: jak z tohoto repozitáře založit edici z jiné oblasti
projekt.yaml                nastavení webu: název, autor, kontakt, skupina, sítě, podpora (dar), formulář „nahlásit chybu“,
                            texty webu (uvod, ai_upozorneni, seo, texty čtečky) – popis všech klíčů v projekt.example.yaml
projekt.example.yaml        šablona projekt.yaml bez osobních údajů (povinný je jen `nazev`)
obsah/
  o-projektu.html           text stránky O projektu se zástupnými značkami {{EMAIL}}, {{DAR}}… (projekt.yaml → o_projektu)
glosar/
  zaklad.yaml               1. vrstva glosáře: společné české pojmy, kategorie, poznámky a hledat
  jazyky/<jazyk>.yaml       2. vrstva glosáře: tvary originálu, homonyma, k_rozhodnuti a bez_odkazu podle jazyka (de, en, es, fr, it)
  kontroly.yaml             přijatá rozhodnutí glosáře tohoto projektu, která hlídá testy/test_glosar.py
knihy/
  <kniha>/                  např. fronsberger-1564 (seznam knih: KNIHY.md)
    kniha.yaml              metadata knihy, zdroj skenů, pokyny k překladu (pole: PRIDANI_KNIHY.md § 3)
    glosar.yaml             3. vrstva glosáře: jen knižní specifika, lokální osoby/místa a homonymní priority
    strany/<id>.yaml        ZDROJ PRAVDY: jedna strana tisku = jeden soubor (bloky originál ↔ CS, poznámky)
    obrazky/                vyobrazení, výřezy ze skenu (drevorez-<sken>.jpg …), případně uložené skeny sken-NNNN.jpg
    zdroje/                 text originálu po skenech (ocr_bsb/, ocr_erara/, ocr_ia/, dta/), IIIF manifest,
                            zadání agentům (ZADANI_*.md), zprávy z kontrol (kontrola/)
    SPORNA_MISTA.md         souhrn sporných míst překladu k rozhodnutí
nastroje/
  build.py                  sestavení webu do docs/ (--prisne = chyba YAML shodí build); bez knih vznikne prázdná knihovna
  over_strany.py            kontrola dat (struktura, párování, poznámky, terminologie, obrázky; --prisne pro CI)
  kolize_glosare.py         podklad k rozhodnutí kolizí tvarů glosáře (k_rozhodnuti) → glosar/KOLIZE_K_ROZHODNUTI.md
  over_glosar_odkazy.py     kontrola nefunkčních odkazů {Termín} do glosáře napříč knihami (--souhrn / --detail)
  overeno_clovekem.py       označení stran, které ručně ověřil člověk (pole overeno_clovekem + otisk obsahu)
  overeni.py                otisk obsahu ověřené strany (ochrana proti pozdějším změnám)
  yaml_io.py                sdílené načítání a ukládání YAML stran v jednotném formátu (funkce dump)
  glosar_io.py              třívrstvé slučování glosáře (zaklad ← jazyk ← kniha); samostatně vypíše terminologii knihy
  zaloz_strany.py           založení prázdných stran knihy bez pracovního překladu (převod snímek → list/strana)
  stahni_ocr.py             stažení OCR po skenech: --zdroj bsb (digitale-sammlungen.de), erara (e-rara.ch, + ids.tsv),
                            ia (Internet Archive, djvu.xml) → zdroje/ocr_<zdroj>/NNNN.txt
  dta_strany.py             rozdělení přepisu Deutsches Textarchiv (TEI) po stranách → zdroje/dta/NNNN.txt
  vyrez_drevorezy.py        výřez dřevořezů ze skenu přes IIIF a hOCR (výchozí BSB; --hocr-url/--obrazek-url pro jiný zdroj)
  optimalizuj_obrazky.py    bezpečná optimalizace obrázků v knihy/*/obrazky/ (--zkouska pro náhled úspory; Pillow)
  normalizuj_zkratky.py     sjednocení přepisu zkratek tisku (ꝛc., vñ, …)
  archiv/                   jednorázové importy, migrace a knižní skripty – vzory, ne běžné nástroje
                            (import_*.py, migrace_sken_45899.py, solms_*.py, odkazy_rytiny.py, odkazy_strany.py)
  web/                      šablony a aplikace: kniha.html, index.html, o-projektu.html, hledani.html (+ hledani.js),
                            app.js, app.css, jadro.js = čisté funkce sdílené čtečkou a hledáním, tema.js = světlý/tmavý
                            motiv, fonts.css + fonts/ (variabilní fonty a licence OFL.txt), logo.png, favicon.png, payment_qr.png
testy/                      automatické testy (python -m unittest discover -s testy -t .) – build, validátor, glosář,
                            ověření, parita Python↔JS, invarianty docs/
docs/                       VYGENEROVANÝ web – není v gitu (.gitignore), sestavuje se lokálně i v GitHub Actions; needitovat ručně
.claude/agents/             specializovaní agenti: prepisovac (volitelný přepis/audit OCR proti skenu), prekladatel, kontrola-prekladu
.github/workflows/          pages.yml (kontrola, build, testy, nasazení z main), kontrola.yml (totéž bez nasazení na ostatních větvích)
archiv/                     historické pracovní dokumenty (revize projektu, migrace glosáře)
raw/                        pracovní podklady mimo git (PDF, snímky edic) – .gitignore
requirements.txt            závislosti pro běh (PyYAML); requirements-dev.txt navíc Pillow
.gitattributes              konce řádků LF, binární soubory
```

## Proč YAML po stranách
- čitelný a editovatelný v libovolném editoru, dlouhé texty jako bloky `|-` (jeden odstavec = jeden řádek → přehledné diffy v Gitu),
- jedna strana tisku = jeden soubor → korektury bez zásahu do kódu, snadné dělení práce (shardy po 15–20 stranách),
- každý blok drží originál i překlad pohromadě → zrcadlové zobrazení se nerozjede.

## Postup práce
1. Korektura: uprav `knihy/<kniha>/strany/<id>.yaml` (nebo terminologii v `glosar.yaml`).
2. Kontrola: `python -I nastroje/over_strany.py knihy/fronsberger-1564 [id …]`
3. Ruční ověření: po přečtení a schválení strany `python -I nastroje/overeno_clovekem.py knihy/fronsberger-1564 001r..002v --kdo "jméno"`
   (`--zrusit` zruší, `--prehled` vypíše ověřené a změněné, `--zmeny` porovná s posledním commitem). `stav: zkontrolovano` = strojová kontrola,
   `overeno_clovekem: true` = ověřil člověk; uložený otisk obsahu (`overeno_otisk`) hlídá, aby se ověřená strana už nezměnila
   (změna = chyba v `over_strany.py` i v CI, viz PRAVIDLA_PREKLADU.md § 5).
4. Sestavení webu: `python -I nastroje/build.py`
   Build trvá několik sekund a je deterministický: soubory nesou `?v=<otisk obsahu>`, takže prohlížeč stahuje znovu jen
   to, co se opravdu změnilo, a nezměněná kniha nevytvoří změnu v gitu. Rejstřík v `data.js` ukládá výskyty jako
   `[blok, začátek, konec]` a úryvky skládá prohlížeč; mapa tvarů obsahuje jen tvary z glosáře + výjimky, koncovky
   dopočítá `app.js` (`najdiHeslo`) stejným pravidlem jako `build.py` (`odvod_tvar`).
   Stránka Hledání (`docs/hledani.html`) čte katalog `docs/hledani/katalog.js` (knihy, kapitoly, hesla rejstříků a společný
   glosář = hesla `glosar/zaklad.yaml` použitá aspoň v jedné knize) a plné texty `docs/hledani/<kniha>.cs.js` (překlad) a `<kniha>.or.js` (originál) načítá až při dotazu
   (funguje i z `file://`). Stav je v hashi: `hledani.html#q=…&jazyk=de&stoleti=16&j=cs`, detail hesla `#heslo/<id>`;
   filtry knihovny na `index.html` obdobně `#jazyk=it&stoleti=17&raz=autor`.
5. Náhled: otevři `docs/index.html`, nebo `python -m http.server 8766 --directory docs` a http://localhost:8766/

Nová kniha: vytvoř `knihy/<id>/` se stejnou strukturou (kniha.yaml, glosar.yaml, strany/) – build ji přidá do rozcestníku.
Podrobný postup krok za krokem včetně kontrolního seznamu: [PRIDANI_KNIHY.md](PRIDANI_KNIHY.md).
Pořadí stran určuje pole `sken` (číslo snímku). V `kniha.yaml` nastav `strankovani: folio` (fol. XII r) nebo `strany` (str. 12)
a údaje o skenech (`sken.url_strana`, `sken.url_obrazek` s {sken}/{sken4}/{sken5}/{sirka}, `sken.paticka`).

Katalog knih (zvláštnosti vydání, převod snímek → list/strana, uložené skeny) a zdroje originálů s licencemi:
[KNIHY.md](KNIHY.md).

## Web
- čtení po **kapitolách** (`#/kap/<id>`) i po **stranách tisku** (`#/strana/018r`), šipky ← → listují,
- předěl strany uvnitř kapitoly: folio, číslo skenu, levá/pravá strana, odkaz na samostatnou stranu a na sken,
- přepínač **Originál / Jen překlad** (klávesa O), světlý/tmavý režim,
- **věcný rejstřík** (`#/rejstrik`) s ukázkami vět, odkazy na kapitolu i stranu; termíny v textu vedou do rejstříku,
- **odkazy na jiné strany** (značka `[[id strany|text]]`), např. z textu na tabuli s mědirytinou – s náhledem obrázku po najetí myší,
- **hledání** v překladu i originálu bez ohledu na diakritiku,
- **PDF** (`#/tisk`): výběr kapitol nebo rozsahu stran, jen překlad / originál + překlad, tisk přes „Uložit jako PDF“.

## Verzování webu
Číslo verze je v `projekt.yaml` (pole `verze`) a zobrazuje se v patičce všech stránek. Formát MAJOR.MINOR.PATCH,
první vydaná verze 1.0.0. Po změně verze spusť `python -I nastroje/build.py`.

| Číslo | Kdy zvýšit | Příklad |
|---|---|---|
| třetí (PATCH) | opravy překladu a drobné úpravy | 1.0.0 → 1.0.1 |
| druhé (MINOR) | nová funkce webu nebo větší část ověřená člověkem | 1.0.1 → 1.1.0 |
| první (MAJOR) | nová kniha nebo zásadní přestavba | 1.1.0 → 2.0.0 |

Při zvýšení vyššího čísla se nižší nulují (1.2.3 → 1.3.0 → 2.0.0).

## Licence
Současný stav (žádný soubor `LICENSE` zatím v repozitáři není):
- **Kód a český překlad** (nástroje, šablony webu, testy, dokumentace, překlady, poznámky a glosář): licence
  **zatím nebyla zvolena – rozhodne autor projektu** (pak přibude soubor `LICENSE`). Bez ní nemají ostatní
  výslovné svolení kód ani překlady dál užívat.
- **Fonty** v `nastroje/web/fonts/` (Open Sans, Montserrat, Josefin Sans): SIL Open Font License 1.1,
  text licence a autoři v `nastroje/web/fonts/OFL.txt`.
- **Lavater** (`lavater-1651`): německý text vychází z přepisu Deutsches Textarchiv pod **CC BY-SA 4.0**
  (`knihy/lavater-1651/kniha.yaml` → `sken.licence`); úpravy převzatého textu se šíří pod stejnou licencí.
- **Skeny a náhledy** se řídí podmínkami institucí, které je zpřístupňují (BSB, SBB, BLB, e-rara, BNE, BnF/Gallica,
  Internet Archive…): převážně Public Domain Mark, u některých NoC-NC (jen nekomerční užití, BSB), CC BY 4.0 (BNE)
  nebo nekomerční užití s uvedením zdroje (Gallica). Licence je u každé knihy v `kniha.yaml` (`sken.licence`,
  `sken.paticka`) a v [KNIHY.md](KNIHY.md). Skeny uložené v repozitáři (`obrazky/sken-NNNN.jpg`, výřezy) přebírají
  podmínky své instituce.
