# Revize secousse-1755: titul, 023–025, 034–035, 090–092, 167–168, 170–174

Revidoval jsem 16 stran. Originál (`de`) jsem porovnal se skeny `raw/skeny-secousse9/sken-NNNN.png` (ořez na sazbu,
6 vodorovných pruhů, sporná místa zvětšená). U všech stran je teď `stav: zkontrolovano`, `overeno_clovekem: false`.
Výsledek `over_strany.py … --prisne`: **0 chyb, 33 varování**. Všechna varování hlásí nepoměr délek CS/DE
u krátkých marginálních glos, kde překlad uvádí glosované slovo v hranatých závorkách. Jsou v pořádku.

Přepis odpovídá skenu na všech stranách. Nenašel jsem vynechaná ani zdvojená slova a hranice listin sedí
se zprávami překladatelů. Opravy jsou proto hlavně překladové a redakční.

## Opravy po stranách

| strana | co se změnilo |
|---|---|
| titul | `de`: „TROISIEME RACE,“ → „TROISIE'ME RACE;“ podle tisku (stejná podoba jako „NEUVIE'ME“). V `cs` přidáno „{Cour des Aides}“. Erb zůstává popsaný v poznámce, blok `obrazek` bez výřezu by v `--prisne` vyvolal chybu. |
| 023 | Plynulost: „aby na uvedené řemeslo bylo dohlíženo a aby bylo prohlíženo takovým způsobem, že … budou potrestáni“ → „aby uvedené řemeslo bylo střeženo a prohlíženo tak, aby … byli potrestáni“. „shledali a vymysleli“ → „zvážili a promysleli“ (*regardé & advisé*). „tovaryši {compaignons}, krejčí šatů, přitom prohlásili“ → „tovaryši krejčí šatů přitom uvedli“. Jméno „Rassequin Cossart“ (ſſ) jsem na skenu ověřil zvětšením: tvar písmen je stejný jako v křestním jménu „Raſſequin“. |
| 024 | Upravena glosa ᵃ: „opr. par [místo pour; „par non sens“ = z nerozumu]“. Čtení „poins“ (za *povres*) jsem na skenu ověřil. Poznámka 2 platí. |
| 025 | Zpřesněna pozn. 3 (Cossart na s. 23 / Coffart na s. 25 je jasné ſſ proti ff, tedy varianta jména, ne nejistota skenu). |
| 034 | „lever son mestier“: místo toporného „zřídit své řemeslo“ píšu „samostatně provozovat řemeslo“ (čl. 1–3). |
| 035 | Bez věcných změn. Čtení „ſauz“ (glosa: corr. sauf) jsem na skenu potvrdil. |
| 090 | **Věcná oprava pozn. 2.** „qui sont ibid. au folio recto“ neznamená, že v tisku chybí číslo folia. Znamená, že vidimus Karla VIII. je na líci téhož fol. 86, na jehož rubu je listina Karla VI. Upraven překlad i poznámka. Upraven také nadpis: „nebo jimi oděvy vybavovali“ (dosud dvojznačné „nebo je jimi vybavovali“). |
| 091, 092 | Bez věcných změn (přepis i překlad sedí). |
| 167 | „velkou chuť“ → „velké přání“ (*grant affeccion*). |
| 168 | „vybírat, vybrat, uložit do úschovy“ → „brát, vybírat, ukládat do úschovy“ (*prendre, lever & mettre en depost*). Sjednoceno „větší a rozumnější část“ (*plus grant & saine partie*), dosud stálo „rozvážnější“. |
| 170–174 | **Sjednocení formule článků:** „(n) Dále.“ → „(n) Item.“ (32 článků) podle praxe s. 24–35 a secousse-1750 (v obou knihách převažuje „Item.“). Sjednoceno skloňování „baillimu“ (dosud místy „bailliovi“: s. 172, 173, 174). Doplňky překladatele v glosách a poznámkách jsem přesunul z kulatých do hranatých závorek (171 pozn. (d) [upravovat], [úpravci]; 172 pozn. (g) [vycpávat], (h) [surová, neupravená]; 173 pozn. (k) [mykači]; 174 glosy ᵇ ᶜ ᶠ). |
| 172 | **Párování:** poznámka editora „Toison. …“ jsem rozdělil na dva bloky. V tisku začíná „Il est défendu par cet article…“ v pravém sloupci novým odsazeným odstavcem. Opraveno také „se napříště neopovažuj“ → „ať se napříště neopovažuje“. |

Terminologii jsem zkontroloval podle tabulky v ZADANI_REVIZE.md: *Varlet/Varlès* = pacholek (s. 24), na s. 167–168
podle výkladu editora tovaryši, *exposans* = předkladatelé, *supplians* = prosebníci, *Jurez & Gardes* = přísežní
a strážci, *Esleuz* = volení úředníci, *Aides* = dávky, *Imposition* = daň, *seel aux causes* = soudní pečeť,
*Prevost de Paris* = pařížský prévôt, *Lieuxtenans* = zástupci, *lames / roes* = listy brda / paprsky,
*bourres* = vlněné odpady, *Boujon* s vysvětlením na s. 170. Všechno sedí.

## Sporná místa (k rozhodnutí člověkem)

1. **s. 167, glosa ᶜ – „mestier de Pourpointerie“.** V textu zůstává „kabátcářského řemesla {mestier de Pourpointerie}“,
   glosa editora říká „C'est-à-dire du métier de Tailleur“ a nadpis „Compagnons Tailleurs“. Listina z roku 1405
   (s. 91) přitom kabátcářství a krejčovství výslovně odlišuje a pozn. (d) na s. 90 ztotožňuje kabátcáře
   s vetešníky. Navrhuji ponechat (věrnost textu, výklad dává glosa). Alternativou je „krejčovského řemesla
   {mestier de Pourpointerie}“ podle editora.
