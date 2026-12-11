# Překlad s. 96–111 (lespinasse-1897)

Strany 096–111 (sken 122–137) jsou přeložené, `stav: prelozeno`, `overeno_clovekem: false`. Pole `de` jsem po pruzích porovnal se skenem v plném rozlišení (`raw/skeny-lespinasse/sken-0122…0137.png`), opravil chyby OCR a přečlenil text podle tisku. Každý článek stanov, každá položka soupisu aktů a každý odstavec poznámky pod čarou je samostatný blok. Poznámky pod čarou ve dvou sloupcích jsem seřadil podle tisku (levý sloupec, pak pravý).
`over_strany.py` (i s `--prisne`): 0 chyb, 2 varování. Obě jsou planá: jde o editorovy vynechávky „.....“ uvnitř strany, ne o hranici stran (108 blok 2 „tonduz.....“, 110 blok 5 „..... Et consentent“).

## Obsah

- **s. 96–103, TITUL VIII. VALCHÁŘI SUKNA (pokračování)**
  - Konec smíru tkalců a valchářů z roku 1272.
  - II. 1293: články prévôta Guillauma de Hangest proti placení valchářů zbožím místo peněz. Poznámka pod čarou shrnuje akty z let 1251, 1256 a 1277 o mzdách a pracovní době pacholků.
  - III. 1443, 18. května: stanovy prévôta Ambroise de Lore o 36 článcích. Obsahují bratrstvo u Saint-Paul, najímání pacholků na náměstí před Saint-Gervais, pracovní dobu, hauban a krámy v tržnici Blancs-Manteaux, jakost sukna, zákaz „kotlové černi“ a společné prohlídky s přísežnými tkalci.
  - IV. 1467, 24. června: patentní listina Ludvíka XI., která přidává 5 článků (vymezení vůči česačům, mykačům a lukařům).
- **s. 104–111, TITUL IX. POSTŘIHAČI SUKNA**
  - Erb a úvod editora (s. 104–105).
  - I. 1384, 23. dubna: první stanovy postřihačů „na suchém stole“ o 15 článcích, mimo jiné podrobná pracovní doba nádeníků (čl. 12) a zákaz vkládání destiček (čl. 14).
  - II. 1415: úprava prévôta Tanneguye Duchastela o dozoru nad pracovní dobou.
  - III. 1483: čtyři články o značkách mistrů a o přecházení pacholků.
  - Soupis aktů z let 1467–1495 o mzdách a o přednosti pařížských pacholků.
  - IV. 1531, září: patentní listina Františka I., která prodlužuje učení na tři roky. Pokračuje na s. 112, kterou přeložil jiný agent. Následuje soupis aktů z let 1545–1744.

## Opravy OCR a místa ověřená ve skenu

- 096: „mil cc soixante“ (OCR „ce“). „M IIᶜ LXXVII“ (OCR „M IIe IXXVII“). „varlets“ v poznámce (OCR „vailets/varlels“, ověřeno výřezem). „t. I“ (OCR „t.. I“). Vynechávky „.....“ doplněny podle tisku.
- 097: „conmun“ ponecháno podle tisku. „l'œuvre mielz fete“. „Coll. Lamoignon, t. I, fol. 311“ (OCR „fol. 31 t“).
- 099: „Sᵗ Sacrement“, „auxdiz“ (OCR „auxdîz“).
- 100: „moullez“ (OCR „mouliez“). „rayez d'estrange tresme“ (OCR „l'ayez“).
- 102: „ladite confrarie“ (OCR „contrarie“). „1744, 20 décembre“.
- 103: „24 juin“ (OCR „2 4“). „Coll. Delamare, fr. 21794“ (OCR „3179,4“). „dient“ (OCR „client“). „XXIIIᵉ“.
- 105: „Y 6⁴“ (OCR „Y 64“). „Livre des confréries“ (OCR „confrmes“).
- 107: „varlès“ podle tisku. „xij deniers“. „affin (2)“ (OCR „affina“).
- 108–111: „Y 6¹“, „Y 6³“, „Y 6⁴“, „Y 6⁵“ (OCR „Y 61/63/64/65/6S“), „X¹ᵃ 8633“, „X¹ᵃ 8658“ (OCR „Xla“). 111: „Coll. Lamoignon, t. VI, fol. 237“ (OCR „287“, ověřeno výřezem).
- Rozdělená slova na konci strany jsem podle kniha.yaml doplnil na straně, kde začínají: 096 „foulerie,“ (097 pak začíná „et grant damage“), 104 „Parlement,“ (105 začíná „par divers arrêts“), 110 „tous lesdits“ (111 začíná „varletz et apprentis“).

## Vady skenu a tisku

- **108 (sken 134):** v listině z roku 1415 jsou tužkové čáry a škrty v exempláři („prevosté de Paris….. declairons“, „dudit mestier“). Text je čitelný. Uvedeno v poznámce strany.
- **107 (sken 133):** přes řádky „de l'an pour“ a „lesseront“ vede škrábanec. Text je čitelný.
- **103:** nadpis editora uvádí datum 24. června, text listiny „XXIIIᵉ jour de juing“ (23. června). Poznámka na straně.
- **104:** erb cechu je vyobrazený v sazbě. Výřez neexistuje, proto blok `obrazek` nevznikl (podle ZADANI) a vyobrazení je popsané v poznámce.
- **111:** první odstavec poznámek pod čarou je pokračováním poznámky (1) ze s. 110 (nález z 3. 6. 1495). Není to první blok strany, proto nemá `pokracovani: true`; je to vysvětleno poznámkou [^2].

## Sporná místa

