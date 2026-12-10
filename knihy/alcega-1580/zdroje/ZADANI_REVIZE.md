# Zadání revize – Alcega, Libro de geometria, practica y traça (Madrid 1580)

Revize celé knihy: kontrola **přepisu originálu proti skenu** i **překladu proti originálu**. Podklady (transkripce
a překlad autora projektu) byly importovány skriptem `nastroje/archiv/import_alcega.py`; všechny strany mají
`stav: prelozeno`. Agent `kontrola-prekladu` stranu opraví a nastaví `stav: zkontrolovano`.

Čti nejdřív: `PRAVIDLA_PREKLADU.md`, `PROFIL_OBORU.md` (španělština), `knihy/alcega-1580/kniha.yaml`
(`poznamky_k_prekladu` – pravopis, ŠIFRA DÉLEK, struktura, závazná terminologie) a glosář
(`python -I -X utf8 nastroje/glosar_io.py knihy/alcega-1580 --pozn`). Glosář je společný s knihou
`knihy/burguen-1618` (Burguen 1618 přebírá Alcegovy střihy a šifru) – při pochybnosti o termínu se podívej, jak je
přeložen tam (`grep` ve `knihy/burguen-1618/strany/`).

## Skeny

- Plné rozlišení, otočené do čtecí polohy (1800 × 611 px): `raw/skeny-alcega/sken-NNNN.jpg` (NNNN = pole `sken`
  strany = strana PDF = id strany). Drobné písmo (šifry v nadpisech, písmena v plánech, tabulky) si vyřízni a zvětši
  (Pillow, `python -I`); výřezy ukládej jen do své podsložky scratchpadu.
- Výřezy střihových plánů k blokům `obrazek`: `knihy/alcega-1580/obrazky/traca-NNN.jpg` (u dvou plánů na straně
  `traca-NNN-1.jpg`, `-2.jpg`).

## Co kontrolovat (navíc k postupu agenta)

1. **Přepis (`de`) proti skenu** slovo po slově: pravopis tisku (viz kniha.yaml), interpunkce, chybějící nebo
   přebývající slova, čísla. **Šifry v nadpisech střihů** (`✠ bbbbtt |btt|`) přepiš znak po znaku podle tisku
   (velká a malá písmena: Q, S, V, X jsou velká, b, m, t, o, d malá) – přepis je na několika místech nejistý
   (např. s. 51 a 154 bez křížku, s. 61 „bbbo bb|“, s. 96 „|bx QQQ |b tt|“). Rozdělená slova na hranici stran patří
   celá na stranu, kde končí. Kustody a živá záhlaví nejsou text.
2. **Hodnota šifry v `cs`**: nadpis střihu má v CS tvar „Plášť {capa} a svrchní kabátec {ropilla} z raše
   (bbbbtt = 4 2/3 vary | btt = 1 2/3 vary)“. Import hodnotu převzal z překladu – **přepočítej ji ze šifry** (výklad
   šifry v kniha.yaml a na s. 36) a opravuj. Nesoulad mezi šifrou a údaji v textu (např. „Lleua de rueda…“) zapiš do
   zprávy jako možnou tiskovou chybu, v `de` nic neopravuj.
3. **Struktura**:
   - Import vynechal souhrnný první řádek strany, pokud se na ní opakoval (kapitoly s. 7–32). Ověř, že každý tištěný
     nadpis je na straně právě jednou a na správném místě; úrovně podle `kniha.yaml`.
   - Převodní věty kapitol („Media bara de paño … es tanto como …“) jsou položky bloku `seznam`. Ověř hranice
     (nadpis kapitoly uprostřed strany = samostatný blok, seznam se rozdělí) a že žádná věta nechybí ani nepřebývá.
   - Dva střihy na jedné straně: nadpis 1, obrázek 1, popis 1, nadpis 2, obrázek 2, popis 2 – ověř přiřazení obrázků
     (`traca-NNN-1/-2`) k nadpisům podle skenu.
   - `pokracovani: true` u odstavce, který pokračuje z předchozí strany (import ho nastavil podle malého písmene).
   - Tabulky (s. 36, 175–190): blok `tabulka`, první řádek = záhlaví. Zkontroluj počet sloupců v každém řádku proti
     záhlaví a hodnoty proti skenu (čísla a zlomky jsou věcný obsah); CS buňky přelož jednotně („bara y media“ =
     „vara a půl“, „dos baras menos ochaua“ = „dvě vary bez osminy“).
4. **Překlad**: věrnost, terminologie podle `kniha.yaml` a glosáře (sjednoť: *raxa* = raš, ne „raže“; *herreruelo* =
   krátký plášť; *orillas* = okraje látky; *lomo* = přehyb; *medios* = zbytky mezi díly; *cama* = boční klín;
   *cuchillo* = klín; *palmo* = dlaň), plynulost, míry přesně (vara, čtvrt, šestina, osmina, dvanáctina, prst).
   Vysvětlující vsuvky překladatele v kulatých závorkách („(rovný okraj k rovnému)“, „(obráceně proti sobě)“) zruš,
   pokud jen opakují text; jinak je převeď na poznámku.
5. **Termíny v `{…}`**: import převedl španělské výrazy z kulatých závorek („plášť (capa)“) na `{tvar z tisku}` při
   prvním výskytu na straně a další výskyty závorek smazal. Zkontroluj, že `{…}` stojí za správným českým slovem a
   tvar odpovídá originálu strany (`{Ropilla}` z nadpisu je v pořádku). Zbylé kulaté závorky se španělským termínem
   (`(basquiña)`, `(mantea)`, `(raxy)` …) převeď na `{…}` v podobě z tisku, nebo smaž, je-li termín na straně už
   uveden. Seznam ponechaných závorek je v `zdroje/import_report.txt`.
6. **Poznámky**: import připojil značky `[^n]` všech poznámek na konec posledního textového bloku strany. **Přesuň
   každou značku za slovo nebo větu, ke které poznámka patří.** Poznámky o hranicích stran, o razítku knihovny,
   o stavu papíru, o tom, že „stránka obsahuje dva střihy“ apod. **smaž**. Poznámky o tiskových chybách zkrať na
   jednu větu. Věcné poznámky (reálie, výklad termínů) ponech, jen pokud nejsou v glosáři.
7. **Vyobrazení**: `popis` u `obrazek` přepiš podle `PRAVIDLA_PREKLADU.md` § 4 – které oděvy a díly plán ukazuje
   (podle textu strany: rukávy, přední díly, zadní díl, kápě, límce…), rozložení látky (přehyb, okraje) a přepis
   písmen a šifer v nákresu, pokud jsou čitelné (podívej se do výřezu `traca-…`). Kulaté závorky se španělskými
   termíny v popisu nahraď českým termínem, případně kurzívou `*capa*`.

## Výstup dávky

- Opravené strany (`stav: zkontrolovano`), zpráva `knihy/alcega-1580/zdroje/kontrola/<první>-<poslední>.md`:
  co bylo opraveno (souhrnně), opravené šifry, tiskové chyby, nejistá čtení, **návrhy do glosáře** (nové termíny,
  tvary, rozpory) a místa, kde rozhodnutí terminologie patří autorovi. Glosářové soubory (`glosar/…`,
  `knihy/alcega-1580/glosar.yaml`) ani `kniha.yaml` neměň – návrhy jen do zprávy.
- Neměň strany mimo svou dávku. Na konci spusť `python -I -X utf8 nastroje/over_strany.py knihy/alcega-1580 --prisne`
  (chyby ve své dávce oprav).
