# Překlad s. 416–431 (Lespinasse 1897, sv. III)

Strany 416–431 (skeny 442–457) jsou přeložené, mají `stav: prelozeno` a `overeno_clovekem: false`. Pole `de` jsem opravil a znovu rozčlenil podle skenu v plném rozlišení (`raw/skeny-lespinasse/sken-0442…0457.png`, čteno po pětinách strany).
`over_strany.py` (i s `--prisne`): 0 chyb, 5 varování. Všechna varování hlásí „...“ na hranici (s. 418, 419, 425, 429, 430). Jde o vynechávky editora „.....“ uvnitř textu listin („Roy de France..... Donné“), stejně jako na už přeložené s. 112. Nejde tedy o přechod odstavce mezi stranami.

## Obsah
- **s. 416–418 (titul XXVIII, měšťáci – listina V, 1572):** závěr stanov měšťáků z 18. 7. 1572, čl. 18–25. Jde o sokolnické a lovecké brašny, kožené kolety, kýlní pásy, vaky, závěsné brašny a pouzdra na čepice, pistole, přilby, zbraně a visací zámky. Poslední článek je výhradní právo měšťáků tyto výrobky zdobit. Následuje datum listiny a obsah čl. 26–27 v poznámce pod čarou.
- **s. 418–420 (listina VI, prosinec 1659):** stanovy měšťáků o 49 článcích s patentní listinou Ludvíka XIV. Edice otiskuje jen začátek a konec listiny. Obsah čl. 1–49 je v poznámce (3), za ním soupis aktů 1664–1750 (nálezy parlamentu a Státní rady, kožené kalhoty, vlasové sáčky, připojené úřady) a rozdíly ve stanovách z roku 1750.
- **s. 421–424 (titul XXIX, vetešníci – úvod editora):** erb, dějiny vetešnictví jako léna velkého komořího a haubanéři. Dále Boileauovy stanovy, dohoda z roku 1441, listina Ludvíka XI. (1467), měsíční prohlídky (1531), stanovy z let 1544 a 1664, připojení úřadů (1705, 1706), reorganizace roku 1776 a krejčí-vetešníci (1784). Na s. 424 je jeton cechu.
- **s. 424–428 (listina I, 29. 7. 1441):** dohoda vévody Bourbonského, velkého komořího, s vetešníky (14 článků: volba přísežných, přijímání do řemesla, haubanéři, učni, pacholci). Pod čarou je soupis aktů 1279–1439 včetně vyhlášky z roku 1389 o lavicích podomních vetešníků a soupis 1441–1450.
- **s. 429 (listina II, 24. 6. 1467):** Ludvík XI. připojuje 3 články: prodej ve středu, pátek a sobotu, poplatek 8 liber místo hostiny a osvobození od noční stráže. Pod čarou jsou akty 1474–1531.
- **s. 430–431 (listina III, červen 1544, a začátek listiny IV, září 1664):** František I. potvrzuje stanovy (čl. 4 vytištěn celý, čl. 1–3 a 5–21 v obsahu pod čarou). Soupis aktů 1547–1612 vede až po začátek stanov z roku 1664 (čl. 15 přechází na s. 432).

