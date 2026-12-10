# Založení projektu z jiné oblasti

Kontrolní seznam, jak z tohoto repozitáře založit novou dvojjazyčnou edici (originál podle skenu ↔ český překlad)
z jiného oboru. Kód, testy, workflows a agenti jsou obecné; oborová a projektová data se vyměňují. Co je obecné
a co oborové: obecná pravidla [PRAVIDLA_PREKLADU.md](PRAVIDLA_PREKLADU.md), oborový profil [PROFIL_OBORU.md](PROFIL_OBORU.md),
glosář [GLOSAR.md](GLOSAR.md), postup přidání knihy [PRIDANI_KNIHY.md](PRIDANI_KNIHY.md).

---

## 1. Nový repozitář bez historie

Historie tohoto repozitáře (knihy, revize) do nového projektu nepatří. Nejjednodušší je vyexportovat jen potřebné
soubory z posledního commitu (necommitnuté změny `git archive` nevezme – nejdřív commitni) a založit nový repozitář:

```bash
mkdir ../NovaEdice
git archive --format=tar HEAD nastroje testy .github .claude obsah glosar \
    README.md PRAVIDLA_PREKLADU.md PROFIL_OBORU.md GLOSAR.md PRIDANI_KNIHY.md NOVY_PROJEKT.md KNIHY.md \
    projekt.example.yaml requirements.txt requirements-dev.txt .gitignore .gitattributes | tar -x -C ../NovaEdice
cd ../NovaEdice
git init -b main
```

## 2. Co zkopírovat

- [ ] `nastroje/` – build, kontroly, nástroje a `web/` (šablony, aplikace, fonty). `nastroje/archiv/` je volitelný:
      jednorázové importy a knižní skripty (`import_md.py`, `import_lavater.py`, `odkazy_strany.py`, `odkazy_rytiny.py`…)
      slouží jen jako vzory pro PRIDANI_KNIHY.md § 5 a § 9. Bez nich v tom návodu vzory smaž nebo nahraď.
- [ ] `testy/` – testy bez dat (knih, glosáře, `docs/`) se samy přeskočí.
- [ ] `.github/workflows/` (`pages.yml`, `kontrola.yml`) a `.claude/` (`agents/`, `launch.json` = náhledový server `docs/`).
- [ ] `obsah/` (text stránky O projektu – vyměnit, § 4).
- [ ] Dokumentace: `README.md`, `PRAVIDLA_PREKLADU.md`, `GLOSAR.md`, `PRIDANI_KNIHY.md`, `NOVY_PROJEKT.md`;
      `PROFIL_OBORU.md` a `KNIHY.md` jako šablony k přepsání.
- [ ] `projekt.example.yaml`, `requirements.txt`, `requirements-dev.txt`, `.gitignore`, `.gitattributes`.

## 3. Co vynechat (nebo vyprázdnit)

- [ ] `knihy/*` – všechny knihy (první kniha se přidá podle PRIDANI_KNIHY.md, viz § 5 níže).
- [ ] `docs/` (generovaný web, v `.gitignore`), `raw/` (pracovní podklady mimo git), `__pycache__/`.
- [ ] Pracovní soubory projektu: `archiv/` (revize a migrace tohoto projektu), `prvotni_zadani.txt`,
      `glosar_Schilling.csv`, `glosar/KOLIZE_K_ROZHODNUTI.md` (generovaný). V `.gitignore` nahraď jejich jména vlastními.
- [ ] Obsah glosáře – ponech jen kostru:
      - `glosar/zaklad.yaml`: vlastní `kategorie` (§ 4) a `hesla: []`,
      - `glosar/jazyky/<jazyk>.yaml` jen pro jazyky nového projektu, každý s `bez_odkazu: []`, `homonyma: {}`,
        `k_rozhodnuti: {}`, `tvary: {}`,
      - `glosar/kontroly.yaml` vyprázdnit (ponechat úvodní komentář, `hesla: {}`, `nesmi_existovat: []`,
        `jazykove_vrstvy: []`) nebo smazat – rozhodnutí tohoto projektu (bašta, řada…) v novém neplatí.
- [ ] `KNIHY.md`: ponech jen nadpisy a úvod; katalog a zdroje se plní s každou knihou.

## 4. Co vyměnit

- [ ] **`projekt.yaml`** zkopíruj z `projekt.example.yaml` a vyplň (povinný je jen `nazev`): `verze` (začni `0.1.0`),
      `url` (adresa GitHub Pages, např. `https://<uživatel>.github.io/<repozitář>`; prázdné = bez canonical, sitemap a robots),
      `locale`, `vychozi_jazyk`, autor a kontakt, `skupina` a `socialni` (nepovinné), `formular`, `repozitar`, `dar`,
      texty `uvod`, `ai_upozorneni`, `seo.*` a `texty.*`.
- [ ] **`obsah/o-projektu.html`** – vlastní text stránky O projektu; zástupné značky (`{{EMAIL}}`, `{{DAR}}`,
      `{{SKUPINA}}`, `{{SKENY_ZDROJE}}`…) popisuje hlavička souboru.
- [ ] **Obrázky v `nastroje/web/`**: `logo.png` (hlavička, 42 × 40 px v zobrazení, náhled odkazů) a `favicon.png` –
      build je kopíruje vždy, musí existovat; `payment_qr.png` nahraď vlastním QR, nebo nastav `dar.qr: ''` a soubor smaž.
