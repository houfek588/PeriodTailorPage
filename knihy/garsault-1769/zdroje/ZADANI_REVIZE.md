# Zadání revize – Garsault, Art du tailleur (Paříž 1769)

Revize celé knihy: kontrola **přepisu originálu proti skenu** i **překladu proti originálu**. Podklady (transkripce
a překlad autora projektu) byly importovány skriptem `nastroje/archiv/import_garsault.py`; všechny strany mají
`stav: prelozeno`. Agent `kontrola-prekladu` stranu opraví a nastaví `stav: zkontrolovano`.

Čti nejdřív: `PRAVIDLA_PREKLADU.md`, `PROFIL_OBORU.md` (§ 2.3 a 2.4 – francouzština), `knihy/garsault-1769/kniha.yaml`
(`poznamky_k_prekladu` – pravopis, struktura, závazná terminologie) a glosář
(`python -I -X utf8 nastroje/glosar_io.py knihy/garsault-1769 --pozn`).

## Skeny

- Plné rozlišení (výška 1536 px): `raw/skeny-garsault/sken-NNNN.jpg` (NNNN = pole `sken` strany = strana PDF).
  Drobné písmo (marginálie, poznámky pod čarou, písmena v tabulích) si vyřízni a zvětši (Pillow, `python -I`);
  výřezy ukládej jen do své podsložky scratchpadu.
- Celé tabule k blokům `obrazek`: `knihy/garsault-1769/obrazky/tabule-NN.jpg`.

## Co kontrolovat (navíc k postupu agenta)

1. **Přepis (`de`) proti skenu** slovo po slově: pravopis tisku (viz kniha.yaml), interpunkce, kurzíva se nevyznačuje,
   chybějící nebo přebývající slova, čísla a písmena odkazů na obrázky (*Fig. B, Pl. 5, CC, a a*). Rozdělená slova
   na hranici stran patří celá na stranu, kde končí. Kustody („de“ dole) a živá záhlaví nejsou text.
2. **Struktura**:
   - Import vynechal souhrnný první řádek strany, pokud opakoval nadpis; jinak z něj udělal nadpis úrovně 1 (s. 38, 48,
     54, 57, obsah). Ověř, že každý tištěný nadpis je na straně právě jednou a na správném místě, a úrovně podle
     `kniha.yaml` (kapitola = úroveň 1, články z obsahu a verzálky = 2, marginálie a podnadpisy seznamů dílů = 3).
     Import určoval nadpisy heuristicky – chybějící doplň, falešné (běžná věta) vrať na `odstavec`.
   - Marginálie (text na okraji sazby) jsou nadpisy úrovně 3; odkazy na tabule z okraje („Planche 5.“) jsou
     v hranatých závorkách na začátku odstavce: `[Planche 5.] Le Cran…` / `[Tabule 5.] Vsadka…`. Ověř na skenu, že
     marginálie existuje a stojí u správného odstavce.
   - Výčty (a, …; N°. 2, …; Fig. I. …; 1. Le point devant.) jsou bloky `seznam`; zkontroluj, že import výčet správně
     ohraničil (nadpisy uvnitř výčtu jsou samostatné bloky, seznam se rozdělí).
   - Poznámky pod čarou tisku („(∗) Le Bougran…“) jsou samostatné odstavce na konci strany; hvězdička je `∗`, ne `*`.
   - `pokracovani: true` u odstavce, který pokračuje z předchozí strany (import ho nastavil podle malého písmene).
3. **Překlad**: věrnost, terminologie podle `kniha.yaml` a glosáře (sjednoť: *tailleur de corps* = šněrovačkář, ne
   korzetář; *corps* = šněrovačka, *corset* = korzet; *soutanelle* = krátká sutana; *pelisse* = pelisa), plynulost,
   míry přesně (loket, třetina, čtvrt, palec, čárka). Písmena odkazů na obrázky v CS ponech jako v tisku („Obr. B“,
   „tab. 5“).
4. **Termíny v `{…}`**: import převedl francouzské výrazy z kulatých závorek („(*culotte*)“, „(culotte)“) na
   `{tvar z tisku}` při prvním výskytu na straně a další výskyty závorek smazal. Zkontroluj, že `{…}` stojí za
   správným českým slovem, bez členu (`{cran}`, ne `{le cran}`), a že tvar odpovídá originálu strany. **Vlastní
   jména a názvy cechů/titulů knih do `{…}` nedávej** (Tailleurs de Robes, Marchands Merciers, L'Art du Perruquier)
   – ponech je v kulaté závorce kurzívou `(*Marchands Merciers*)` nebo je vysvětli poznámkou. Zbylé kulaté závorky
   s francouzským termínem převeď na `{…}`, nebo smaž, je-li termín na straně už uveden. Kurzívu `*…*` v CS používej
   jen pro cizojazyčné výrazy a názvy děl.
5. **Poznámky**: import připojil značky `[^n]` všech poznámek na konec posledního textového bloku strany. **Přesuň
   každou značku za slovo nebo větu, ke které poznámka patří.** Poznámky, které jen popisují hranici stran („Poslední
   věta pokračuje na straně 2“, „První řádek dokončuje popis z předchozí strany“), **smaž**. Poznámky o tiskových
   chybách zkrať na jednu větu. Věcné poznámky (reálie, výklad termínů) ponech, jen pokud nejsou v glosáři.
6. **Tabule** (`tab-01` … `tab-16`): ověř podle rytého čísla v rohu, že soubor i id odpovídají číslu tabule (v
   exempláři je tabule 16 svázána před tabulí 15, tj. sken 97 = Pl. XVI?, sken 99 = Pl. XV? – zkontroluj). `popis`
   přepiš podle `PRAVIDLA_PREKLADU.md` § 4: co tabule ukazuje (obrázky a písmena podle Explication des figures,
   s. 57–60), přepis rytých nápisů (Pl. I., De Garsault inv.). Nadpis tabule: `de` „Pl. I.“ / `cs` „Tabule I.“.
7. **Obsah** (`obsah`): položky obsahu jsou odstavce; převeď je na `seznam` (jeden nebo více podle nadpisů), čísla
   stran ponech („— 4“, „— Ibid.“ = „— tamtéž“).

## Výstup dávky

- Opravené strany (`stav: zkontrolovano`), zpráva `knihy/garsault-1769/zdroje/kontrola/<první>-<poslední>.md`:
  co bylo opraveno (souhrnně), tiskové chyby, nejistá čtení, **návrhy do glosáře** (nové termíny, tvary, rozpory)
  a místa, kde rozhodnutí terminologie patří autorovi. Glosářové soubory (`glosar/…`, `knihy/garsault-1769/glosar.yaml`)
  ani `kniha.yaml` neměň – návrhy jen do zprávy.
- Neměň strany mimo svou dávku. Na konci spusť `python -I -X utf8 nastroje/over_strany.py knihy/garsault-1769 --prisne`
  (chyby ve své dávce oprav).
