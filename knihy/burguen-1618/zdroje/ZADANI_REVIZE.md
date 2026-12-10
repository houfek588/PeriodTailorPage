# Zadání revize – Burguen, Geometria y traça (Valencie 1618)

Revize celé knihy: kontrola **přepisu originálu proti skenu** i **překladu proti originálu**. Podklady (transkripce
a překlad autora projektu) byly importovány skriptem `nastroje/archiv/import_burguen.py`; všechny strany mají
`stav: prelozeno`. Agent `kontrola-prekladu` stranu opraví a nastaví `stav: zkontrolovano`.

Čti nejdřív: `PRAVIDLA_PREKLADU.md`, `PROFIL_OBORU.md`, `knihy/burguen-1618/kniha.yaml` (`poznamky_k_prekladu` –
šifra měr, struktura, terminologie) a glosář (`python -I nastroje/glosar_io.py knihy/burguen-1618 --pozn`).

## Skeny

- Ve vysokém rozlišení: `raw/skeny/sken-NNNN.jpg` (NNNN = pole `sken` strany = strana PDF; střihové listy 63–298 jsou
  už otočené na šířku, aby se daly číst). Drobné písmo a šifry si vyřízni a zvětši (Pillow, `python -I`), výřezy ukládej
  jen do své podsložky scratchpadu.
- Skládané tabule na konci: celkový snímek je `sken` strany (300, 302, 304, 306, 308, 309, 310, 314, 316, 318, 320);
  sousední snímky (299, 301, 303, 305, 307, 311, 312, 313, 315, 317, 319, 321) jsou detailní záběry částí téže tabule –
  použij je ke čtení textu. Strana `tab-05` (sken 309) má na celkovém snímku uříznutý okraj („[...]“) – zkus text
  doplnit z detailních snímků sousedních stran PDF; co nejde přečíst, označ `[nečitelné]`.
- Výřezy vyobrazení k blokům `obrazek` jsou v `knihy/burguen-1618/obrazky/` (soubor podle bloku).

## Co kontrolovat (navíc k postupu agenta)

1. **Přepis (`de`) proti skenu** slovo po slově. Známé vady podkladu:
   - *ſs* přepsané jako „fs“ (`afsi` → `assi`, `necefsario` → `necessario`) – oprav všude, kde to sken potvrdí;
   - chybějící nebo přebývající slova, záměny čísel a **šifer měr** (`qbbb.`, `bboiii`, `iibm.` …) – šifry porovnej
     se skenem znak po znaku, jsou to věcné údaje;
   - zkratky s tildou rozepsat, akcenty ne doplňovat; živá záhlaví (*Iubon*, *Ropa*, *Gauan* svisle u okraje střihové
     strany), kustody a signatury nejsou text.
2. **Struktura**: import vynechal souhrnný první řádek strany, pokud opakoval nadpis; ověř, že na straně je každý
   tištěný nadpis právě jednou a na správném místě. Na fol. 216–236 (id `216`–`236`) je první blok nadpis skupin
   spojený svislou čarou („Iubones. | Ropillas.“) – rozděl ho na samostatné nadpisy (`uroven: 2`) a každý dej na místo,
   kde v tisku stojí (před první položku skupiny). Nadpisy úrovní podle `kniha.yaml`.
   Hranice stran: `pokracovani: true` u odstavce, který pokračuje z předchozí strany.
3. **Označení strany**: pole `list` u střihových listů je foliace přečtená z tisku. Ověř ji na skenu (číslo v rohu).
   Podezřelá místa z importu: id `086` (`list: '286'`, nejspíš 86), skoky foliace u id `099`–`113` (čísla 95, 101 dvakrát,
   105, 108, 113 …). Uveď v `list` číslo tak, jak je vytištěno; tiskovou chybu foliace vysvětli poznámkou.
   Id stran neměň.
4. **Překlad**: věrnost (míry a šifry!), terminologie podle glosáře, plynulost. Hodnoty šifer v CS přepočítej:
   b = 1 vara, m = ½, q = ¼, qqq = ¾, t = ⅓, tt = ⅔, s = ⅙, o = ⅛, d = 1/12, i = 1 prst (1/48), V = 5, x/X = 10; znaky
   před větším znakem odečítají, za ním přičítají (qbbb = 2¾, bx = 9, iibm = 1½ bez 2 prstů). Nesedí-li výklad
   překladu se šifrou v tisku, oprav ho (a je-li chyba v tisku, ponech ji a vysvětli poznámkou).
5. **Termíny v `{…}`**: import převedl španělské výrazy z kulatých závorek na `{tvar z tisku}` při prvním výskytu na
   straně a další výskyty závorek smazal. Zkontroluj, že `{…}` stojí za správným českým slovem a že tvar odpovídá
   originálu strany. Zbylé kulaté závorky se španělským slovem (např. „(basquiña)“, kde tisk píše *vasquiña*) převeď
   na `{vasquiña}` nebo smaž, je-li termín na straně už jednou uveden.
6. **Poznámky**: import připojil značky `[^n]` všech poznámek na konec posledního textového bloku strany. **Přesuň
   každou značku za slovo nebo větu, ke které poznámka patří.** Poznámky, které jen popisují přepis („vynechána
   mezera“, „tisková chyba pãño“), zkrať; poznámky opakující heslo glosáře smaž. Poznámky typu „Sloupec [1] neuvádí
   přepočet pro Katalánsko“ ponech – číslování sloupců [1]–[3] odpovídá pořadí střihů na straně.
7. **Obrázky**: `popis` u střihových plánů – které oděvy a díly ukazuje, čitelná písmena a šifry v nákresu.

## Jednotná forma nadpisu střihu (závazná pro všechny dávky)

- `de`: přesně podle tisku včetně ✠ a šifer: `Iubon de tela. qbbb. | tt.`
- `cs`: český název oděvu podle tisku, při prvním výskytu na straně s termínem v `{…}`, za ním v závorce šifry
  s hodnotou – spotřeba | šíře látky: `Kabátec {Iubon} ze zlatohlavu (qbbb. = 2¾ vary | tt. = ⅔ vary)`.
  Kříž ✠ do `cs` nepiš. Šifru opiš z `de`, hodnotu piš zlomky (½ ⅓ ⅔ ¼ ¾ ⅙ ⅚ ⅛ ⅜ ⅝ ⅞, dvanáctiny jako 1/12) a prsty
  slovy („2⅛ vary a 3 prsty“). Chybí-li v tisku šíře, uveď jen spotřebu.

## Závazná terminologie

Glosář `glosar/zaklad.yaml` + `glosar/jazyky/es.yaml`. Zejména: *raxa* = **raš** (ne „raže“), *jubon* = kabátec,
*ropilla* = svrchní kabátec, *calçon* = kalhoty ke kolenům, *ferreruelo* = krátký plášť, *capa* = plášť, *manteo* =
plášť / u žen spodní sukně, *vasquiña* = svrchní sukně, *bara* = vara, *palmo* = dlaň, *dedo* = prst, *traça* = střih,
*paño* = sukno, *tela de oro* = zlatohlav, *lanilla* = vlněná látka (lanilla), *grana* = šarlat.
Nové termíny a sporné volby nepiš do glosáře – navrhni je ve zprávě.

## Zprávy

`knihy/burguen-1618/zdroje/kontrola/<první>-<poslední>.md` podle šablony agenta (tabulka změn, sporná místa,
návrhy do glosáře). Zvlášť vypiš: opravené šifry a čísla, opravenou foliaci, opravy přepisu, které mění smysl.
