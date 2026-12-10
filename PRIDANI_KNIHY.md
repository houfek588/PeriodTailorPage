# Postup přidání nové knihy

Návod shrnuje, jak se do edice dostává nová kniha – s pracovním překladem, který se importuje (vzory
`lavater-1651`, `fronsberger-1564`), i jen z odkazu na digitalizaci, kdy originál přepíšou a přeloží agenti (vzory
`ott-1530`, `wintzenberger-1588`; viz [rychlý postup](#0-kniha-jen-z-odkazu-na-digitalizaci)). Zvláštnosti všech knih
(rukopisy, uložené skeny, nesouvislá id stran) jsou v [KNIHY.md](KNIHY.md). Pravidla překladu a formát dat popisuje
[PRAVIDLA_PREKLADU.md](PRAVIDLA_PREKLADU.md), obor a jazyky originálu [PROFIL_OBORU.md](PROFIL_OBORU.md), obecnou
strukturu a nástroje [README.md](README.md). Tady je pořadí kroků a na co si dát pozor.

Na konci je [kontrolní seznam](#kontrolní-seznam).

---

## 0. Kniha jen z odkazu na digitalizaci

Stačí zadání typu „Přidej knihu, odkaz: https://www.digitale-sammlungen.de/de/view/bsb…“. Pracovní překlad
není potřeba – originál se přepíše z OCR a skenu, přeloží a zreviduje agenty. Postup (podrobnosti v dalších oddílech):

1. **Metadata a úplnost skenu** (§ 1, § 3): z titulního listu, katalogu (VD16/VD17, OPAC knihovny) a IIIF manifestu.
   Projdi skeny (zmenšený náhled všech snímků), najdi desky, prázdné strany, předsádku, tabule, zdvojené nebo
   chybějící listy a převod **snímek → list/strana** (ověř na signaturách archů a kustodách na několika místech).
2. **Složka a `kniha.yaml`** zkopírované z podobné knihy (Ott = nefoliovaný tisk, Solms = foliace, Bern = stránkování).
   Do `poznamky_k_prekladu` struktura knihy (úrovně nadpisů) a terminologická rozhodnutí specifická pro knihu.
3. **OCR**: `python -I nastroje/stahni_ocr.py --zdroj bsb knihy/<kniha> <bsb-id>` (uloží i manifest do `zdroje/`;
   jiné zdroje `--zdroj erara|ia`, § 4).
4. **Prázdné strany**: `python -I nastroje/zaloz_strany.py knihy/<kniha> --od <sken> --do <sken> --prvni <sken listu 1> --titul <sken> --vynech <prázdné> --zkouska`,
   ověř výpis podle skenu a spusť bez `--zkouska`. Předsádku před listem 1 (věnování, předmluva) založ ručně.
5. **Glosář** zkopírovaný z knihy stejného období (§ 6).
6. **Zadání agentům** `zdroje/ZADANI_AGENTUM.md` (vzor `knihy/wintzenberger-1588/zdroje/`): zdroj originálu, převod
   snímků, zvláštnosti skenu, struktura, terminologie, kam ukládat zprávy a dočasné soubory.
7. **Překlad**: agenti `prekladatel` v dávkách po 20–25 stranách souběžně (§ 8), každý se svým podadresářem
   scratchpadu. Pak hranice dávek, glosář z návrhů ve zprávách, dřevořezy (§ 7).
8. **Revize**: `zdroje/ZADANI_REVIZE.md` (vzor `knihy/wintzenberger-1588/zdroje/`) se závazným sjednocením termínů
   napříč dávkami a agenti `kontrola-prekladu` nad celou knihou → `stav: zkontrolovano`.
9. **Dokončení** (§ 9–10): nepropojené termíny do glosáře, `SPORNA_MISTA.md`, `over_strany.py`, build, kontrola
   v prohlížeči, KNIHY.md, paměť projektu.

**Výchozí volby, na které se není třeba ptát:** překlad + revize celé knihy; plynulost „středně“ (PRAVIDLA § 3);
dřevořezy jako výřezy s popisem a přepisem nápisů; výchozí terminologie podle PROFIL_OBORU.md; prázdné strany
vynechat; tiskové chyby ponechat s poznámkou.

**Rozhoduje autor projektu** – práce se kvůli tomu nezastavuje: agent zvolí výchozí řešení, pokračuje a na konci
ho vyjmenuje v závěrečné zprávě nebo v `SPORNA_MISTA.md`: český název knihy (`nazev` – agent navrhne věcný překlad
titulu), odchylky od výchozí terminologie, nejasná místa textu, vady exempláře (chybějící listy – hledat jinou
digitalizaci?), zvýšení verze webu (dělá autor). Zeptat se předem je namístě jen tehdy, když by špatná volba
znamenala předělat velkou část práce (např. dvě různá vydání téhož díla).

**Limity použití:** agenti ukládají stranu po straně a zprávu píší na konci. Když dávka spadne na limit, pokračuje
se zprávou téže dávce (ne novým agentem) – strany se stavem `prelozeno` / `zkontrolovano` jsou hotové.

---

## 1. Podklady

| Co | Kde vzít | Poznámka |
|---|---|---|
| **Sken originálu** | BSB/MDZ (digitale-sammlungen.de) – IIIF obrázky i OCR přes API; e-rara; Internet Archive; Deutsches Textarchiv; SBB, BLB, BNE, Gallica… | Google Books automatický přístup blokuje – nepoužitelné pro skripty. Knihovny bez IIIF nebo s blokovaným automatickým přístupem (SBB, BNE, Gallica): náhledy z PDF uložit do `obrazky/sken-NNNN.jpg` (KNIHY.md). |
| **Text originálu** | OCR skenu (BSB hOCR, e-rara, Internet Archive), hotový přepis (DTA TEI) nebo kritická edice; bez OCR přepis ze skenu (agent `prepisovac`) | Ruční přepis (DTA) je přesnější než OCR – pak se v něm nic „neopravuje“. |
| **Pracovní překlad** | Export z Google Docs do `.md` (uložit mimo `knihy/`, např. do `raw/` – mimo git) | Archiv, po importu se už needituje. |
| **Licence** | Stránka skenu / přepisu | Uvádí se v `kniha.yaml` (`sken.licence`, `sken.paticka`). |

**Ověř úplnost skenu dřív, než mu uvěříš.** U Fronspergera starší digitalizace (= Google Books) tiše
vynechala tři dvojstrany a vypadalo to jako chyba foliace. Kontroluj návaznost textu, kustody (první slovo další
strany pod sazbou) a signatury archů. Když existuje víc digitalizací, vyber tu úplnou. Když žádná úplná není,
založ chybějící stranu ručně se `sken` sousední strany (řazení) a polem `sken_jinde` (obrázek, odkaz a popis
jiného exempláře nebo přetisku – vzor `knihy/cornazzano-1520/strany/051v.yaml`).

---

## 2. Složka knihy

```
knihy/<autor>-<rok>/          id knihy: malá písmena bez diakritiky, autor-rok (je i v adrese webu)
  kniha.yaml                  metadata, zdroj skenů, pokyny k překladu
  glosar.yaml                 terminologie = věcný rejstřík
  strany/<id>.yaml            jedna strana tisku = jeden soubor (zdroj pravdy)
  obrazky/                    vyobrazení (dřevořezy, mědirytiny, obrázky z pracovního překladu)
  zdroje/                     OCR / přepis po stranách, manifest, zprávy z kontrol, zadání pro agenty
  SPORNA_MISTA.md             souhrn sporných míst k rozhodnutí (vzniká při kontrole)
```

Build zařadí do rozcestníku každou složku v `knihy/`, která má `kniha.yaml` – nic dalšího se registrovat nemusí.

---

## 3. `kniha.yaml`

Nejjednodušší je zkopírovat `kniha.yaml` z knihy s podobným číslováním a přepsat ho.

Build kontroluje jen **povinné** klíče (chybí-li, skončí čitelnou chybou): `nazev`, `sken.url_strana`, `sken.url_obrazek`.
Ostatní jsou volitelné – co chybí nebo je prázdné, se na webu nevypíše. Pole, která čte build (`nastroje/build.py`)
nebo čtečka (`nastroje/web/app.js`):

| Pole | Význam |
|---|---|
| **`nazev`** | český název (vybírá autor projektu) – povinné |
| `id` | stejné jako název složky (chybí = název složky) |
| `nazev_orig`, `podtitul` | původní název a podtitul z titulního listu (úvod čtečky, O edici, PDF) |
| `autor`, `rok` | titulek, SEO, řazení Knihovny podle roku a filtr století (`rok` může být text, bere se první 3–4místné číslo) |
| `autor_razeni` | klíč abecedního řazení v Knihovně („Příjmení, Jméno“; chybí = `autor`) |
| `autor_zivot`, `vydani`, `rozsah`, `katalog` (zpětně `vd16`) | bibliografické údaje na úvodu čtečky a v O edici (VD16/VD17, počet listů/stran) |
| `jazyk` | jazyk originálu (chybí = `projekt.yaml` → `vychozi_jazyk`): `de`, `it`, `fr` (`norm_fr` / `normFr`: bez diakritiky, u/v, i/j/y, œ → oe, zdvojená písmena, koncovky -s/-x), `en` (vlastní normalizace raně novověké angličtiny `norm_en` / `normEn` s koncovkami -s/-es), `es` (normalizace jako u francouzštiny, vlastní koncovky) nebo jiný kód z registru `JAZYKY` v `build.py` (obecná normalizace); řídí normalizaci tvarů v glosáři (`build.py` → `NORM`, `app.js` → `vyberNorm`), jazykovou vrstvu glosáře, popisky webu a kontrolu OCR. Vlastní normalizace jazyka = doplnit ji v obou souborech, `JAZYKY` a paritní test |
| `popis` | 2–3 věty o obsahu – rozcestník a popis pro vyhledávače (chybí = `projekt.yaml` → `seo.kniha`) |
| `prekladatel` | kdo/jak překládal (úvod čtečky) |
| `strankovani` | `folio` (tisk číslovaný po listech → „fol. XII r“, id stran `012r`; výchozí) nebo `strany` (→ „str. 12“, id `012`) |
| `strankovani_poznamka` | jen u `strany`: dovětek věty o stránkování na stránce „O edici“ (např. „předsádka … čísla nemají“) |
| `strany_poznamka`, `zdroj_textu` | vysvětlení číslování (přehled stran) a původu textu originálu (stránka „O edici“) |
| `titul_popisek` | popisek úvodního obrázku místo „Titulní list“ (rukopis bez titulu) |
| `predsadka` | id stran předsádky; build z něj bere jen **první** id = strana, na které začíná oddíl „Titulní list“ (chybí = `titul`, prázdný seznam `[]` = bez titulního listu). Pořadí stran určuje `sken`, ne tento seznam |
| `sken.url_strana`, `sken.url_obrazek` | **povinné**: odkaz na stránku skenu v prohlížeči knihovny a adresa obrázku (IIIF nebo relativní cesta `obrazky/sken-{sken4}.jpg`); zástupné znaky `{sken}`, `{sken4}`, `{sken5}` (číslo snímku doplněné nulami na 4/5 číslic), `{erara_id}`, u obrázku `{sirka}` |
| `sken.instituce`, `sken.kratce`, `sken.portal`, `sken.signatura`, `sken.id`, `sken.url_dilo` | popisky a odkazy u skenu (úvod čtečky, náhled skenu, O edici, seznam zdrojů na stránce O projektu); `sken.id` je i `{id}` pro `vyrez_drevorezy.py` |
| `sken.licence`, `sken.paticka` | licence skenů („O edici“) a text patičky čtečky (chybí = „Sken: <instituce>“) |
| `sken.zaklad_id`, `sken.id_skoky` | `{erara_id}` = `zaklad_id` + číslo skenu; `id_skoky: {sken_od: nový základ}` pro nesouvislá id (e-rara, Internet Archive – § 4) |
| `preklad_paticka`, `preklad_o_edici`, `pravopis_poznamka`, `rejstrik_podnadpis` | přepis textů čtečky z `projekt.yaml` → `texty` pro tuto knihu (stejný klíč přímo v `kniha.yaml`; `''` text vypne) |
| `poznamky_k_prekladu` | pokyny pro překladatele a kontrolory (na web se neexportuje): zdroj originálu, úrovně nadpisů (co je díl/kniha = 1, kapitola = 2, podnadpis = 3), zvláštnosti knihy |

Informativní pole, která žádný nástroj nečte (pro lidi a agenty): `sken.poznamka` (převod snímek → list/strana, § 4),
`sken.urn`, `sken.doi`, `jazyk_orig` (slovní označení jazyka) apod.

Pořadí stran na webu určuje **pole `sken`** (číslo snímku) v každé straně – předsádka, tabule i errata se tak
zařadí samy tam, kde jsou ve skenu.

---

## 4. Text originálu po stranách

Do `zdroje/` připrav text originálu rozdělený podle snímků (`NNNN.txt`, NNNN = `sken`). Podle toho čerpají import,
překladatel i kontrola úplnosti.

- **OCR z BSB:** `python -I nastroje/stahni_ocr.py --zdroj bsb knihy/<kniha> <bsb-id>` → `zdroje/ocr_bsb/NNNN.txt`
  a IIIF manifest `zdroje/manifest_<bsb-id>.json` (je potřeba pro výřezy obrázků). Cílovou podsložku změní `--slozka`.
- **OCR z Internet Archive:** `python -I nastroje/stahni_ocr.py --zdroj ia knihy/<kniha> <ia-id>` → `zdroje/ocr_ia/NNNN.txt`
  (NNNN = číslo listu skenu = číslo souboru `_NNNN.jp2`). Obrázky přes IIIF
  `https://iiif.archive.org/iiif/<ia-id>%24<sken>/…` (server přesměrovává – `curl -L`), stránka v prohlížeči
  archive.org má číslo n = sken − 1 (`sken.zaklad_id: -1` a `{erara_id}` v `url_strana`; vzor `knihy/della-valle-1528`).
  OCR archivu bývá u starých tisků špatné – agenti pak přepisují ze skenu. Nástroj `vyrez_drevorezy.py` počítá s hOCR
  a IIIF (výchozí BSB, jiný zdroj přes `--hocr-url` / `--obrazek-url`, § 7); u zdrojů bez hOCR vyříznou obrázky přímo
  překladatelé (zadání v `ZADANI_AGENTUM.md` Della Valla).
- **OCR z e-rara:** `python -I nastroje/stahni_ocr.py --zdroj erara knihy/<kniha> <titleinfo-id> [--portal zut]` →
  `zdroje/ocr_erara/NNNN.txt`, `ids.tsv` (sken → id strany) a `zdroje/manifest_<id>.json`. Id stran e-rara nejsou
  vždy souvislá: v `kniha.yaml` je `sken.zaklad_id` + `sken.id_skoky: {sken_od: id_prvni_strany − sken_od}` (výpočet
  `erara_id` v `app.js`, vzor `knihy/dubellay-1553`). Obrázky přes IIIF `https://www.e-rara.ch/i3f/v20/<id>/…`.
- **Přepis DTA:** stáhnout TEI XML ručně v prohlížeči (web DTA má ochranu proti robotům – neobcházet ji),
  uložit do `zdroje/` a `python -I nastroje/dta_strany.py knihy/<kniha> zdroje/<soubor>.xml` → `zdroje/dta/NNNN.txt`
  (typografické znaky se rovnou převedou: ſ→s, uͤ→ü, ꝛ→r).
- **Bez OCR a bez IIIF** (rukopisy, knihovny, které automatický přístup blokují): skeny stran z PDF knihovny ulož jako
  `obrazky/sken-NNNN.jpg` (`sken.url_obrazek: obrazky/sken-{sken4}.jpg`) a originál přepíše agent `prepisovac`
  (vzory `knihy/hohenspach-1577`, `knihy/vega-1569`, `knihy/albrecht-1555`).
- Najdi převod **číslo strany/listu → číslo snímku** (u Fronspergera list N r = snímek 7 + 2N) a zapiš ho do
  `sken.poznamka`. Ověř ho na několika místech napříč knihou.

---

## 5. Strany (`strany/*.yaml`)

**Id stran:**
- foliace: `001r`, `001v` …; stránkování: `001` … (tři číslice, odpovídá číslu v tisku),
- nečíslované části slovně: `titul`, `venovani-1`, `predmluva-1`, `vyklad-1`, `errata` …,
- samostatné tabule s rytinami: `tab-01` …, `frontispis`.

**Import pracovního překladu.** Importy jsou jednorázové a psané pro konkrétní dokument – pro novou knihu
zkopíruj vzor z `nastroje/archiv/import_lavater.py` (přepis DTA) nebo `nastroje/archiv/import_md.py` (OCR) a uprav:
- rozpoznání značek stran v `.md` (každý dokument je značí jinak),
- seznam předsádky a tabulí (u Lavatera `PREDSADKA`, `TABULE`, `ZAVER`),
- párování odstavců DE ↔ CS (zrcadlové párování je nejdůležitější pravidlo – PRAVIDLA § 1).

Import zapíše `zdroje/import_report.txt` – projdi ho: chybějící strany, nespárované bloky (`zarovnat: true`),
hvězdičkové termíny `[X]*` (= podle autora překladu sem patří poznámka).

Strany, které v pracovním překladu chybí, se založí prázdné (`stav: chybi_original`) a doplní je agent.
**Bez pracovního překladu** založ všechny strany nástrojem `nastroje/zaloz_strany.py` (viz § 0, bod 4).
Každá strana začíná s `overeno_clovekem: false`.

Pozor na **slova rozdělená přes hranici stran**: celé slovo patří na stranu, kde končí (PRAVIDLA § 1).

---

## 6. Glosář (`glosar/` + `knihy/<kniha>/glosar.yaml`)

Glosář je třívrstvý (podrobně viz [GLOSAR.md](GLOSAR.md)): `glosar/zaklad.yaml` (české pojmy) ← `glosar/jazyky/<jazyk>.yaml`
(tvary originálu) ← `knihy/<kniha>/glosar.yaml` (knižní specifika). Build na web dává jen hesla, která se v knize skutečně vyskytují.

- **Nová kniha už nekopíruje stovky společných hesel:** stačí založit minimalistický `knihy/<kniha>/glosar.yaml` (`hesla: []`)
  a přidat jen lokální osoby/místa nebo homonymní priority.
- **Zákazy (`nepouzivat`) platí jen pro svůj pojem:** validátor hlásí zakázaný výraz jen v bloku, jehož originál obsahuje
  tvar daného hesla (např. „desátník“ u Rottmeister, ne u Corporal). Proto musí mít heslo vyplněné tvary originálu.
- **Kolize tvarů** (tvar vede na dvě hesla) hlídá `testy/test_glosar.py`; podklad k rozhodnutí s výskyty a skutečnými překlady
  vygeneruje `python -I nastroje/kolize_glosare.py` → `glosar/KOLIZE_K_ROZHODNUTI.md`.
- **Přehled závazné terminologie knihy** (sloučené všechny tři vrstvy): `python -I nastroje/glosar_io.py knihy/<kniha>` (`--pozn` i s poznámkami).
- **Nové obecné pojmy a tvary** doplň do `glosar/zaklad.yaml` a `glosar/jazyky/<jazyk>.yaml` (pro nový jazyk založ `glosar/jazyky/<jazyk>.yaml`).
- `tvary` (nebo zpětně `de`) = tvary z tisku. Koncovky podle jazyka (u němčiny pádové ‑n, ‑en, ‑e, ‑s, ‑es, ‑er, ‑ern, ‑em)
  build doplní sám, ostatní varianty pravopisu (Ygel/Igel, Lärmen/Lermen) je třeba vypsat.
- Tvar, který se odvodí koncovkou chybně (Massen ≠ Maß), dej do `bez_odkazu` (v jazykovém nebo knižním souboru).
- `hledat` = regulární výrazy českých tvarů pro rejstřík. U obecných slov (velitel, stráž) nech `[]` – rejstřík
  pak ukáže jen místa označená termínem v `{…}`.

Glosář upravuje jen hlavní relace (ne agenti v dávkách) – agenti návrhy hesel píšou do svých zpráv.
Nefunkční odkazy `{Termín}` v textu ověř skriptem `python -I nastroje/over_glosar_odkazy.py knihy/<kniha>`.

---

## 7. Obrázky

- **Dřevořezy v sazbě**: blok `typ: obrazek, soubor: drevorez-<sken>.jpg` a `python -I nastroje/vyrez_drevorezy.py knihy/<kniha>`
  (výřez přes IIIF podle mezer v hOCR; rozměry skenů z `zdroje/manifest_<id>.json`). Výchozí zdroj je BSB, jiný IIIF
  zdroj s hOCR nastav šablonami `--hocr-url` a `--obrazek-url` (pole `{id}` = `sken.id`, `{sken}`, `{region}`).
  Výsledek vždy zkontroluj okem; ruční výřez `--region sken:x,y,w,h` (více výřezů oddělených středníkem),
  existující soubory přepíše `--prepsat`.
- **Tabule s rytinami**: každá jako samostatná strana (`tab-NN`) s blokem `obrazek` a podrobným `popis`
  (co zobrazuje, popisky a písmena, ke kterým stranám patří). Obrázky stáhnout ze skenu do `obrazky/`.
- Každý obrázek potřebuje `popis` – je to text pro čtečky i pro PDF.

---

## 8. Překlad a kontrola (agenti)

1. Napiš **`zdroje/ZADANI_AGENTUM.md`** – čím se kniha liší od ostatních: zdroj originálu, číslování a id stran,
   adresa skenu, vady skenu, terminologické zvláštnosti, kam ukládat zprávy. (Vzor s pracovním překladem:
   `knihy/lavater-1651/zdroje/ZADANI_AGENTUM.md`, bez něj: `knihy/wintzenberger-1588/zdroje/ZADANI_AGENTUM.md`.)
   Pro korekturu celé knihy napiš **`zdroje/ZADANI_REVIZE.md`** se sjednocením termínů napříč dávkami.
2. Rozděl strany do **dávek po 15–25 stranách** podle kapitol.
3. Volitelně u knih se slabým či chybějícím OCR (např. Internet Archive, hustá fraktura) nebo pro zpětnou kontrolu originálu: nejprve agent **`prepisovac`** (vizuální kontrola skenu a čistý přepis `de` + struktura bloků → `stav: chybi_preklad`, bez zásahu do `cs`). U ručního přepisu DTA nebo velmi čistého BSB OCR tento krok přeskoč.
4. Nepřeložené strany: agent **`prekladatel`**. Přeložené: agent **`kontrola-prekladu`** (věrnost, plynulost,
   terminologie podle glosáře, párování, úplnost originálu). Dávky mohou běžet souběžně, každá jen nad svými stranami.
5. Zprávy z dávek jsou v `zdroje/kontrola/<dávka>.md`. Z nich:
   - zapracuj návrhy do glosáře a sjednoť terminologii napříč knihou (hromadné záměny skriptem, jen kde to originál potvrzuje),
   - vyřeš **hranice dávek** – sousední agenti se občas neshodnou, na které straně končí odstavec nebo rozdělené slovo,
   - sepiš otevřené otázky do `SPORNA_MISTA.md` (rozhoduje autor projektu).
6. Hotové strany mají `stav: zkontrolovano` (= strojová kontrola). `overeno_clovekem` agenti nikdy nenastavují.

---

## 9. Odkazy v textu

- **Termíny do rejstříku** `{Termín}` – po buildu změř, kolik termínů zůstalo bez hesla, a nejčastější doplň do glosáře.
- **Odkazy na strany** `[[id|text]]` (PRAVIDLA § 4):
  - knihy se stránkováním: archivní skript `python -I nastroje/archiv/odkazy_strany.py knihy/<kniha>` označí
    „Čti s. 5“, „str. 58–59“, „3. strany“ (nejdřív `--zkouska`; psaný pro Lavatera, u jiné knihy zkontroluj vzory).
    Ověř, že čísla v textu odpovídají stránkování **tohoto** vydání – části převzaté ze starších vydání (u Lavatera
    starší pokyn knihaři) mohou počítat jinak; takové strany dej do `VYNECHAT`.
  - odkazy na tabule s rytinami podle vlastního číslování knihy – vzor `nastroje/archiv/odkazy_rytiny.py`.

---

## 10. Kontrola, build, vydání

```bash
python -I nastroje/over_strany.py knihy/<kniha>
```

```bash
python -I nastroje/build.py
```

- `over_strany.py` musí skončit s 0 chybami; varování projdi (nepoměr délek DE/CS, nespárované bloky, zakázané termíny).
- Náhled: `docs/index.html` dvojklikem, nebo server `python -m http.server 8766 --directory docs`.
  Projdi rozcestník, obsah (úrovně nadpisů), několik stran v zrcadlovém zobrazení, rejstřík, hledání, PDF a odkazy na sken.
- **Verzi webu** v `projekt.yaml` zvyšuje autor projektu – nová kniha = první číslo (MAJOR), viz README › Verzování.
- Do [KNIHY.md](KNIHY.md) (Katalog / Zdroje) doplň knihu a zdroj originálu s licencí, do paměti projektu rozhodnutí o terminologii.
- `docs/` je generovaný – needitovat ručně (případné ruční úpravy přenést do šablon v `nastroje/web/`).

**Ruční ověření** probíhá průběžně po vydání: kdo stranu přečte a schválí, spustí
`python -I nastroje/overeno_clovekem.py knihy/<kniha> 001..010 --kdo "jméno"` (rozsah `od..do` v pořadí skenů).

---

## Kontrolní seznam

- [ ] sken je úplný (návaznost textu, kustody, signatury), vady skenu (chybějící / zdvojené listy) popsané
      v `strany_poznamka`, licence zapsaná
- [ ] český název knihy navržený a uvedený v závěrečné zprávě (autor projektu ho může změnit v `kniha.yaml`)
- [ ] `knihy/<id>/kniha.yaml` – povinné `nazev`, `sken.url_strana`, `sken.url_obrazek`; metadata, `strankovani`, `poznamky_k_prekladu`
- [ ] text originálu po snímcích v `zdroje/` (OCR nebo DTA) a převod strana → snímek ověřený na několika místech
- [ ] import pracovního překladu, `import_report.txt` prošlý, chybějící strany založené – nebo bez pracovního
      překladu všechny strany založené `zaloz_strany.py` (převod ověřený `--zkouska`)
- [ ] glosář: knižní `glosar.yaml` jen se specifiky (lokální osoby/místa, homonymní priority, `bez_odkazu`), obecné pojmy do `glosar/`
- [ ] obrázky: dřevořezy vyříznuté a zkontrolované, tabule jako `tab-NN` s popisem
- [ ] `zdroje/ZADANI_AGENTUM.md` a `ZADANI_REVIZE.md`, dávky přeloženy a zkontrolovány, zprávy v `zdroje/kontrola/`
- [ ] terminologie sjednocená, hranice dávek vyřešené, `SPORNA_MISTA.md` sepsané
- [ ] nepropojené termíny doplněné do glosáře, odkazy na strany a tabule označené
- [ ] `over_strany.py` bez chyb, `build.py` proběhl, web prošlý v prohlížeči
- [ ] KNIHY.md doplněné (katalog, zdroj, licence); verzi v `projekt.yaml` (MAJOR) zvýší autor projektu
