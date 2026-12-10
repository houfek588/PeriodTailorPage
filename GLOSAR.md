# Třívrstvý sdílený glosář

Glosář je zároveň **závazná terminologie** překladu (PRAVIDLA_PREKLADU.md § 3) a **věcný rejstřík** webu: z hesel
vznikají odkazy `{Termín}` v textu, rejstřík každé knihy a společný glosář na stránce Hledání. Je navržený tak, aby
bez duplikací fungoval pro libovolný počet knih a jazyků originálu. Historie přechodu na tuto strukturu (audit
a sjednocení původních knižních glosářů) je v [archiv/GLOSAR_migrace.md](archiv/GLOSAR_migrace.md).

---

## 1. Princip: tři vrstvy (jeden zdroj pravdy)

Glosář odděluje **české pojmy**, **jazykové tvary originálu** a **knižní specifika**:

```
glosar/
  zaklad.yaml            ← 1. vrstva: jazykově nezávislé české pojmy a kategorie
  jazyky/
    de.yaml              ← 2. vrstva: tvary originálu pro jazyk `de` + homonyma, k_rozhodnuti, bez_odkazu
    en.yaml, es.yaml, fr.yaml, it.yaml   (nový jazyk = jeden nový soubor tvarů)
  kontroly.yaml          ← přijatá rozhodnutí glosáře tohoto projektu, která hlídají testy (§ 5)
knihy/<slug>/
  glosar.yaml            ← 3. vrstva: jen specifika konkrétní knihy (osoby, místa, extra tvary, přepisy)
```

Slučování všech tří vrstev zajišťuje jediný sdílený modul **`nastroje/glosar_io.py`**, který používají `build.py`,
`over_strany.py`, `over_glosar_odkazy.py` i `kolize_glosare.py` — validátor a build tak pracují nad identickým výsledkem.
Jazyk knihy (`kniha.yaml` → `jazyk`, jinak `projekt.yaml` → `vychozi_jazyk`) určuje, který soubor 2. vrstvy se použije.

> [!NOTE]
> Build do `docs/<kniha>/data.js` ukládá **pouze hesla, která mají pro jazyk knihy tvar originálu a v textu knihy jsou
> aspoň jednou označena `{Termín}`** (v překladu, popisu obrázku nebo poznámce); jejich výskyty pak rejstřík hledá
> i výrazem `hledat`. Přidání nových pojmů do `glosar/zaklad.yaml` proto nijak
> nezvětší `data.js` ani nezanese cizí pojmy do rejstříků jiných knih. Společný glosář na stránce Hledání obsahuje
> hesla `zaklad.yaml` použitá aspoň v jedné knize.

---

## 2. Schéma jednotlivých vrstev

### Vrstva 1: `glosar/zaklad.yaml` (sdílené pojmy)
Obsahuje seznam kategorií a jazykově nezávislé definice pojmů (české heslo, vysvětlivka, regulární výrazy pro
vyhledávání výskytů v češtině a zakázané překlady). Volitelně i `bez_odkazu` společné všem jazykům.

```yaml
kategorie:
  velitele: Velitelé, úřady a hodnosti
  opevneni: Ležení, opevnění a obléhání
  delostrelectvo: Dělostřelectvo, střelba a munice
  osoby: Osoby
  mista: Místa a národy
  # … (úplný seznam v souboru)

hesla:
  - id: oberst
    cs: plukovník
    kategorie: velitele
    hledat: ['\bplukovní[kc]']
    nepouzivat: [obrst, nejvyšší velitel pluku]
    pozn: Velitel pluku (Regiment) žoldnéřské pěchoty nebo jízdy, jmenovaný válečným pánem.

  - id: basta
    cs: bašta
    kategorie: opevneni
    hledat: ['\bbašt[aěuy]']
    pozn: Pětiboký vystupující obranný prvek renesančního a raně novověkého opevnění.
```

| Pole hesla | Význam |
|---|---|
| `id` | unikátní ASCII slug bez diakritiky (klíč ve všech vrstvách, adresa `#/heslo/<id>`) |
| `cs` | české heslo = závazný překlad |
| `kategorie` | klíč z `kategorie` – skupina v rejstříku a ve společném glosáři (pořadí skupin = pořadí v `kategorie`) |
| `hledat` | regulární výrazy českých tvarů pro rejstřík; u obecných slov (velitel, stráž) `[]` – rejstřík pak ukáže jen místa označená `{…}` |
| `nepouzivat` | zakázané překlady – `over_strany.py` je hlásí jen v bloku, jehož originál obsahuje tvar téhož hesla (nebo na heslo vede `{Termín}`) |
| `pozn` | vysvětlivka; web ji zobrazí u termínu, takže k němu není třeba psát poznámku překladatele |

