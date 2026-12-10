# Kontrola titul – p07r (sken 9–21): předsádka

Revize podle `.claude/agents/kontrola-prekladu.md` a `zdroje/ZADANI_REVIZE.md`. Přepis `de` porovnán se skeny
`raw/skeny/sken-0009 … 0021.jpg` (drobné písmo ve výřezech), překlad `cs` s originálem. Všech 11 stran má
`stav: zkontrolovano`; `over_strany.py --prisne`: 0 chyb, 0 varování.

## Tabulka stran

| strana | sken | přepis (`de`) | překlad (`cs`) | struktura / poznámky |
|---|---|---|---|---|
| titul | 9 | 2× `afsi` → `assi` | „vyváděti“ → „vykrojit z látky jakékoli šíře“; {bara}; „u Pedra Patricia Meye“ → „vytiskl Pedro Patricio Mey“; sjednocen titul Roiga (člen Rady, místokancléř) | věnovací řádek z nadpisu změněn na odstavec (nadpis „Al Illustrissimo…“ úrovně 1 zůstává jen u věnování p05r); obrázek erbu přesunut za něj (v tisku je erb mezi „Año“ a „1618.“); `popis` erbu rozepsán (polcený štít, slunce s tváří, ruka, věž, šikmé pruhy, strom pod třemi půlměsíci); poznámka o razítku a přípisu přesunuta k titulu |
| p02r | 11 | `afsi` → `assi` | **„za každý papírový arch“ → „za každý arch nevázaného výtisku“** (*pliego en papel*); {marauedis}; „Potvrzení tiskových chyb“ → „Osvědčení o tiskových chybách“; „původní rukopis“ → „předloha“ | značka poznámky (Bourguen) přesunuta za jméno |
| p03r | 13 | `afsi` → `assi` | „za nejjasnějšího pána“ (nejasné *por*) → „[ustanoveného] nejjasnějším…“, resp. „z ustanovení…“; „(la Seo)“ v kulatých závorkách → „katedrály La Seo“ | poznámka o signatuře a kustodě smazána (nejsou text) |
| p03v | 14 | `afsi` → `assi`; akcenty podle tisku `està`, `estè` | „navrhl“ → „narýsoval“ (*traçado*); „prvních a následujících deseti let“ → „deseti let nejblíže příštích“; *principio* jednotně „úvod“ (jednou bylo „titulní list“); „toto naše povolení a schválení“ → „toto naše povolení a dále schválení“; výčet úředníků opraven (*Corregidores* = korregidoři, ne „královští úředníci“; *Assistentes* = asistenti) | poznámka *veynre* zkrácena, značka za „dvacet let“; kustoda vypuštěna z poznámky |
| p04r | 15 | `afsi` → `assi` | *sus Lugartinientes* = „jejich zástupcům“ (ne „místodržícím“); „listiny“ → „této listiny“; konec strany „aby přítomné“ → „aby toto“ (navazuje na p04v) | poznámka o pokračování a kustodě smazána |
| p04v | 16 | bez oprav | **chybělo „Vám“ (*os tengan, guarden*)** – doplněno; „léta Páně narození…“ → „léta od narození…“; „Madridě“ → „Madridu“; vicekancléř → místokancléř; title knihy vyňat z `{…}` | „In diuersorum xj. Fol. Cxviii.“ přeloženo jako záznam v rejstříku Diversorum + nová poznámka |
| p05r | 17 | bez oprav | oslovení *V. S. Illustrissima* podle PROFIL § 5 „Vaše Jasnost“ (bylo „Vaše Nejjasnější Milost“); **věta o „synovi“ opravena** – *alumbrado de sus rayos* se vztahuje ke knize, ne k autorovi; *aumento de estado* „rozmnožovat Váš stav“ | nová poznámka: slunce = figura Roigova erbu (odkaz na titul) |
| p05v | 18 | `essphera` → `esphera` | čtyři strofy přeloženy znovu verš po verši; opraveno: *sus tablas* = „jejich (smaragdů) plošky“, ne „svých desek“; *huyò sus armas, y sus letras teme* = „jejich zbraněmi… jejich učenosti“ (předků), ne „tvými“; *rosicler* = růžová červeň (ne „rožiklér, červené stříbro“) | **báseň převedena z odstavců s „ / “ na bloky `verse`** (13 + 13 + 13 + 6 veršů, počty de = cs); poznámka rozšířena (ruka, slunce, věž v erbu; prubířský kámen → karáty) |
| p06r | 19 | bez oprav (*bizo* je v tisku) | **„Bude-li má práce přijata spíše s pomluvami než s uznáním“ – obrácený smysl**, opraveno na „spíše přijata než pomlouvána“; *en qualquier parte* patří k „zasluhuje“, ne k „vyprávět“; přechodník „přizpůsobujíc“ (ž. r.) odstraněn; *veedores / examinadores* podle glosáře „ohledači / zkoušející“ (bylo „cechovní přísedící a zkušební mistři“); *que son diferentes oficiales* „což jsou rozdílné úřady“; „{Vizcayno}“ vyňato ze závorek (etnonymum, ne termín) | jedna poznámka rozdělena na 4 a umístěna k místům: hříčka *cortar* (stříhat / pomlouvat), Apelles a švec, tisková chyba *bizo*, Bask = Juan de Alcega |
| p06v | 20 | bez oprav | ohledači/zkoušející podle glosáře; *traças y cortes* „střihy {traças} a přístřihy“ (bylo „střihy a kroje“); **„mistrovské výuční listy“ → „mistrovské listy“**; odkaz `[[tab-01|skládaných listech]]` | – |
| p07r | 21 | bez oprav | nadpis „Zkouškový list Královského dvora“ → „Mistrovský list ze zkoušky u dvora“; ohledači {Veedores}, zkoušející {examinador}; kulaté závorky „(veinticuatros)“, „(calzón)“, „(jubón)“ → `{Veyntiquatros}`, `{calçones}`, `{jubones}` podle tisku; „diplom“ → „titul zkoušeného mistra“; „chorální pláště“ → „chorní pláště“; „královská kolbiště“ → „královská klání“; {paño}, {seda}, {adereços de cauallos} | zbytečná poznámka „věta pokračuje“ smazána; nová poznámka k *picar y raspar* |

