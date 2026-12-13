# Revize bar-1898: titul, 225–241

Revidovalo se všech 18 stran. Přepis `de` jsem porovnal se skenem `raw/skeny-bar/sken-NNNN.png` (strany 232 a 237 po šesti
pruzích, sporná místa jsem si zvětšil). Navíc jsem `de` strojově porovnal s pomocným OCR po slovech, abych našel vynechaná
a přidaná slova a čísla řádků, která se dostala do textu. Zkontroloval jsem věrnost a plynulost `cs`, strukturu bloků
a návaznost přes hranice stran, včetně hranice dávek 232/233. Terminologii jsem sjednotil podle `ZADANI_REVIZE.md`.
Všechny strany mají `stav: zkontrolovano`, `overeno_clovekem: false`.
`over_strany.py knihy/bar-1898 --prisne`: 0 chyb, 0 varování. Glosář jsem neměnil.

## Opravy po stranách

| strana | změny |
|---|---|
| titul | cs: odstraněno přidané slovo „NAKLADATEL“, které v tisku není. |
| 225 | de: „judicaverint. . . . . . .“ (tečka a šest teček podle tisku). cs pozn. ¹: plynulejší „tam nesmějí prodávat obuv“; „census sutorum aliunde venientium“ přeloženo přesněji: „poplatek {census}, který platí ševci přicházející odjinud“. „Martinské peníze“ → „martinské peníky“. |
| 226 | de: na konci pozn. ¹ „worden,“, protože tisk má čárku místo tečky. Smysl to nemění, poznámku jsem proto nepřidal. |
| 227 | jen jednotný tvar „peníky/peníků“ (viz níže). |
| 228 | Pozn. 3 přepsána: *y* = střhn. *ie*, nejde o tiskovou chybu, ve větě však chybí zápor. |
| 229 | **de: odstraněno slovo „so“ v čl. 4** („umb degelichen loyn ~~so~~ von unser frauwen“). Ve skenu tam stojí číslo řádku 30, které OCR přečetlo jako „so“. Podle toho jsem upravil i cs. **cs, konec čl. 5: opravena chybná vazba** přes hranici stran: „a také nemá žádného | pracující muž pomáhat“ → „a také žádný | pracující muž nemá jinému pomáhat …“ (s. 230). Pozn. 7 („ächber“): ve skenu je nad *a* jen jedna tečka, snad poškozená přehláska. |
| 230 | Úprava prvního bloku kvůli opravené vazbě (viz 229). |
| 231 | Značka ᵈ přesunuta na „A“, kde stojí v tisku („indᵈ“). Čl. 21 (kožešník) „v domě nějakého muže“ → „v něčím domě“ (*in eyns mannes huse*). Pozn. 3 doplněna o nejasné „uß eyne mr.“. |
| 232 | **Mzdy krejčích, čl. 25–30.** Přepis jsem ověřil řádek po řádku proti skenu a sedí, včetně „mannesᵃ“, „dubelᵇ“, „3¹/₂ ß.“, „2¹/₂ ß.“ a „henken“, které je v tisku zřetelné. cs: „krejčí šatů {cleyder snyder}“ podle zadání. Plynulejší čl. 30. Čl. 31 „vinnému pacholkovi“ → „sklepníkovi {wynknechte}“ (původní tvar zněl jako „provinilému“). Pozn. 3 k *sarrock* přepsána: jde o oděv, ne o látku, a vysvětluje rozpor s glosářem. |
| 233 | „bez úskoku“ → „bez lsti“ (*ain geverde*). Čl. 39 „z masa“ → „jako maso“. Pozn. 2 přepsána: *y des dags* = denně (střhn. *ie*), nejde o tiskovou chybu. |
| 234 | **Struktura: poznámka a) přesunuta na konec strany** (byla mezi čl. 42 a záhlavím č. 3). „herink“ → „sleď“, sjednoceno se s. 229–230. „purkmistr“ → „purkmistři“. „Johanna“ → „Johana“ podle s. 229. „bez úskoku“ → „bez lsti“. |
| 235 | „nikomu k lásce ani k žalu“ → „… ani ke škodě“. *Ufsatzt und argelist* → „úskoku a zlé lsti“, *ungeverlich* → „bez lsti“. *Segelen und blyen* → „zapečetit a zaplombovat {blyen}“ podle glosáře (zaplombovat ← blijen). V pozn. 4 opraven tvar na „decklochen“. |
| 236 | **Kirpurger / Binger doicher → „kirchberská / binžská sukna“** podle zadání, upravena i pozn. a) a pozn. 3. **„gesellen“ → „spolučlenové cechu“** (zdůvodnění je v pozn. 4). „litschen“ → „okraje (lemy)“, aby to odpovídalo glosáři (okraj látky ← litzen). Přeformulováno ustanovení o přetahování zákazníků („gemans hait vur sym gewande stain“). Plynulejší začátek řádu 1454. |
| 237 | **Mistrovské kusy.** Přepis jsem ověřil proti skenu a sedí, včetně „tapert/tabert“, „ufgesneden koller“, „glenken oder ufglaichten armen“ a lakuny „( . . . . . / . . . . . . )ᵃ“ = 11 teček. Poškozená litera „frauwen“ (ulomená hlava *f*) zůstává jako *frauwen*. cs: „s kloubovými čili v lokti tvarovanými rukávy“ podle zadání: tisk tu staví vedle sebe dvě pojmenování (*oder … wie man das nent*), pozn. 3 je doplněna. „fígl“ → „klička“. „purkmistra“ → „purkmistrů“. *Keyne geverde* → „lest“. |
| 238 | „purkmistr“ → „purkmistři“ (3×). Data: „v sám den“ → „právě v den“. Odstraněna nadbytečná čárka („dopřáli, dopřáváme a povolujeme“). |
| 239 | „pro nás, purkmistra {burgermeistern}“ → „purkmistry“, protože *burgermeistern* je dativ plurálu. |
| 240 | **de: „helfte“ → „helftc“.** Tisk má zřetelně *c*, ověřil jsem to zvětšením. Tisková chyba zůstává a vysvětluje ji nová pozn. 3. |
| 241 | „v sám den sv. Řehoře“ → „právě v den blahoslaveného Řehoře“ (*ipsa die beati*), sjednoceno se s. 238. |

