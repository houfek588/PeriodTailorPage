# Zadání revize – bar-1898

Revize přepisu a překladu po stranách (titul, 225–241). Závazné jsou `PRAVIDLA_PREKLADU.md`, `PROFIL_OBORU.md`,
`poznamky_k_prekladu` v `kniha.yaml` a `zdroje/ZADANI_AGENTUM.md`. Překládali dva agenti (titul–232 a 233–241),
jejich zprávy jsou v `zdroje/kontrola/preklad-*.md` – projdi u každé strany uvedená nejistá místa a nejasná slova
a rozhodni je jednotně. Sesterská kniha je **loesch-1907** (kolínské listiny): stejné věci překládej stejně.

## Co kontrolovat
1. **Přepis `de` proti skenu** (`raw/skeny-bar/sken-NNNN.png`, NNNN = pole `sken`; čti ve 3 vodorovných pruzích,
   poznámky pod čarou zvětšené). Dočasné soubory jen do vlastní podsložky scratchpadu. Hlídej vynechané nebo zdvojené
   řádky, ä/ö/ü, ß, zlomky (3¹/₂), čísla (částky, data, čísla článků), horní indexy poznámek a jejich přiřazení, čísla
   řádků z okraje (nemají být v textu). **Tiskové chyby se neopravují** – v `de` zůstávají podle tisku, v `cs` se
   překládá smysl a chyba se vysvětlí poznámkou `[^n]`.
2. **Věrnost a plynulost `cs`**: posuny smyslu, vynechávky, negace, čísla, částky a data, latina přeložená.
3. **Struktura**: nadpis oddílu VIII = úroveň 1 (s. 225), záhlaví listiny = úroveň 2 (jedním blokem s datem), vlastní
   nadpis řádu („Ordenonge der wever …“, „Ordenonge der hodemecher.“) = úroveň 3, údaj o prameni = samostatný odstavec,
   poznámky pod čarou na konci strany, každá zvlášť, začínají značkou z tisku. `pokracovani: true` jen u skutečně
   pokračujícího odstavce (ověř návaznost i přes hranici dávek 232/233).
4. **Terminologie** podle tabulky níže a `kniha.yaml`; při prvním výskytu na straně termín z tisku ve `{…}`.
5. Po úpravách `python -I -X utf8 nastroje/over_strany.py knihy/bar-1898 <id…> --prisne` → 0 chyb, pak
   `stav: zkontrolovano` (`overeno_clovekem` zůstává false).

## Sjednocení termínů a čtení
| tisk | cs | pozn. |
|---|---|---|
| ampt (cech): wollen ampt, snyder ampt, ampt der hodemecher | cech, cech tkalců vlny, cech krejčích | |
| ampt zu Covelentz, in daz ampt von Covelentz gehorich | amt (okrsek) Koblenz / koblenzský amt | správní okrsek amtmana; **bez `{…}`**, s poznámkou při prvním výskytu |
| amptman | amtman | úředník trevírského arcibiskupa |
| scholteiß, scholtis | šultys | |
| scheffen | šepmistři | |
| zunft, broderschaft, geselschof | cech, bratrstvo, společenství | |
| gesellen (v řádu tkalců, s. 236) | rozhodni podle kontextu: tovaryši, nebo spolučlenové cechu; zdůvodni ve zprávě | glosář: geselle = tovaryš |
| cleyder snyder, snyder | krejčí (cleyder snyder = krejčí šatů) | |
| rock, frauwen rock | suknice, ženská suknice | |
| kogel, kogelen | kukla | |
| tabart, thabart, tapert, tabert | tabard | |
| wammesch, wambusch | kabátec | |
| hoisen | nohavice | |
| heuke, henken (s. 232, čti jako heuke) | huka | |
| sarrock | sarrock (ve `{…}`) | ženský oděv; v Kolíně jinde látka (barchet) – zde ne |
| eynfeldich / dubel / slecht | jednoduchý (bez podšívky) / dvojitý (podšitý) / prostý | |
| beregen / unberegen | podšité / nepodšité | |
| ufgesneden koller | vystřižený límec | výklad v poznámce, nejisté |
| mit glenken oder ufglaichten armen | s kloubovými (v lokti tvarovanými) rukávy | *glenk* = Gelenk; nejisté – do poznámky |
| peltzer, kursener; peltzwerk | kožešník; kožešinové zboží | |
| filzhodemecher, hodemecher | kloboučník (výrobce plstěných klobouků) | |
| wever | tkadlec (vlny) | |
| doich, gewant | sukno | Binger / Kirpurger doicher = binžské / kirchberské sukno |
| weyt, rode, karten | boryt, mořena, mykací štětky (karty) | |
| deckelocher, decklochen | přikrývky (houně) | |
| lerknecht, leerknabe | učeň | meister knecht = stárek |
| boesse, pene | pokuta | |
| mr., ß., d., hl., alb., brab. | marka, šilink, peník, haléř, albus (bílý peník), brabantský | engelsch = anglický peník |
| malder, phunt, loit, quart, kop, ame, morgen | maldr, libra, lot, kvarta, koflík, ám, jitro | |
| y (mhn. ie: „da geit y eyme brode abe“, „purificacionis y des dags“) | je, vždy, každý | ne tisková chyba – přelož podle smyslu („denně“, „z každého chleba“) |
| vurrechtes / in der koste | bez stravy / se stravou | |
| more treverensi, secundum stilum treverensem | podle trevírského stylu | rok začínal 25. března |

## Zpráva
`knihy/bar-1898/zdroje/kontrola/revize-titul-241.md` – co jsi opravil (po stranách), jak jsi rozhodl nejasná místa
z překladatelských zpráv, co zůstává k ověření člověkem (s citací a stranou) a návrhy do glosáře.