**Pravidla vrstvy 1:**
- Jazykově závislé tvary (`tvary` / `de`) sem **nepatří** — ty žijí ve vrstvě 2.
- Lokální osoby a místa, které se objevují jen v jedné knize (např. jednotliví tiskaři či městečka), patří do
  `knihy/<slug>/glosar.yaml`; významné nadnárodní postavy a místa (např. Karel V., Řím, Benátky) mohou být v `zaklad.yaml`.

---

### Vrstva 2: `glosar/jazyky/<jazyk>.yaml` (tvary originálu)
Soubor odpovídá kódu `jazyk` v `kniha.yaml` (`de`, `en`, `es`, `fr`, `it`…). Obsahuje mapu `id → seznam tvarů z tisku`,
jazykové výjimky `bez_odkazu` a vědomě zapsané kolize tvarů (`homonyma`, `k_rozhodnuti`, viz § 5):

```yaml
# glosar/jazyky/de.yaml
bez_odkazu: [Massen]          # tvar, který by se koncovkou chybně odvodil (Massen ≠ Maß) – nebude odkazem

homonyma:                     # záměrná homonyma: stejný tvar, různé pojmy; kniha rozhodne prioritou ve svém glosáři
  Laden: [lafeta, pazba]
k_rozhodnuti: {}              # nerozhodnuté kolize – seznam se má jen zmenšovat

tvary:
  oberst: [Oberst, Oberster, Obrister, Obrist]
  basta: [Bastion, Pastey, Pasteyen, Polwerck, Bollwerck]
```

**Pravidla vrstvy 2:**
- Každý klíč v `tvary` (i id v `homonyma` / `k_rozhodnuti`) **musí existovat** jako `id` v `glosar/zaklad.yaml`
  (hlídají testy — zabrání osiřelým překlepům).
- Kniha v jazyce, pro který soubor `glosar/jazyky/<jazyk>.yaml` neexistuje, vrstvu 2 přeskočí bez chyby a použije
  tvary z vrstvy 3.
- Koncovky (např. německé `-n, -en, -e, -s…`) se k tvarům doplňují podle jazyka automaticky (`build.py` → `JAZYKY`,
  stejně `app.js`); vypisují se jen pravopisné varianty (Ygel/Igel, Lärmen/Lermen).

---

### Vrstva 3: `knihy/<slug>/glosar.yaml` (knižní specifika a přepisy)
Každá kniha drží jen malý soubor (nová kniha začíná s `hesla: []`):
1. **Nová knižní hesla** (lokální osoby, místa, ojedinělé termíny této jediné knihy).
2. **Doplnění tvarů nebo přepis sdíleného hesla** (např. odlišný dobový překlad nebo specifický pravopis tisku).
3. **Knižní `bez_odkazu`** (tvar, který v této knize koliduje s obecným slovem) nebo přepis názvu kategorie
   (např. `pravo: Čest, souboj a vojenské právo` u Tartaglii).

```yaml
# Příklad: knihy/solms-1559/glosar.yaml (výřez)
bez_odkazu:
  - Zug

hesla:
  # 1. Cílený knižní přepis poznámky u sdíleného hesla (zbytek se dědí ze základu)
  - id: rada
    pozn: Glied – řada mužů vedle sebe; Lavater (s. 90) upozorňuje, že u něj se Glider a Reyen zaměňují.

  # 2. Doplnění pravopisné varianty specifické jen pro tento tisk (ostatní pole se dědí ze základu)
  - id: oberst
    tvary: [Obriſten]

  # 3. Knižně specifické heslo (v zaklad.yaml není)
  - id: reinhard-ze-solmsu
    cs: Reinhard hrabě ze Solmsu
    kategorie: osoby
    tvary: [Reinhart Graffe zu Solms]
    hledat: ['Reinhard\w*.*Solms']
    pozn: Autor traktátu (1491–1562), císařský polní maršálek a stavitel pevností.
```

> [!TIP]
> Vrstva 3 přijímá pro tvary originálu jak klíč `tvary: [...]`, tak starší klíč `de: [...]`.

---

## 3. Pravidla slučování (`nastroje/glosar_io.py`)

Funkce `nacti_glosar(kniha_dir)` provádí deterministické sloučení v pořadí:
**`glosar/zaklad.yaml` → `glosar/jazyky/<jazyk>.yaml` → `knihy/<slug>/glosar.yaml`**

