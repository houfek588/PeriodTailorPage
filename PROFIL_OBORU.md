# Profil oboru a jazyků originálu

Tento profil doplňuje PRAVIDLA_PREKLADU.md o to, co je specifické pro obor a jazyky této edice. Pořadí platnosti:
zadání knihy (`kniha.yaml` → `poznamky_k_prekladu`, `zdroje/ZADANI_AGENTUM.md`, `ZADANI_REVIZE.md`) → glosář
(GLOSAR.md) → tento profil → obecná pravidla.

## 1. Obor a persona agentů

**Edice:** krejčovské knihy, střihové příručky a cechovní předpisy pozdního středověku a raného novověku
(14.–18. století): konstrukce a střih oděvů – kabátců (dubletů), nohavic a kalhot, plášťů, sukní, duchovních
a řádových oděvů –, spotřeba a přepočty látek, dobové míry. Originály hlavně španělsky (`es`; Alcega 1580, Burguen 1618,
Anduxar 1640), dále německy (`de`; krejčovské mistrovské knihy, Schneiderbücher), italsky (`it`) a francouzsky (`fr`);
překlad do češtiny. Seznam knih: [KNIHY.md](KNIHY.md).

**Persona agentů** (`.claude/agents/*.md` na ni odkazují):
- `prekladatel`, `kontrola-prekladu`: zkušený překladatel raně novověkých odborných textů (španělština, němčina,
  italština a francouzština 15.–18. stol. podle `kniha.yaml` → `jazyk`) do češtiny a odborník na dějiny odívání
  a krejčovské řemeslo (střih a konstrukce oděvů, látky, míry, cechovní zřízení, dvorská a duchovní móda). Rozumí
  střihovým plánům: ví, co je přední a zadní díl, klín, šos, přehyb, okraj látky, směr vlasu a vzoru. Kontrolor je
  zároveň pečlivý redaktor české stylistiky.
- `prepisovac`: pečlivý paleograf a editor raně novověkých tisků a rukopisů (antikva a kurzíva, fraktura, rukopisné
  písmo krejčovských knih 15.–18. stol.), který přesně přepisuje i číselné a písmenné šifry měr.

## 2. Jazyky originálu: přepis a chyby OCR

Obecné zásady (dobový pravopis, oprava OCR podle smyslu a skenu, zkratky, iniciály) jsou v PRAVIDLA_PREKLADU.md § 2.

### 2.1 Španělština (`es`)
- Pravopis tisku: *u/v* (*vna, auer, nueue*), *i/j/y* (*Iubon, yzquierda*), *b/v* (*bara* = vara, *vasquiña* / *basquiña*),
  *ç*, *x* (*dixo, debaxo*), *ss*; akcenty podle tisku (nedoplňovat). Nemodernizuj.
- Dlouhé *ſ* → *s*. Typická chyba přepisu: *ſs* čtené jako *fs* (*afsi* → *assi*, *necefsario* → *necessario*).
- Zkratky s tildou rozepiš (*q̃* → *que*, *cõ* → *con*, *nr̃o* → *nuestro*); *&* ponech.
- Živá záhlaví, kustody, signatury archů a čísla listů nejsou text.