**Sjednocení napříč oběma dávkami**
- Mince: glosář má *peník*, proto „1 peník, 5 peníků, 2 peníky“. Dosud se psalo „peněz/peníze“ (s. 225–232) vedle „peníků“ (s. 233n.), opraveno 31 výskytů.
- *Aen / ain geverde, ungeverlich, keyne geverde* = „bez lsti“, *argelist* = „(zlá) lest“, *ufsatzt* = „úskok“.
- *Burgermeister* = „purkmistři“ tam, kde jde o plurál nebo o radu jako celek (s. 228, 234, 237, 238, 239). Singulár „purkmistrovi“ zůstává tam, kde tisk má „eym scholtis oder burgermeister“ (s. 240–241).
- *Hering* = „sleď“.
- Data „ipso / ipsa die“ = „právě v den“.

Hranice stran jsem zkontroloval všechny. `pokracovani: true` je jen u skutečně pokračujících odstavců: s. 226, 227, 229, 230, 231, 235, 237, 238, 239 (text i poznámka ¹) a 241. S. 232 končí celým čl. 33 a s. 233 začíná čl. 34, pokračování tedy správně chybí. Slovo „ver-|hoden“ (s. 238/239) zůstává celé na s. 238 podle výjimky v `kniha.yaml`.

## Rozhodnutí nejistých míst z překladatelských zpráv