| Pole | Způsob sloučení (vrstva 3 na vrstvu 1+2) |
|---|---|
| `kategorie` | Slovníkový merge (`zaklad.kategorie \| kniha.kategorie`); kniha může přejmenovat nadpis kategorie. |
| `bez_odkazu` | Sjednocení seznamů (`zaklad ∪ jazyk ∪ kniha`). |
| `cs`, `kategorie` (u hesla), `pozn` | Pokud je pole v knize uvedeno, **přepíše** sdílenou hodnotu; jinak se dědí ze `zaklad.yaml`. |
| `tvary` / `de` | **Přidají se** ke sdíleným tvarům z `jazyky/<jazyk>.yaml` (s deduplikací). Chce-li kniha tvary plně nahradit, použije `nahradit_tvary: true`. |
| `hledat` | Pokud je v knize uvedeno, **přepíše** sdílené `hledat` (nutné právě při změně `cs`, např. `bašta` → `bolverk`). |
| `nepouzivat` | Pokud je v knize uvedeno a kniha mění `cs`, přepíše sdílené `nepouzivat`; jinak se sloučí (a z výsledku se automaticky vyřadí slova odpovídající aktuálnímu `cs`, aby si knižní přepis nehlásil varování sám proti sobě). Zákaz se vztahuje k pojmu, ne ke slovu: `over_strany.py` ho hlásí jen v bloku, jehož originál obsahuje tvar téhož hesla (nebo na heslo ukazuje `{Termín}`), takže „desátník“ zakázaný u rotmistra nevadí u Corporal. |
| `vynechat: true` | Volitelný příznak v knižním glosáři, pokud kniha výjimečně nechce zdědit konkrétní sdílené heslo. |

Knižní a knižně přepsaná hesla stojí ve výsledku **před** sdílenými – při kolizi tvaru (homonymu) tak vždy vyhraje
heslo knihy. Výskyt hesla v textu je značka `{Termín}` (text před lomítkem, pak celý text, normalizovaný podle jazyka),
jinak první shoda výrazu `hledat`, kterou nepřekrývá delší shoda jiného hesla.

---

## 4. Nástroje a práce v praxi

| Příkaz | Co dělá |
|---|---|
| `python -I nastroje/glosar_io.py knihy/<kniha> [--pozn]` | závazná terminologie knihy ze všech tří vrstev: český termín ← tvary originálu ✗ zakázané varianty (pro překladatele a agenty) |
| `python -I nastroje/kolize_glosare.py [--vystup cesta.md]` | podklad k rozhodnutí kolizí tvarů (`k_rozhodnuti`) s výskyty a skutečnými překlady po knihách → `glosar/KOLIZE_K_ROZHODNUTI.md` |
| `python -I nastroje/over_glosar_odkazy.py [knihy/<kniha> …] [--souhrn \| --detail] [--limit N]` | nefunkční odkazy `{Termín}`, které nevedou na žádné heslo (na webu jen neklikatelný text); návratový kód 1 = nalezeny |

- **Nový obecný pojem:** heslo do `glosar/zaklad.yaml`, tvary originálu do `glosar/jazyky/<jazyk>.yaml`.
- **Nový jazyk originálu:** založ `glosar/jazyky/<jazyk>.yaml` (`bez_odkazu`, `homonyma`, `k_rozhodnuti`, `tvary`)
  a namapuj tvary na existující `id` ze `zaklad.yaml` (české heslo, kategorie i `hledat` se zdědí). Normalizace tvarů
  podle jazyka je v registru `JAZYKY` v `build.py` (a stejně v `app.js` – hlídá paritní test).
- **Knižně specifický termín** (osoba, místo, lokální tvar): jen do `knihy/<slug>/glosar.yaml`.
- Glosář upravuje jen hlavní relace (člověk nebo hlavní agent), ne agenti v dávkách – ti návrhy hesel píšou do zpráv.

---

## 5. Automatické kontroly (`testy/test_glosar.py`)

1. Žádné duplicitní `id` v `zaklad.yaml` ani v rámci jedné knihy; sloučení vrstev a priorita knihy fungují.
2. Každé `id` v `glosar/jazyky/*.yaml` existuje v `glosar/zaklad.yaml`.
3. Žádný normalizovaný tvar originálu nesmí v témže jazyce kolidovat na dvě různá `id` (neúmyslný konflikt aliasů),
   pokud kolize není vědomě zapsaná v `glosar/jazyky/<jazyk>.yaml`: `homonyma` = záměrné homonymum (např. *Laden* =
   lafeta / pažba; v knize rozhodne priorita knižního glosáře), `k_rozhodnuti` = kolize, které čekají na rozhodnutí
   (seznam se má jen zmenšovat; podklad dá `kolize_glosare.py`). Build přiřadí kolidující tvar prvnímu heslu v pořadí
   glosáře, takže nerozhodnutá kolize = náhodný výsledek. Test (`test_kolize_tvaru_jsou_rozhodnute`) selže při nové
   kolizi i při zastaralém záznamu.
4. Každé použité `kategorie` existuje v `kategorie`.
5. **Rozhodnutí tohoto projektu** v `glosar/kontroly.yaml`: očekávané české heslo u vybraných `id` (`hesla`), zrušená
   `id` (`nesmi_existovat`) a jazykové vrstvy, které musí existovat a mít neprázdné `tvary` (`jazykove_vrstvy`).
   Strukturální kontroly 1–4 jsou obecné; bez souboru `kontroly.yaml` (nebo bez glosáře a knih) se příslušné testy
   přeskočí. V novém projektu soubor smaž nebo nahraď vlastními rozhodnutími.