## Počty oprav

- přepis `de`: 9 (6× `afsi` → `assi`, `essphera` → `esphera`, akcenty `està` / `estè` podle tisku); žádná změna nemění smysl;
- šifry a čísla: 0 (předsádka šifry neobsahuje; data, ceny a lhůty – 5 maravedí, 20/10 let, 50 000 a 10 000 maravedí, 500 a 1000 florinů, data listin – souhlasí se skenem);
- foliace: nic k opravě (`list` [1] r – [7] r odpovídá; sken 10 a 12 jsou prázdné rubové strany);
- věcné chyby překladu: 9 zásadních (p02r *pliego en papel*; p04v chybějící „Vám“; p05r vztah *alumbrado*; p05v *sus tablas*, *sus armas/letras*, *rosicler*; p06r obrácený smysl *menos que recebido murmurado*, *en qualquier parte*; p06v „výuční listy“) a zhruba 25 menších (úřední tituly, *principio*, *Corregidores*, *Lugartinientes*, terminologie ohledač/zkoušející, plynulost);
- struktura: 3 (titul – věnovací řádek nadpis → odstavec a přesun obrázku; p05v – 4 bloky `verse` místo 4 odstavců);
- poznámky: 7 značek přesunuto nebo rozděleno, 4 poznámky smazány (signatury, kustody, „věta pokračuje“), 6 nových (p04v, p05r, p06r ×3, p07r), u p05v rozšířena.

## Sporná místa k rozhodnutí