| místo | rozhodnutí |
|---|---|
| 225 pozn. ¹ „8 senatoribus“ | ve skenu ověřeno, ponecháno včetně poznámky |
| 226 „intineri“ | tisková chyba, v de ponechána, poznámka zůstává |
| 228 „sich y beclagen dorfen“ | *y* = *ie* (podle zadání nejde o tiskovou chybu), chybí zápor. Přeloženo podle smyslu, poznámka přepsána |
| 228 nesedící ceny (60 × 6 hl.) | ponecháno bez poznámky. Hodnotu *engelsch* a poměr haléř/peník/šilink z textu nelze jistě určit, viz sporná místa |
| 229 „ächber“ | ponecháno, poznámka zpřesněna (jedna tečka) |
| 229 „kerster“, 230 „laufen“, „zu vuderen“, 231 „laisen“, „zusleger“, „spülknecht“, „bruholz“, „swaiff schiff“ | výklady i poznámky ponechány, vesměs nejisté (viz níže) |
| 231 „na gehur“ | tisková chyba za *gebur*, ponecháno s poznámkou |
| 231 čl. 21 „fur kost“ | ponecháno doslovné „a za stravu, jak je obvyklé“, poznámka uvádí obě čtení |
| 232 „beregen / unberegen“ | podšité / nepodšité podle zadání, poznámka ponechána |
| 232 „sarrock“ | „sarrock {sarrock}“ jako ženský oděv, poznámka přepsána. Úpravu glosáře navrhuji níže |
| 232 „henken“ | v tisku zřetelně *henken*. V de ponecháno, v cs „huka {henken}“ s poznámkou podle zadání |
| 232 čl. 31 (soppen) | výklad v poznámce ponechán |
| 233 „y des dags“ | *y* = *ie* → „denně“, nejde o tiskovou chybu, poznámka přepsána |
| 233 „roren“, „sticken / snyden“ | ponecháno („okopávání“, „zarážení kolů a řez“) |
| 234 „vier alde meister“ | „mistři“ s poznámkou, že jde o volené představené cechu (funkčně cechmistry) |
| 235 „XC quinto“, „ufsatzt“, „verandert“ | ověřeno ve skenu. *O* je poškozená litera, „verandert“ je v tisku bez přehlásky |
| 235 „gelden“ | „koupit“, poznámka ponechána |
| 235 „gehoyrsam syn mit synen hosen“ | **ponechán doslovný překlad s poznámkou** (možná chyba za *boessen*). K rozhodnutí člověkem |
| 235 „slagedoicher“, „gesmeltzt“, „kemmerssen“, „drome“ | ponecháno s poznámkami |
| 235 datace „sabbato post Letare … XC quinto, more treverensi“ | bez přepočtu podle zásady, že data převádí jen editor. Připadá v úvahu 4. 4. 1495 nebo 19. 3. 1496 (podle trevírského stylu obojí rok 1495) |
| 236 „lack“ | ověřeno ve skenu (skvrna u *c*) |
| 236 „litschen“ | „okraje (lemy)“ podle glosáře, smysl zákazu je nejistý (poznámka) |
| 236 „gesellen“ | **spolučlenové cechu**, ne tovaryši. Mistři zde znamenají čtyři volené představené. Oznámení o barvivech a kartách na prodej je určeno majitelům dílen, kteří je kupují, a řád je sám nazývá „unse geselschaff“ (dělení pokut mezi bratrstvo a společnost). Tovaryši navíc v řádu tkalců vystupují jako *knechte* (s. 235). Zdůvodnění je v pozn. 4 na s. 236 |
| 236 „wispenning, as man zugebode verboet“ | ponecháno „[jež se platí,] když se svolává na shromáždění“, nejisté |
| 236 „mit dem bogen geslain“ | ponecháno s poznámkou, že ustanovení v otištěném znění chybí |
| 237 „ufgesneden koller“ | „vystřižený límec“, výklad v poznámce (nejisté) |
| 237 „glenken oder ufglaichten armen“ | „s kloubovými čili v lokti tvarovanými rukávy“ podle zadání, poznámka doplněna |
| 237 „vermyst“, „micklicher proven“, „versnyden“, „hoesten zappen“ | ponecháno („vyměří“, „podle náležité zkoušky“ s poznámkou, „pokazil při stříhání“, „z nejdražšího čepu“) |
| 237 „frauwen“ (irauwen) | poškozená litera, ponecháno *frauwen* |
| 238 „vurschin“ | v tisku drobná značka nad *u*, ponecháno *vurschin* |
| 238 „ane geboren“ | ponecháno s poznámkou |
| 239 „gulde“, „uswendigen laissen“, „anzel“ | ponecháno („koupil“, „dát [zpracovat] mimo [město]“ s poznámkou, „poměrný podíl“) |
| 240 „helfte“ | **opraveno v de na „helftc“** podle tisku, s poznámkou |
| 240 „dem selben“ (uprchlý tovaryš) | ponecháno dvojznačně „u něho / mu“ |
| 241 datace LXX | pozn. 1 (12. 3. 1471) ponechána |