2. **s. 168, marginální záhlaví „à Paris, le 29. de Décembre 1406.“** Na s. 167 stojí totéž záhlaví u *předchozí*
   latinské listiny (Datum … XXIX. Decembris), u naší listiny je jen „en Décembre 1406“. Den na s. 168 je tedy
   nejspíš mechanicky převzatý. Ponecháno v pozn. 5 na s. 168.
3. **s. 168 „contre le seu & teneur“** (nejasné *seu* = sens / sceu?) a **„ne leur facent ou doivent“** (za *donnent*?).
   Překlad jde podle smyslu, obojí je vysvětleno v poznámkách. Doporučuji ověřit v Trésor des Chartes JJ 161.
4. **s. 23/25 Cossart × Coffart, Sobart × Jobart.** Na s. 23 je jasné ſſ, na s. 25 jasné ff. Jde o variantu
   v předloze nebo tiskovou chybu, sken je čitelný. Do rejstříku navrhuji heslo „Rassequin Cossart (Coffart)“.
5. **s. 34 „toutes à poil“, s. 35 čl. 10 „vuides dedens jambes … du premier doit“, čl. 12 „à deux coustures ou
   reprises“.** Výklad zůstává nejistý (vysvětleno v poznámkách). Navrhuji porovnat s mladšími stanovami
   nohavičkářů u Lespinasse.
6. **s. 170 čl. 2 „& à une portée & demie moins“.** „Nanejvýš o jednu a půl porty méně“ je výkladový překlad.
   Doslova „a s jednou a půl portou méně“, tedy tolerance, nebo pevně 2000 minus 1,5 porty. Ponecháno.
7. **s. 171 pozn. (e) a s. 173 pozn. (k):** koncové „?“ je v 1bitovém skenu zdeformované (vypadá jako „!“).
   Na zvětšenině jde o otazník s poškozeným horním obloukem, ponecháno „?“.
8. **Formule „Dále.“ v jiných dávkách:** „(n) Dále.“ zůstává na s. 304–308 a 438 (nejsou moje). Pro jednotnost
   doporučuji změnit na „Item.“ jako zde.
9. **s. 174 čl. 33 „queue“ („ocas“), s. 171 „draps sans visage“, „taint en folet“, s. 172 „escous“, „clouyere“.**
   Editor je nevysvětluje nebo je zpochybňuje. Překlady jsou provizorní a označené v poznámkách.

## Návrhy do glosáře

Překladatelé ve zprávách `preklad-titul-035.md`, `preklad-090-168.md` a `preklad-170-174.md` už navrhli řadu hesel
(kontrapečeť, soudní pečeť, kastelánie, voyer, poulaine, dávky, daň, volení úředníci, nájemce daně, kabátcářství,
uvítací poplatek, frank, boujon, osnova, paprsek, list brda, kupecké sukno, česaná vlna, rouno, příze, napínadlo,
bastardní sukno, moulée, vlněný odpad, vyčesky, kolovrat, tkalcovský stav). Podporuji je. Doplňuji a zpřesňuji:

| id | cs | fr (tvary) | kategorie | pozn. |
|---|---|---|---|---|
| bourre (úprava) | rozdělit: hedvábný odpad (buret) / vlněný odpad | bourre, bourres; bourre de soie; drap de bourre | látky | dnes heslo „hedvábný odpad ← bourre“ svádí u vlny k chybě (s. 34, 171); *drap de bourre* = hrubé sukno (glosa editora *gros drap*) |
| mykac (doplnit tvar) | mykač | eschardeur, eschardeurs; escharder; eschardes (mykadla) | řemesla | editor (s. 173, pozn. k) se ptá, zda = *cardeurs* |
| soudni-pecet | soudní pečeť | seel aux causes, scel aux causes | listiny | podle ZADANI_REVIZE; dosud chybí ve vrstvě fr |
| uvitaci-poplatek | uvítání, uvítací poplatek | bonne venue, bienvenue, bien-venue, droit de bien-venue | cech | s. 167–168 |
| kontrapecet | kontrapečeť | contre-séel, contre-seel | listiny | s. 23, 25, 35 |
| cour-des-aides | Dvůr pro dávky | Cour des Aides | úřady | titulní list (Vilevault) |
| amoisonne | odměřený (sukno s předepsanou mírou) | amoisonné, amoisonnez; moison | míry | s. 170, 173 |
| bezuhonni-muzi (tvar) | bezúhonní muži | doplnit tvar „preudes hommes“ | | s. 23 |
| pacholek (pozn.) | pacholek (tovaryš) | varlet, varlez, varlès, varles | | doplnit tvar *varlès* / *varles* (s. 24, 171) a do pozn. výjimku s. 167–168 |

## Osoby a místa pro rejstřík (doplněk ke zprávám překladatelů)

- Osoby: Louis-Guillaume de Vilevault (titul), S. de Beauvoisin, R. Camus, Neauville, Mauloue (sekretáři),
  Rassequin Cossart/Coffart, Guillemin Sobart/Jobart; Savary, Borel, Du Cange (citovaní autoři).
- Místa: Meaux (Cité, Marché), Pontoise (jarmark sv. Martina, tržnice), Senlis; Paříž – Rue aux Lombards, špitál
  Sainte-Catherine; Évreux (kostel Panny Marie), Beaumont-le-Roger, Orbec, jarmark Lendit.