1. **titul – věnovací řádek** „AL ILLVSTRISSIMO SEÑOR DON ANDRES Roig…“ jsem změnil z nadpisu úrovně 1 na odstavec (na titulním listu jde o součást titulu; věnování samo má nadpis na p05r). Pokud má být v obsahu webu i zde, vrátit `typ: nadpis`.
2. **Oslovení *V. S. Illustrissima*** – podle PROFIL § 5 „Vaše Jasnost“. Pro nižší šlechtice a úředníky (Roig není kníže) by se hodilo spíš „Vaše Urozenost“ nebo „Vaše Milost“; doporučuji rozhodnout pro celou knihu.
3. **Překlady úředních titulů** v listinách: *Corregidores, Assistentes* jsem ponechal jako „korregidoři, asistenti“ (bez českého ekvivalentu), *Alcaldes* = „soudci“, *Alguaziles* = „soudní zřízenci“, *Veyntiquatros* = „radní {Veyntiquatros}“, *Iurados* = „přísežní {Iurados}“. Návrh: sjednotit v glosáři (viz níže).
4. **p05v, verš 10–11** *inmensa mano de entre vn sol y vn roque / te boluio piedra de esmerado toque* – čtu jako heraldickou narážku (ruka, slunce a věž jsou v erbu na titulu); *roque* = šachová věž je výklad, v erbu je spíš věž hradní. Poslední verš poslední strofy („zlaté odlesky jejich [předků]“) je výklad nejasného *de los suyos*.
5. **p06r, poznámka 4** – ztotožnění „Baska“ (*Vizcayno*) s Juanem de Alcegou (Libro de geometria, pratica y traça, 1580) je pravděpodobné, ale v textu není výslovně řečeno.
6. **p07r *picar y raspar*** – překlad „prostřihování a škrábání látek“ s poznámkou; přesný význam *raspar* v krejčovině (vyškrabovaný vzor na sametu?) by bylo dobré ověřit.
7. **p06v / p05r, p05v – ozdoby**: trojúhelníková vinětka (p06v) a řádky lištových ozdob (p05r, p05v) nemají blok `obrazek`; jde o typografický dekor, proto jsem je nedoplňoval. Pokud se mají zachytit jako vinětka na str. 56 (`str_056_obr_1_vineta…`), doplnit výřez `drevorez-0020.jpg`.
8. **p04v** – podepsaní regenti v latinské podobě („don Salvator Fontanet“, „don Philippus Tallada“) – ponecháno podle tisku; v rejstříku osob uvést i kastilské / katalánské podoby (Salvador Fontanet, Felip Tallada).

## Návrhy do glosáře

| id | cs | de (tvary) | kategorie | pozn |
|---|---|---|---|---|
| veyntiquatro | radní (veinticuatro) | Veyntiquatros, veyntiquatro | úřad | Člen městské rady v Seville, Córdobě aj. (24 radních). |
| jurado | přísežný | Iurados, jurado | úřad | Městský přísežný (správce obce) v Kastilii a Valencii. |
| corregidor | korregidor | Corregidores, corregidor | úřad | Královský správce a soudce města. |
| tassa | úřední cena | tassa, tasa | listina | Osvědčení o úředně stanovené ceně knihy (za arch). |
| fee de erratas | osvědčení o tiskových chybách | Fee de Erratas | listina | Osvědčení korektora, že tisk souhlasí s předlohou. |
| carta de examen | mistrovský list | carta de examen, cartas de examen | cech | Listina o vykonané mistrovské zkoušce (u Burguena 2 – od dvora a od města Madridu). |
| adreço (doplnit tvar) | koňský postroj (čabraka) | + adereço, adereços | oděv | V p07r „adereços de cauallos“. |
| juego de cañas | rákosová hra | juegos de cañas | reálie | Jízdní hra s rákosovými oštěpy; zvláštní oděvy. |
| picar | prostřihovat | picar, picado | technika | Ozdobné nastřihávání / dírkování látky. |
| capa de coro | chorní plášť (pluviál) | capas de coro | oděv | Liturgický plášť. |
| brocado | brokát | brocados | látka | – |

**Osoby a místa pro rejstřík:** Andrés Roig (místokancléř Aragonské koruny), Juan Baptista Roig (student, autor básně), Juan de Xerez, Juan Álvarez del Mármol (komorní písaři), Francisco Murcia de la Llana (korektor), Pedro Antonio Serra (generální vikář), Isidoro Aliaga (arcibiskup valencijský), Domingo Abbad y Huerta, Vicente Pérez, Pedro de Contreras, Francisco Gassol, regenti Tallada, Fontanet, Martínez Bloclin, Pérez Manrique; Pedro Gonçalez (Gonzales; vrchní ohledač dvora), Francisco de Soria, Mateo Puello, Alonso Pérez (jubetero), Juan Blanes (aragonský krejčí), Antonio Viscarreta, Domingo de Amaya, Alfaro; Juan de Alcega (podle výkladu „Vizcayno“); tiskař Pedro Patricio Mey; Apelles. Místa: Valencie, Madrid, Zaragoza, Champagne, Montesa, Alfama, Silla, Barcelona.
