# Revize pastoret-1811: titul, s. 30–33, 60–64

Všechny strany jsem prošel proti skenu (`raw/skeny-pastoret/sken-NNNN.png`, každý řezaný na 6 vodorovných pruhů
s překryvem, marginálie a sloupce poznámek čteny zvlášť). Přepis `de` odpovídá tisku na všech stranách; opravy jsou
jen v překladu a v poznámkách. Všechny strany mají `stav: zkontrolovano`, `overeno_clovekem: false`.
`python -I -X utf8 nastroje/over_strany.py knihy/pastoret-1811 titul 030 031 032 033 060 061 062 063 064 --prisne`
→ 10 stran, 0 chyb, 0 varování.

## Opravy po stranách

| str. | co se změnilo | proč |
|---|---|---|
| titul | beze změny (stav) | přepis i poznámky odpovídají skenu (znak Císařství: orel ve štítu, řetěz Čestné legie, plášť, žezlo a ruka spravedlnosti; razítka BN a DON). Blok obrázku se nedoplňuje, stejně jako u secousse-1755/titul. |
| 030 | beze změny (stav) | přepis ověřen; konec předchozí listiny („… JEAN DE REILHAC“) správně vynechán; NOTES (a), (b) patří k listině pro Montivilliers (odkazy (a), (b) v jejím nadpisu) a jsou přepsány; jiné poznámky na straně nejsou. |
| 031 | čl. 9: „jakož i se sukny zhotovenými…“ → „s řečenou značkou a okrajem, jaké mají sukna zhotovená v našem … městě“ | *comme aux draps faiz* = „jako [jsou] na suknech“, ne další předmět podvodu |
| 031 | nová poznámka 4 k „lisent … entre eulx et le jour“ (*lire le drap*) | technický výraz, výklad pro čtenáře |
| 031 | zpřesněna pozn. 3 (*coture*) a pozn. 5 (*ou dehors d'icelle*); poznámky přečíslovány podle pořadí v textu | viz sporná místa |
| 032 | čl. 11: „mají ve zvyku nastupovat…“ → „Bývá zvykem, že řemeslníci … nastupují…“, „pevně dané“ → „pevně stanovené“ | věrnější *A esté accoustumé* a plynulejší |
| 033 | beze změny (stav) | NOTES (a) „Transcrit d'après le registre IXˣˣXVIII … pièce ccxxvj“ a (b) „Voyez les lettres de Charles VII, avril 1453…“ patří k listině pro Bordeaux (odkaz (a) v jejím nadpisu) – správně vynechány |
| 060 | „jiných kusů oděvu {garnemens} a oděvů {habitz}“ → „jiných oděvů {garnemens} a šatů {habitz}“ (2×) | sjednocení podle ZADANI_REVIZE (garnemens = oděvy, habitz = šaty) a podle s. 402–404 (Poitiers); NOTES (a), (b) patří k listině pro La Rochelle, konec listiny pro kušiníky v Rouenu („… CHALIGAUT“) vynechán správně |
| 061 | totéž sjednocení (garnemens, garnimens, habitz) | ZADANI_REVIZE |
| 061 | článek o odchodu pacholka před svátky přeložen jasněji: „odsloužil by … celých dvacet dní a [zbývalo by] patnáct dní do svátků … nesměl by … odejít, dokud nepomine nejbližší svátek po tom, kdy by chtěl odejít“; pozn. 2 doplněna | dřívější „byl by [u něho] v posledních patnácti dnech“ bylo nejasné; výklad opřen o navazující ustanovení o mzdě „za patnáct dní před svátkem“ |
| 062 | beze změny (stav) | přepis ověřen včetně porušených míst (viz níže) |
| 063 | beze změny (stav) | závěrečná formule listiny starosty („Ainsi signé, E. PIERRE.“) je samostatný odstavec; datum listiny starosty je součástí věty „En temoin de ce…“ (není to formule „Donné…“), proto zůstává v odstavci |
| 064 | beze změny (stav) | „Donné à Tours…“, „Et signé en marge…“, „Donné à Paris…“, „Ainsi signé…“ jsou samostatné odstavce; od „(a) Permission de tester accordée à l'Évêque de Tournay“ vynecháno i s NOTES (a) „Transcrit sur la 221.ᵉ pièce du registre 198“ a (b) Guillaume Fillastre |

Formule (úvod „Ludvík, z Boží milosti král Francie, všem, kdo tuto listinu uvidí, pozdrav“ / „Oznamujeme všem
přítomným i budoucím“, „Přikazujeme proto…“, „Na svědectví toho jsme dali k této listině připojit svou pečeť“,
„A aby to bylo pevné a stálé navždy … s výhradou našeho práva v jiných věcech a práva kohokoli jiného ve všech“,
„Dáno v … léta Páně …, našeho kralování …“, „Takto podepsáno: Z rozkazu krále, na zprávu rady / v jeho radě“,
„Visa. Contentor.“) odpovídají secousse-1755. Strany 402–405 a 474–478 zatím nemají `stav: zkontrolovano`; terminologii
jsem sjednotil s jejich stávajícím překladem (garnimens = oděvy, habitz = šaty, robbes = šaty).

## Nejistá místa z překladatelovy zprávy – rozhodnutí

| str. | místo | rozhodnutí |
|---|---|---|
| 30 | marginálie „CHARLES VI, à Poitiers, le 12 Mars 1435.“ | na skenu jasně „VI“ – tisková chyba, ponecháno v `de`, v `cs` „Karel VI. [správně VII.]“ s poznámkou (Karel VII., 14. rok vlády → 12. 3. 1436 n. st.). Marginálii vložené listiny ponechávám jako samostatný odstavec, obdobně jako záhlaví hlavní listiny. |
| 30 | „à deux lieues du Havre, A cette époque“ | na skenu skutečně čárka a velké A – tisková chyba interpunkce, ponecháno |
| 31 | „au nombre de xxij filz“ | tisk jasný; překlad „na počet 22 nití“ s poznámkou (pravděpodobně stovky nití osnovy) – ponecháno jako sporné |
| 31 | „coture“ (čl. 3 a 8) | tisk na obou místech zřetelně *coture*; ponecháno „vazba {coture}“, poznámka rozšířena o čtení *couleur* pro čl. 8 |
| 31 | „lisent lesdits draps entre eulx et le jour“ | ponecháno „prohlížejí a „čtou“ proti dennímu světlu“, doplněna poznámka (*lire le drap*) |
| 31 | „ou dehors d'icelle“ | potvrzeno čtení „na jeho vnější straně“: *ou* = *au* jako v čl. 7 „ou lieu de pure graine“ |
| 31 | „de devant les gardes“ | na skenu „de“ na konci řádku a „devant“ na dalším bez spojovníku; ponecháno „de devant“ |
| 32 | „heures cortes“ | tisk jasný; ponecháno s poznámkou (*certes*) |
| 61 | „icculz serviz“ | písmo v této pasáži má poškozená *e* (tcmps, quinzc, fcste); přepis *iceulz* je správné čtení, ne oprava |
| 61 | článek o odchodu pacholka | viz tabulka oprav; výklad zůstává sporný |
| 62 | „le gros sin de commune de ladite sonnera“, „de deux six deniers“, „mesturiers“, „de ferme“ | ověřeno na skenu, tisk tak opravdu zní; ponechány poznámky (vypadlé *ville*, vypadlé *solz*, *mesturiers* snad za *cousturiers*, *de ferme* nejasné) |
| 63 | „auons et tenu auons et tenons“, „l'an CCCC trente ung“, „que eulz qui“ | ověřeno na skenu; poznámky ponechány |
| 64 | „ainsi, se fait, mis ou donné“ | ověřeno; poznámka (*ainçois*) ponechána |

## Sporná místa k rozhodnutí člověkem

1. **s. 31, čl. 2 – „faiz et ourdiz chacun au nombre de xxij filz du moins“**: překlad „zhotovena a snována nejméně
   na počet 22 nití {filz}“. Pokud se potvrdí, že jde o stovky nití osnovy (2 200), stačí poznámka; jinak by mohlo
   jít o počet „portées“ (svazků po 20–40 nitích).
2. **s. 31, čl. 3 a 8 – *coture***: navrhuji ponechat „vazba {coture}“; pokud by se v jiném vydání (např. Archives,
   JJ 198) našlo *couleur*, v čl. 8 změnit na „z vlastní vlny a barvy sukna“.
3. **s. 61 – odchod pacholka**: „s'il auoit servy sondit maistre par le temps de vingt jours iceulz serviz, et quinze
   jours paravant les festes … ledit varlet ne se porroit departir … jusques à ce que la prouchaine feste de s'en
   vouloir deppartir fust passée“ → „odsloužil by … celých dvacet dní a [zbývalo by] patnáct dní do svátků …,
   nesměl by … odejít, dokud nepomine nejbližší svátek po tom, kdy by chtěl odejít“.
4. **s. 62, čl. 7 – „confrerie de Saint-George, de ferme en l'église Saint-Sauveur“**: překlad „zřízeného {de ferme}“;
   jiné možné výklady: písařská chyba (*fondée*), nebo „trvale usazené“.
5. **s. 62, čl. 6 – „mesturiers“**: překlad „řemeslníci {mesturiers}“; pravděpodobně chyba za *cousturiers* (šiči).
6. **s. 30 – marginálie vložené listiny Karla VII.** je v datech samostatný odstavec (ne nadpis úrovně 3 jako
   „Suite des Lettres de Louis XI.“). Pokud se v edici má marginálie vložené listiny značit jinak, je třeba to
   sjednotit napříč knihou.

## Návrhy do glosáře (fr → cs)

Beru za své návrhy z `preklad-titul-064.md` (půlsukno, velké sukno, červec, pruh-vada, krejčovství, kabátcářství,
melírovaný, skané nitě, vosková pečeť, olověná pečeť, vikomtství, reál, appleger, nádeník, řádný výběrčí, guvernér,
pairové, zvolení přísežní). Navíc nebo upřesněno:

| id | cs | fr (tvary) | kategorie | pozn |
|---|---|---|---|---|
| kus-odevu (úprava) | oděv / kus oděvu | garnement, garnemens, garnimens, garniment | oděv | ZADANI_REVIZE pro pastoret určuje „oděvy“; v glosáři je „kus oděvu“ – sjednotit nebo uvést knižní výjimku |
| odev (úprava) | oděv / šaty | habit, habits, habitz | oděv | ZADANI_REVIZE: habitz = šaty; glosář „oděv“ – knižní výjimka pro pastoret |
| cist-sukno | číst sukno (prohlížet proti světlu) | lire, lisent (les draps) | soukenictví | ohledání sukna proti dennímu světlu, s. 31 |
| ohledac (doplnit tvar) | ohledač | visiteur, visiteurs | cech | v glosáři je jen *esgars* apod., kniha.yaml má visiteurs = ohledači |
| boryt (doplnit tvar) | boryt (guède) | gayde, taint en gayde | barvení | tvar z Montivilliers (s. 31) |
| kabatec (doplnit tvary) | kabátec | prepoins, prepoint | oděv | La Rochelle |
| kabatcar (doplnit tvar) | kabátcář | prepointier, pourpointiers | řemesla | |
| sin | zvon (obecní) | sin, sing, seing | správa | „le gros sin de commune“ (s. 62) |
| exoine | zákonná překážka (omluva) | exoine | právo | s. 62 |

## Osoby a místa pro rejstřík

Beze změny proti zprávě překladatele: Ludvík XI.; Karel VII.; Ludvík XII.; Raoul Esclumeau (starosta La Rochelle
1431); E. Pierre; Budé (sekretář 1436); G. Picart; Rolant; J. Chastel; Chaligaut; René Choppin; Armand-Gaston Camus;
Claude-Emmanuel de Pastoret. Místa: Montivilliers (Monstiervillier), Caux, Le Havre, Rouen, Saint-Lô, Poitiers,
Paříž, Tours, La Rochelle (kostel Saint-Sauveur, bratrstvo sv. Jiří).