## Opravy OCR a členění ověřené ve skenu
- **Čísla:** s. 423 „39,000 livres“ (OCR 33,000); s. 424 „Paulus Dumesnil, 1751“ (OCR 1761), „Coll. Delamare, ms. fr. 21795“ (OCR 21796); s. 431 „Arch. nat., Y 6⁵, fol. 143“ (OCR „Y 65“); s. 430 „fol. 802“ (OCR „8oa“); s. 419 „fol. 926“ (OCR 936); s. 428 „Table de Dupré, 1880¹⁰“ (horní index podle tisku).
- **Doplněné vynechávky editora „.....“**, které OCR vynechalo: s. 418, 419, 425 (vyhláška 1389), 429 a 430.
- **Přeházené dvousloupcové poznámky pod čarou** jsem seřadil podle tisku: nejdřív levý sloupec, pak pravý. Úplně zkomolené byly pasáže na s. 421 („direcLtee,srsetmatpultasçdaentRleosiljeuarué(s3)“), na s. 423 („Les en somme fripiers inscriventtous presque tout…“), na s. 424 a 431 (soupisy aktů). Obsahy článků a akty v poznámkách jsou samostatné odstavce, jak je v tisku.
- **Odstraněné živé záhlaví a archové signatury:** živé záhlaví „BOURSIERS, TASSETIERS, CULOTTIERS“ (s. 417) a signatury „III. 53“, „53.“ a „54“ (s. 417, 419, 427).
- **Dělená slova** jsem podle kniha.yaml nechal na straně, kde začínají: „marchandises“ (421/422), „miroitiers“ (423/424) a „d'autruy“ (427/428).
- **Začátky stran:** první blok s. 417 nově `pokracovani: true`. Pokračující poznámky pod čarou (s. 419, 420, 425, 431) jsou samostatné bloky bez příznaku, protože nejsou prvním blokem strany.
- **Tisková chyba** „Un série d'arrêts“ (s. 423) zůstala v originálu beze změny.