## Zbývá ověřit člověkem
1. **s. 235** „unde gehoyrsam syn mit synen hosen“ – cs: „a být poslušný se svými nohavicemi {hosen}“ (s pozn. 3). Návrh: buď ponechat, nebo přeložit podle smyslu „a být poslušný [a platit] své pokuty“ s poznámkou o možném chybném zápisu *hosen* za *boessen*.
2. **s. 236** „So wer Kirpurger doicher gilt“ – podle zadání „kirchberská sukna“ (Kirchberg v Hunsrücku). Překladatel měl Kirburg ve Westerwaldu. Ztotožnění by měl potvrdit člověk. Poznámka uvádí obě možnosti.
3. **s. 236** „die sal er laissen, so wie er die gilt“ – „má je [druhým] přenechat za tolik, za kolik je koupil“. Možné je i čtení „má je ponechat tak, jak je koupil“, tedy bez dalšího zpracování.
4. **s. 237** „mit eym ufgesneden koller“ a „mit glenken oder ufglaichten armen“ – oba výklady jsou nejisté. Dobře by bylo ověřit je v DWB nebo v Rheinisches Wörterbuch (*Gelenk-Ärmel*).
5. **s. 232** „sarrock“ – druh ženského oděvu není určen. Podobu „sarrock {sarrock}“ určuje zadání.
6. **s. 228** ceny chleba: 60 chlebů × 6 hl. by při 20 ß. za maldr dávalo 1 ß. = 18 hl. Bez znalosti poměru haléř/peník v Koblenci 1405 to nelze ověřit. Nejde o chybu přepisu, čísla jsou podle skenu.
7. **s. 231** „uß eyne mr.“ (čl. 17) – „plná marka“ je nejisté. 14 ß. „na nejvzdálenější místo“ a zároveň „marka“ do vyjmenovaných ulic se může krýt s markou = 12 ß., pak by šlo o „jen marku“.
8. **s. 226** konec pozn. ¹ – tisk má „worden,“ (čárka), převzato beze změny.