1. **096, pozn. (1):** „le valet devra posséder trois «soudées de robbes»“ → „pacholek musí mít šaty v hodnotě tří sou {soudées de robbes}“. Výklad slova *soudée* jako „hodnota jednoho sou“ je pravděpodobný, ne jistý (viz i 098, čl. 8: „objets pour une valeur de 4 sols“).
2. **097, pozn.:** „aux nouvelles poulies“ → „k novým napínacím rámům {poulies}“. Výklad podle kontextu (rámy s kladkami k napínání sukna).
3. **100, čl. 27:** „en l'hostel d'ancien dudit mestier“. Jde patrně o tiskovou chybu za „d'aucun“; přeloženo „v domě některého“ a doplněno poznámkou.
4. **100, čl. 26:** „sinon qu'il y ait entre bas ou difference au travers du drap“ → „ledaže je napříč suknem předěl {entre bas} nebo rozdíl“. Význam slova *entre bas* není jistý.
5. **101, čl. 29:** „testins, bourres grateuses, pesnes ne seurtontures“ → odpadová vlna, vyčesaná chlupatina, zbytky osnovy, postřižky. Výklady jsou přibližné, viz poznámka.
6. **101, čl. 32:** „teinture de moulée, que on appelle noir de chaudière“ → „barvivo z brusičského kalu {moulée} … kotlová čerň“. „livres de tanné“ → „liber tříslové barvy“. Jde o váhové libry, ne peníze.
7. **107, čl. 12:** „entrer en euvre à douze heures de nuyt“ → „ve dvanáct hodin v noci“, tedy o půlnoci, doslovně. Editor to v úvodu shrnuje jako „od rozbřesku“. Poznámka na straně.
8. **110, 1490:** „seront tenus de besongner, si bon ne leur semble, outre l'heure ordonnée“ → „nejsou povinni pracovat nad stanovenou hodinu, ledaže by sami chtěli“. Přeloženo podle smyslu a podle editorova úvodu na s. 105 („heures supplémentaires facultatives“). Doslovné znění je zmatené.
9. **110, čl. 2:** „varlet mal saint ou renommé“ → „pacholek nemocný nebo pochybné pověsti“. Poznámka na straně.
10. **104, erb:** „trois chardons, de gueules“ → „třemi červenými bodláky {chardons}“. Heraldicky je to bodlák, věcně soukenická štětka (vysvětleno v poznámce).
11. **Konvence:** editorovy vynechávky „.....“ jsou v `cs` jako „…“, stejně jako na většině už přeložených stran. Na s. 112 (jiný agent) je v `cs` „.....“; navrhuji sjednotit.

## Návrhy do glosáře (vrstva fr nebo kniha)

| id | cs | fr tvary | kategorie | pozn. |
|---|---|---|---|---|
| valchar | valchář | foulon, foulons, folons, foulonnier | řemeslo | v kniha.yaml je, v glosáři chybí |
| postrihac | postřihač (sukna) | tondeur, tondeurs, retondeur | řemeslo | „tondeurs de draps à table sèche“ = postřihači na suchém stole |
| valchovani | valchování | foulerie, foullerie, foulage | řemeslo/úkon | |
| uprava-sukna | úprava (sukna) | apprêt, pareure, parer, appareiller | úkon | apretace po valchování |
| stetka | soukenická štětka | chardon, chardons à foulon | nástroj | k počesání a urovnání vlasu; v heraldice bodlák |
| mykadlo | mykadlo | carde, cardes (de fer) | nástroj | železná mykadla k úpravě sukna zakázána |
| napinaci-ram | napínací rám | poulie, poulye | zařízení | rám s kladkami na napínání sukna |
| nuzky-postrihacske | postřihačské nůžky | forces | nástroj | velké pérové nůžky |
| dilna | dílna | ouvrouer, ovrouer | místo | |
| lisar | lisař (sukna) | presseur | řemeslo | |
| lukar | lukař | arçonneur | řemeslo | načechrávání vlny lučcem |
| etamin | etamín | estametz | látka | v glosáři je „étamine“, doplnit dobový tvar |
| karzaj | karzaj | crezez | látka | anglický kersey |
| kadis | kadis | cadits, cadis | látka | |
| kordelat | kordelát | cordillatz, cordelat | látka | |
| okraj-latky | okraj látky | lisière, lisiere | (existuje) | ok |
| hauban | hauban | hauban | poplatek | roční poplatek králi, osvobození od cel |
| tonlieu | tržní clo | tonlieu | poplatek | |
| nocni-straz | noční stráž | guet | instituce | v kniha.yaml je |
| soudni-sluha-s-holi | soudní sluha s holí | sergent à verge | úřad | |

## Osoby a místa pro rejstřík

- **Osoby:** Regnaut Barbou; Guillaume de Hangest; Eudes Le Roux; Hervé d'Ierres; Gaultier le Maistre; Guernes de Verberie; Eudes Popin; Guy Dumex; královna Blanka (Blanka Kastilská); Hugues Aubriot; Ambroise de Lore; Audouin (Audouyn) Chauveron; Tanneguy du Chastel (Duchastel); Jaques d'Estouteville; Ludvík XI.; Karel VI.; Karel VIII.; František I.; Jindřich III.; Ludvík XIV.; Étienne Boileau; G.-B. Depping; Jacques Savary des Bruslons; La Curne de Sainte-Palaye; d'Hozier; Lamoignon, Delamare (sbírky).
- **Místa:** Paříž – Châtelet, kostel Saint-Paul (bratrstvo valchářů), náměstí valchářů před Saint-Gervais, tržnice Blancs-Manteaux, Louvre, kostel augustiniánů, Saint-Hippolyte na předměstí Saint-Marcel; Chartres; Anglie, Carcassonne, Perpignan, Milán, Benátky (sukna).