### 2.2 Němčina (`de`)
- Dobový pravopis tisku i rukopisu (*vnd, seyn, jhm, auff*); nemodernizuj. Lomítko */* je dobová čárka.
- Chyby OCR: dlouhé *ſ* jako *f* (*foll → soll*), *ꝛc.* → *etc.*, zkratky s nadtržením (*vñ → vnd*). Hromadně:
  `python -I nastroje/normalizuj_zkratky.py knihy/<kniha> <id> …`.
- Rukopisné krejčovské knihy (Schneiderbücher) mají u kreseb popisky a míry – přepiš je do `popis` obrázku.

### 2.3 Italština a francouzština (`it`, `fr`)
- Pravopis tisku (*u/v, i/j*), dlouhé *ſ* → *s*, zkratky rozepsat, akcenty nedoplňovat.
- Francouzština 18. stol. (Garsault 1769): ponech dobové tvary *seroit, avoit, vêtemens, piece, quarré, entiérement,
  Coëffure, colet, redingotte, dez, cizeaux* a ligaturu *&*; velká písmena u názvů oděvů, řemesel a látek jako v tisku
  (*le Justaucorps, la Couturiere*). Tiskové chyby (*avoit* za *avoir*, *daus* za *dans*) ponech a vysvětli poznámkou.

### 2.4 Pozor na falešné přátele a dvojznačnosti
- *paño* = sukno (ne „látka“ obecně), *tela* = látka / tkanina, *tela de oro* = zlatohlav, *seda* = hedvábí (i hedvábná
  látka obecně: samet, damašek, taft).
- *manteo*: u duchovních a studentů plášť, u žen spodní sukně (*manteo rodado*); *ropa* = svrchní šat (ne „oděv“ obecně).
- *quarto* = díl (čtvrtina oděvu: *quartos delanteros / traseros*), ne „čtvrt“ jako míra (*quarta*).
- *cortar* = stříhat (látku), *traça* = střih (plán rozvržení dílů na látce), *traçar* = narýsovat.
- *ancho / ancharia / marca* = šíře látky; *largo* = délka (u oděvu délka od ramen).
- Francouzsky: *habit* = oblek / kabát (ne hábit), *corps* = šněrovačka (u šněrovačkáře) i tělo (*milieu du corps*),
  *robe* = dámské šaty, u mužů talár či župan (*robe de Palais, robe de chambre*), *manteau* = plášť (ale *manteau de
  lit* = ranní kabátek), *veste* = vesta (ne sako), *patte* = patka kapsy (ne tlapa), *parement* = manžeta (ne obklad),
  *trace / tracer* = rozkreslení / rozkreslit (střih na látku), *aune* = loket (≈ 118,8 cm), *pouce* = palec, *ligne* =
  čárka (1/12 palce).

## 3. Výchozí terminologie (platí, pokud glosář nebo kniha.yaml neurčí jinak)

| Tisk (es) | Překlad | Pozor |
|---|---|---|
| *jubon* | kabátec | pro reenactment „dublet“ jen v poznámce, ne v textu |
| *ropilla* | svrchní kabátec | |
| *calçon / calçones* | kalhoty ke kolenům | *greguescos* = široké kalhoty, *balones* = nabírané kalhoty |
| *ferreruelo* | krátký plášť | *capa* = plášť (s kápí), *manteo* = plášť duchovních / spodní sukně |
| *saya, vasquiña, ropa* | šaty (saya), svrchní sukně, svrchní šat | |
| *bara* | vara | kastilská, valencijská, aragonská; katalánská *cana*; dělení: *palmo* dlaň, *dedo* prst |
| *paño, seda, terciopelo, damasco, raxa* | sukno, hedvábí, samet, damašek, raš | |
| *justaucorps, veste, culotte* (fr) | justaucorps, vesta, kalhoty | *habit complet* = úplný oblek (všechny tři díly) |
| *corps, corset* (fr) | šněrovačka, korzet | *tailleur de corps* = šněrovačkář; *couturiere* = švadlena, *marchande de modes* = modistka |
| *drap, velours, toile, bougran* (fr) | sukno, samet, plátno, bukram | míry: *aune* loket, *pied* stopa, *pouce* palec |

Úplná závazná terminologie je v glosáři: `python -I nastroje/glosar_io.py knihy/<kniha>`.
Dobové názvy oděvů uváděj při prvním výskytu na stránce v podobě z tisku: „krátký plášť {ferreruelo}“.

## 4. Čísla, míry a šifry
- Míry a počty přelož přesně, nic nepřepočítávej v textu (přepočet na cm patří do poznámky nebo glosáře).
- Šifry měr (u Burguena písmena *b, m, q, t, s, o, d, iii* …) v originále ponech beze změny; v překladu je ponech
  a jejich hodnotu uveď za rovnítkem („qbbb. = 2¾ vary“). Přepočet šifry vždy ověř – chyba je věcná chyba.
- Zlomky piš ½, ⅓, ¼, ⅛ apod. nebo slovy („vara a půl“) podle souvislosti; v nadpisech střihů zlomky.

## 5. Dobové reálie
- Oslovení a formule listin: *V. S. Illustrissima* = Vaše Jasnost, *Su Magestad* = Jeho Veličenstvo, *Vuestra Merced* =
  Vaše Milost; královská privilegia a aprobace překládej úředním dobovým stylem.
- Cechovní zřízení: *veedor* = ohledač (cechovní dozorce), *examinador* = zkoušející, *maestro examinado* = zkoušený
  mistr, *carta de examen* = mistrovský list (listina o zkoušce).
- Vyobrazení: střihové plány (rozvržení dílů na látce s písmeny a šiframi), schémata měr, erby – popis podle PRAVIDLA § 4:
  které oděvy a díly plán ukazuje, přepis a význam písmen a šifer.