## Návrhy do glosáře (neprovedeno)
| id | cs | de (tvary z tisku) | kategorie | pozn. |
|---|---|---|---|---|
| krejci (doplnit) | krejčí | snyder, snydern, cleyder snyder | řemeslo | *cleyder snyder* = krejčí šatů (Koblenz 1416) |
| cech-krejcich (doplnit) | cech krejčích | snyder ampt, snyder amptz | cech | |
| tabard (doplnit) | tabard | thabart, tabart, tapert, tabert | oděv | |
| kabatec (doplnit) | kabátec | wambusch | oděv | |
| huka (doplnit) | huka | henken | oděv | jen jako chybné čtení editora za *heuken* |
| kukla (nové) | kukla | kogel, kogelen | oděv | kápě s límcem přes ramena (Gugel) |
| sarrock (nové) | sarrock | sarrock | oděv | **vyjmout tvar *sarrock* z hesla barchet** nebo k barchetu doplnit, že v Koblenci 1416 jde o ženský oděv. Teď web odkazuje na látku |
| jednoduchy / dvojity / prosty (nové) | jednoduchý (bez podšívky) / dvojitý (podšitý) / prostý | eynfeldich, eynfeldiger, eynfeldigen / dubel, dubelen, dubil / slecht, slechten, slechter | oděv | |
| podsity (nové) | podšitý / nepodšitý | beregen / unberegen | oděv | výklad pravděpodobný |
| limec (nové) | límec | koller | oděv | |
| kozesnik (doplnit) | kožešník | peltzer, kursener | řemeslo | |
| kozesinove-zbozi (doplnit) | kožešinové zboží | peltzwerk | | |
| kloboucnik (doplnit) | kloboučník | hodemecher, hodemechern, filzhodemecher, filzhodemechern, hodemechermeisteren, hodemeistern | řemeslo | |
| tkadlec-vlny (doplnit) | tkadlec vlny | wever, weber, wollen amptz | řemeslo | |
| cech (doplnit) | cech | zunft | | |
| ucen (doplnit) | učeň | leerknabe, leerknaben, lereknaben, knabe, knab, lerknechten | | |
| starek (doplnit) | stárek | meister knecht, meister knechten | | |
| pokuta (doplnit) | pokuta | penen, boessen | | |
| bily-penik (doplnit) | bílý peník | wispenning, wyspennink | mince | |
| spolubratr (doplnit) | spolubratr | broder | | |
| bratrstvo (doplnit) | bratrstvo | broderschoff, broderschof, broderschaft | | |
| zaplombovat (doplnit) | zaplombovat | blyen | | |
| okraj-latky (doplnit) | okraj látky | litschen | látka | smysl ustanovení nejistý |
| boryt, morena (doplnit) | boryt, mořena | weyt; rode | barvivo | |
| mykaci-stetky (nové) | mykací štětky (karty) | karten | nástroj | |
| prikryvka (nové) | přikrývka (houně) | deckelocher, decklocher, decklochen | textil | |
| cesacka (nové) | česačka vlny | kemmersse, kemmerssen, kemmersen | řemeslo | |
| strize (nové) | stříž | scharen, schorhare | surovina | |
| sled (nové) | sleď | hering, heringe | potraviny | sjednoceno v textu |
| sklepnik (nové) | sklepník | wynknecht | řemeslo | |
| koflik, kvarta, am, maldr, libra, lot, jitro (nové) | koflík, kvarta, ám, maldr, libra, lot, jitro | kop, koppe; quart, quarte; amen; malder; phunt, punt, pontz; loit, loyt; morgen | míry | |
| bez-stravy (nové) | bez stravy / se stravou | vurrechtes, vurrechtz, vorrechtes / in der koste, mit koste | mzda | |
| denni-mzda (nové) | denní mzda | dageloyn, dageloin, degelichen loyn | mzda | |
| amtman (nové) | amtman | amptman, Amtmann | úřad | *ampt (zu Covelentz)* = správní okrsek. Pozor: glosář vede *ampt → cech* |
| sultys (doplnit) | šultys | scholteiße, scholtis, Schultheiss, villicus | úřad | |
| celnik (nové) | celník | Zöllner, thelonearius, theolonarius | úřad | |
| cedulka (nové) | cedulka (listina řádu) | zedel, zedels, zedele | listina | |
| penik (poznámka) | peník | d., den., denarius, pennig | mince | doporučuji výslovně uvést plurál „peníky / peníků“, aby se v textech nemíchalo „peníz/peněz“ |

**Osoby a místa pro rejstřík:**
- Osoby: Max Bär, Werner z Falkensteinu (trevírský arcibiskup), Johan Rumlean von Coveren (amtman 1416), Johan pán z Eltzu (amtman 1432), F. X. Kraus, Lacomblet, Lamprecht, Reisach a Linde.
- Místa: Koblenc (Covelentz, Confluentia), Trevír (Trere), kapitula sv. Simeona, Kobern (Coveren), Mosela, Kolín nad Rýnem, Kirchberg (Kirpurg, nebo Kirburg), Bingen, Montabaur (Montebuyrs), Freiburg im Breisgau.
- Koblenzské ulice a místa: Gorgengasse, Leergasse, Wisergasse, Nunnengasse, Rolantzgasse, Kastergasse, Graben, dvůr sv. Florina, kostel Panny Marie, Burgtor, Alter Hof.