## Sporná místa
1. **Kolize terminologie – „boursier“:** kniha.yaml (TERMINOLOGIE) uvádí *boursier = měšťák*, sdílený glosář (`fr.yaml`, heslo `vackar`) *vačkář*. Podle pořadí platnosti (kniha.yaml má přednost před glosářem, PROFIL § začátek) a podle nadpisu titulu XXVIII („MĚŠŤÁCI, TAŠNÁŘI, KALHOTÁŘI“) jsem použil **měšťák**. Validátor to nehlásí, protože „měšťák“ není zakázaná varianta. **Návrh:** sjednotit glosář s kniha.yaml (přidat výjimku do `knihy/lespinasse-1897/glosar.yaml` nebo změnit `cs`). Obdobně *pourpointier*: kniha.yaml má „kabátcář“, glosář „kabátečník“; použil jsem **kabátcář**.
2. **s. 416, čl. 18 – „gostaizées“:** slovo jinde nedoložené. Přeloženo přibližně jako „zdobeny“, poznámka [^1] navrhuje čtení *gauffrées* nebo *estoffées*.
3. **s. 416, čl. 19 – „assaveures“:** nejasné, přeloženo jako „natržení“ (poznámka [^3]). „Collets“ jsem přeložil jako **kolety** (kožené kazajky), ne jako „límec“, přestože glosář má *límec ← collet*. Ze souvislosti jde o kožený oděv („colletz à usaige d'homme … saincture et gorgerain“).
4. **s. 417, čl. 22 – „gardestouches“, „bources à pignes“:** smysl nejistý. Přeloženo jako „pouzdra na zápalný prach“ a „měšce na hřebeny“, s poznámkami.
5. **s. 425 – úvodní věta dohody z roku 1441** („… appartenir à Mgr de Bourbon lesdites parties, en la manière qui s'ensuit“) je v tisku syntakticky porušená. Doplnil jsem ji v hranatých závorkách a dal k ní poznámku.
6. **s. 428, čl. 11** („ne souffrera partir aucuns de ses enffans … et seront tenus aller avec autres frepiers …“): nejasná syntax. *Partir* = mít podíl. Přeloženo jako zákaz společného obchodu dětí a čeledi s jinými vetešníky, s poznámkou s odkazem na editorovo shrnutí (s. 422).
7. **s. 419 – „d'après Recueil de 1733“** u aktu z roku 1664, ačkoli jinde je „Recueil de 1713“. Ve skenu je zřetelně 1733, ponecháno.
8. **s. 424 – jeton:** v tisku je vyobrazen jeton cechu vetešníků (líc a rub), výřez v `obrazky/` neexistuje, proto je jen popsán v poznámce strany. Konec opisu rubu je nejistý („CLEMENTIA · AMOR · F…MEN“), stejně jako poslední číslice letopočtu v exergu (176[3?]). Doporučuji výřez a ruční ověření.
9. **s. 421 – erb:** popsán v poznámce. Blason „D'azur, chappé d'or …“ je přeložen jako „V modrém štítě zlatý plášť …“; pláštění (chappé) ověřeno podle vyobrazení: modrý klín uprostřed, zlaté boky.

## Vady skenu
Žádné: strany navazují, nic nechybí a nic není zdvojené. Na s. 421 a 424 jsou vyobrazení (erb, jeton) bez samostatných souborů.

## Návrhy do glosáře (vrstva knihy nebo fr)
| id | cs | fr tvary | kategorie | pozn |
|---|---|---|---|---|
| mestak (výjimka knihy) | měšťák | boursier, boursiers | remeslo | výrobce měšců, brašen, kožených kalhot; viz kolize s heslem `vackar` |
| vetesnik | vetešník | fripier, fripiers, frepier, freppier | remeslo | obchodník s obnošenými oděvy a vetešnickým zbožím |
| vetesnictvi | vetešnictví (veteš) | friperie, freperie, frepperie | remeslo | obchod s obnošeným zbožím; též zboží samo |
| haubaner | haubanér | haubanier, haubannier, haultbannier | remeslo | řemeslník, který si koupil královský hauban (roční dávka, výsady) |
| hauban | hauban | hauban, haultban, hautban, haut ban | pravo | královská dávka a výsada |
| velky-komori | velký komoří | grand chambrier, chamberier | urad | držitel léna vetešníků do 16. stol. |
| komornictvo | komornictvo | chambrerie, chambererie | urad | úřad a pravomoc komořího |
| kolet | kolet | collet, colletz (kožený) | odev | kožená kazajka bez rukávů; odlišit od `limec` |
| kylni-pas | kýlní pás | brayer, brahier | predmet | bandáž proti kýle (vyráběli ji měšťáci) |
| brasna | brašna | gibecière | predmet | lovecká a sokolnická brašna |
| podomni-obchodnik | podomní obchodník / podomní vetešník | colporteur, fripier-colporteur | remeslo | |
| stankar | stánkař | estallier | remeslo | vetešník se stálým stánkem |
| korouhev | korouhev | bannière | pravo | cechovní jednotka měšťanské milice |
| nocni-straz | noční stráž | guet | pravo | |
| hrivna | hřivna (stříbra) | marc d'argent | mince | |
| kalhotar | kalhotář | culottier | remeslo | už v glosáři; pro úplnost tvary „culottiers“ |

## Osoby a místa pro rejstřík
- **Osoby:** Étienne Boileau; Karel, vévoda orleánský (velký komoří 1544); vévoda Bourbonský, hrabě z Clermontu (komoří 1441); hrabě z Eu; Audoin Chauveron (prévôt); Georges Villain; panovníci Filip VI., Karel VII., Karel IX., Ludvík XI., František I., Jindřich II., František II., Jindřich IV., Ludvík XIII., Ludvík XIV., Ludvík XV.
- **Svatí patroni:** sv. Brieuc, Panna Maria od Pramene (Notre-Dame de la Fontaine), sv. Šebestián, sv. Roch.
- **Autoři pramenů:** D'Hozier, Félibien, Lebeuf, Cocheris, Delamare, Lamoignon, Dupré, Grou, Paulus Dumesnil, Valade.
- **Místa (Paříž):** halle de la friperie, cimetière des Innocents / Saints-Innocents, Saint-Eustache, Saint-Magloire, Sainte-Opportune, ulice Saint-Denis, de la Heaumerie, des Lombards, de la Vieille-Monnaie, de la Charronnerie, marché du Temple, Châtelet.
- **Místa (mimo Paříž):** Toulouse (1659), Chartres (1467), Villefranche (1441).