- [ ] **Barvy a písma** – CSS proměnné na začátku `nastroje/web/app.css`:
      ř. 1–2 komentář (zmínka o původním webu), ř. 4–13 světlý motiv (`--accent`, `--link`, `--mark`, `--hover`, `--pas`,
      barvy stavů `--st-*`, písma `--text`, `--head`, `--jmeno`), ř. 14–17 tmavý motiv podle systému
      (`prefers-color-scheme`) a ř. 18–21 tmavý motiv zvolený přepínačem – oba tmavé bloky drž shodné. Jiná písma =
      vyměnit `nastroje/web/fonts/*.woff2`, `fonts.css` a licenci `fonts/OFL.txt`.
- [ ] **Kategorie glosáře** – definuje je `kategorie` v `glosar/zaklad.yaml` (klíč: nadpis); každé heslo má
      `kategorie` s jedním z klíčů (hlídá `testy/test_glosar.py`), kniha může nadpis kategorie přejmenovat nebo přidat
      vlastní ve svém `glosar.yaml`. Vykreslují se jako skupiny věcného rejstříku knihy (`app.js` → `V.rejstrik`)
      a společného glosáře na stránce Hledání (`hledani.js` → `vykresliGlosar`) v pořadí klíčů, prázdné skupiny se
      vynechají; heslo s neznámou kategorií se v rejstříku nezobrazí.
- [ ] **`PROFIL_OBORU.md`** – obor, persona agentů, jazyky originálu a jejich OCR, výchozí terminologie, jednotky a reálie.
- [ ] **Agenti** `.claude/agents/*.md`: v `description` a úvodní personě nahraď závorku „v tomto projektu raně novověké
      vojenské traktáty…“ novým oborem a vzorové knihy v oddílu Úkol (`knihy/fronsberger-1564` …) vlastními.
- [ ] **Dokumentace**: úvod a struktura v `README.md` (název, obor, sekce Licence), vzorové knihy v PRIDANI_KNIHY.md
      (§ 0–9 odkazují na knihy tohoto projektu), příklady hesel v GLOSAR.md (nepovinné).
- [ ] **GitHub Pages a workflows**: v nastavení repozitáře Settings → Pages → Source: GitHub Actions; `pages.yml`
      nasazuje z `main`, `kontrola.yml` kontroluje ostatní větve – projektově specifické nejsou, jen ověř názvy větví.
- [ ] Komentáře v hlavičkách `app.js`, `jadro.js`, `hledani.js` („Edice vojenských manuálů“) – kosmetika.

## 5. Jak ověřit

1. `pip install -r requirements.txt` (vývoj `requirements-dev.txt`), Python ≥ 3.9, pro paritní testy Node.js ≥ 18.
2. `python -m unittest discover -s testy -t .` – bez knih a s prázdným glosářem projde (datové testy se přeskočí).
3. `python -I nastroje/build.py` – bez knih vznikne web s prázdnou knihovnou; otevři `docs/index.html`
   a zkontroluj hlavičku, barvy, patičku, stránky O projektu a Hledání.
4. Přidej první knihu podle [PRIDANI_KNIHY.md](PRIDANI_KNIHY.md) (`kniha.yaml` s povinnými `nazev`, `sken.url_strana`,
   `sken.url_obrazek`), `python -I nastroje/over_strany.py knihy/<kniha>`, build a testy znovu.
5. Push do nové větve – `kontrola.yml` musí projít (v CI `VYZADOVAT_NODE=1` a `VYZADOVAT_DOCS=1`); pak `main` a nasazení.

## 6. Licence

- [ ] Rozhodni licenci kódu (nástroje, šablony, testy) a obsahu (překlady, poznámky, glosář, dokumentace) – mohou být
      různé – a přidej soubor `LICENSE`; sekci Licence v README uprav.
- [ ] Fonty zůstávají pod SIL OFL 1.1 (`nastroje/web/fonts/OFL.txt`) – při výměně písem přilož jejich licenci.
- [ ] U každé knihy zapiš licenci skenu a převzatého textu (`kniha.yaml` → `sken.licence`, `sken.paticka`; KNIHY.md)
      a ověř, že podmínky instituce dovolují zamýšlené užití (např. NoC-NC = jen nekomerčně, CC BY-SA = stejná licence).

## 7. Co nastavit nejde: čeština rozhraní a překladu

Rozhraní webu je česky natvrdo a lokalizace není konfigurovatelná: `<html lang="cs">` a menu „Knihovna“, „Hledání“,
„O projektu“ v šablonách `nastroje/web/*.html`, popisky čtečky v `app.js` („Věcný rejstřík“, „Titulní list“,
„Originál / Jen překlad“, „Překlad:“, „fol.“, „sken“, formát data `cs-CZ`), názvy stavů stran v `jadro.js` (`STAVY`),
texty Hledání v `hledani.js` a české názvy jazyků v registru `JAZYKY` v `build.py` („Němčina“, „Německý originál“).
Cílovým jazykem překladu je čeština (pole `cs`, výrazy `hledat` v glosáři, hledání bez diakritiky). Konfigurovatelné
jsou jen texty z `projekt.yaml` (úvod, SEO, texty čtečky) a `obsah/o-projektu.html`. Jiný jazyk rozhraní nebo překladu
znamená upravit šablony, `app.js`, `jadro.js`, `hledani.js`, `build.py` a příslušné testy (parita Python × JS).
Datový model počítá s předlohou dělenou na strany se skenem (`sken`, foliace `folio` nebo stránkování `strany`).
