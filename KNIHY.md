# Knihy edice

Katalog knih v `knihy/` se zvláštnostmi jednotlivých vydání a skenů a seznam zdrojů originálů s licencemi.
Obecnou strukturu projektu popisuje [README.md](README.md), postup přidání knihy [PRIDANI_KNIHY.md](PRIDANI_KNIHY.md).
Údaje o knize a skenu jsou závazně v `knihy/<kniha>/kniha.yaml` – při přidání knihy doplň i tento přehled.

## Katalog

- `burguen-1618` (Francisco de la Rocha Burguen, Geometria, y traça perteneciente al oficio de sastres, Valencie 1618 –
  **španělsky**, `jazyk: es`; zmenšené skeny uložené u edice jako `obrazky/sken-NNNN.jpg` = strana PDF; v Gallice snímek f = strana PDF − 2).
  Předsádka [27] listů bez foliace (id `titul`, `p02r` … `p27v` = list [N] r/v od titulu), převodní tabulky látek
  (Tratados de la reduccion, p13v–p26r), rejstřík střihů (Tabla, p25r–p27v); 236 listů se střihy tištěných po jedné
  straně (id `001`–`236` průběžně, `list` = foliace z tisku, která má chyby), skládané tabule mistrovské zkoušky
  (`tab-01` … `tab-11`; detailní snímky téže tabule v PDF jsou vynechány). Výřezy vyobrazení `str_NNN_obr_K_*.jpg`
  (NNN = strana PDF) pochází z pracovní transkripce. Import: `nastroje/archiv/import_burguen.py`.
- `garsault-1769` (François-Alexandre-Pierre de Garsault, Art du tailleur, Paříž 1769 – **francouzsky**, `jazyk: fr`;
  zmenšené skeny `obrazky/sken-NNNN.jpg` = strana PDF; v Gallice snímek f = strana PDF − 2). Titulní list (`titul`),
  60 stran textu (`001`–`060` = strana tisku; s. 1 bez vytištěného čísla), obsah (`obsah`) a 16 mědirytinových tabulí
  (`tab-01` … `tab-16`; v exempláři je tabule 16 svázána před tabulí 15). Celé tabule jako `obrazky/tabule-NN.jpg`.
  Import: `nastroje/archiv/import_garsault.py`.
- `alcega-1580` (Juan de Alcega, Libro de geometria, practica y traça, Madrid 1580 – **španělsky**, `jazyk: es`;
  exemplář BNE R/7641 bez titulu a předsádky; PDF z World Digital Library, stránky leží na boku – zmenšené skeny
  `obrazky/sken-NNNN.jpg` = strana PDF jsou otočené do čtecí polohy). Id stran `001`–`190` = strana PDF, `list` =
  foliace z tisku (dopočtená v hranatých závorkách, chyby tisku ponechány). Výklad vary (s. 1–3), 22 kapitol převodu
  látek (s. 4–33, převodní věty jako `seznam`), výklad šifer (s. 36), 135 střihů (s. 37–172, výřezy plánů
  `obrazky/traca-NNN.jpg` z pracovní dvojjazyčné sazby), tabulky spotřeby (s. 173–190, bloky `tabulka`). BNE Digital
  snímá dvojstrany: `sken.stran_na_snimek: 2` + `id_skoky`. Import: `nastroje/archiv/import_alcega.py`.
- `lespinasse-1897` (René de Lespinasse, Les métiers et corporations de la ville de Paris, sv. III, Paříž 1897 –
  **francouzsky**, `jazyk: fr`; edice listin 1270–1789 s úvody editora). Jen vybrané tituly: I–XIX (textil a oděv,
  s. 1–302), XXVI–XXIX (kožešníci, řemenáři, vačkáři a kalhotáři, vetešníci, s. 367–436), XLII (rukavičkáři,
  s. 605–615). Id stran `001`–`615` = strana tisku, `titul`; `sken` = strana PDF (= strana tisku + 26), v Gallice
  snímek f = strana PDF − 2. Originál z OCR Gallica opravený podle skenu, náhledy `obrazky/sken-NNNN.png` (800 px,
  4 odstíny šedi). Import: `nastroje/archiv/import_lespinasse.py`.
- `lespinasse-1892` (René de Lespinasse, Les métiers et corporations de la ville de Paris, sv. II, Paříž 1892 –
  fr; výběr textilních a příbuzných řemesel: tituly III tahači zlata, VIII prýmkaři a knoflíkáři, IX vyšívači a výrobci
  kasulí, XII kramáři (merciers), XIII tkalci zlatohlavu a hedvábných látek, XXVIII jehláři a tkaničkáři, XXIX
  špendlíkáři, XXXVIII čalouníci; 196 stran tisku + tabule erbů `232a`). Originál z OCR Gallica opravený podle skenu
  (agenti prekladatel), strana tisku = PDF − 12 (od s. 233 − 14, od s. 467 − 16 kvůli tabulím). Náhledy
  `obrazky/sken-NNNN.png` (800 px, 4 odstíny šedi). Import: `nastroje/archiv/import_lespinasse2.py`.
- `secousse-1750` (Ordonnances des rois de France de la troisième race, sv. VIII, vyd. D.-F. Secousse, Paříž 1750 –
  **francouzsky**, `jazyk: fr`; listiny Karla VI. 1395–1403). Jen 11 listin pro textilní a oděvní řemesla (Rouen,
  Paříž, Troyes, Provins, Abbeville, Lormoye, 1397–1403) na s. 141–145, 297–302, 332–343, 384–389, 507–509, 513–514,
  548–553, 606–611; na krajních stranách se text jiných listin vynechává. Id stran = strana tisku, `titul`; `sken` =
  strana PDF (= strana tisku + 25), v Gallice snímek f = strana PDF − 2. PDF nemá textovou vrstvu: originál přepsán ze
  skenu (pomocné OCR Tesseract v `zdroje/ocr/`), marginální glosy editora jako odstavce s horním indexem, poznámky pod
  sazbou „NOTE(S)“. Náhledy `obrazky/sken-NNNN.png` (1100 px, 4 odstíny šedi). Import: `nastroje/archiv/import_secousse.py`.
- `secousse-1755` (Ordonnances des rois de France de la troisième race, sv. IX, vyd. D.-F. Secousse, Paříž 1755 –
  **francouzsky**, `jazyk: fr`; listiny Karla VI. 1404–1411, pokračování `secousse-1750`). 15 listin pro textilní
  a oděvní řemesla a jircháře (Meaux, Pontoise, Paříž, Évreux, Auxerre, Amiens, Louviers, Saint-Omer) na s. 23–25,
  34–35, 90–92, 167–174, 210–214, 269–275, 300–301, 303–309, 353, 437–439, 442–443, 536–537, 603–605. Id stran =
  strana tisku, `titul`; `sken` = strana PDF (= strana tisku + 35), v Gallice snímek f = strana PDF − 2 (neověřeno).
  Postup a formát jako u `secousse-1750` (přepis ze skenu, pomocné OCR Tesseract). Import: `nastroje/archiv/import_secousse9.py`.
- `thierry-1853` (Augustin Thierry, Recueil des monuments inédits de l'histoire du Tiers État, 1re série, Région du
  Nord, t. II, Paříž 1853 – **francouzsky**, `jazyk: fr`; listiny města Amiens 1400–1578 s úvodními komentáři editora).
  30 kusů pro textilní a oděvní řemesla (soukeníci, sajetáři, tkalci, postřihači, úpravci, krejčí, kabátcáři,
  nohavičkáři, čepičáři, kloboučníci, tapiséři a tkalci vysokého stavu) na s. 26–30, 49–54, 58–59, 91–92, 110–112,
  150–151, 178–183, 193–197, 216–218, 245–248, 278–282, 376–384, 440–445, 453–457, 459–463, 472–480, 488–493, 540–550,
  559–561, 595–598, 708–711, 782–792, 804–806, 809–815, 903–908; na krajních stranách se text jiných kusů vynechává.
  Id stran = strana tisku, `titul`; `sken` = strana PDF (= strana tisku + 84), v Gallice snímek f = strana PDF − 2
  (neověřeno). Originál přepsán ze skenu s pomocí textové vrstvy Gallica (`zdroje/ocr/`, často promíchané řádky);
  poznámky pod čarou jako odstavce s horním indexem. Náhledy oříznuté na zrcadlo sazby (1100 px, 4 odstíny šedi).
  Import: `nastroje/archiv/import_thierry2.py`.
- `thierry-1870` (Augustin Thierry, ed. F. Bourquelot a Ch. Louandre, Recueil des monuments inédits de l'histoire du
  Tiers État, 1re série, Région du Nord, t. IV, Paříž 1870 – **francouzsky**, `jazyk: fr`; Abbeville a Dolní Pikardie,
  pokračování `thierry-1853`). Listiny pro textilní a oděvní řemesla 13.–18. století (soukenictví, kolovrat, barvíři,
  nohavičkáři, čepičáři, krejčí a kabátcáři kolem 1480, kloboučníci, kožešníci, soukeníci-nohavičkáři, vyšívači
  a tapiséři, sajetáři 1518, krejčí oděvů 1644, manufaktura Van Robais, rozpočet tkalce 1764, soukeníci v Doullens
  a Rue) na s. 29, 52–53, 66–67, 69–72, 130–133, 233–237, 243, 249–254, 311–314, 320–325, 332–334, 341–347, 359–366,
  504–512, 524–525, 624–625, 668; na krajních stranách se text jiných kusů vynechává. Id stran = strana tisku, `titul`;
  `sken` = strana PDF (= strana tisku + 15), v Gallice snímek f = strana PDF − 2 (neověřeno). PDF nemá textovou
  vrstvu: originál přepsán ze skenu, pomocné OCR Tesseract (bez diakritiky) v `zdroje/ocr/`. Náhledy oříznuté na
  zrcadlo sazby (1100 px, 4 odstíny šedi). Import: `nastroje/archiv/import_thierry4.py`.
- `pastoret-1811` (Ordonnances des rois de France de la troisième race, sv. XV, vyd. C.-E. de Pastoret, Paříž 1811 –
  **francouzsky**, `jazyk: fr`, stanovy z Bordeaux gaskonsky; listiny Ludvíka XI. 1461–1463, navazuje na
  `secousse-1750` a `secousse-1755`). Pět listin pro krejčí a soukeníky: soukeníci v Montivilliers (1461), krejčí
  a kabátcáři v La Rochelle (1461) a Poitiers (1462), šiči (cordureys) v Bordeaux (1462) a články o bratrstvu
  rouenských soukeníků (1462) na s. 30–33, 60–64, 402–405, 474–478, 544–547. Id stran = strana tisku, `titul`; `sken` =
  strana PDF (= strana tisku + 85), v Gallice snímek f = strana PDF − 2 (neověřeno). PDF nemá textovou vrstvu:
  originál přepsán ze skenu, pomocné OCR Tesseract (bez diakritiky) v `zdroje/ocr/`. Náhledy oříznuté na zrcadlo
  sazby. Import: `nastroje/archiv/import_pastoret.py`.
- `loesch-1907` (H. von Loesch, Die Kölner Zunfturkunden nebst anderen Kölner Gewerbeurkunden bis zum Jahre 1500,
  sv. II – Spezieller Teil, Bonn 1907 – **německy**, `jazyk: de`; listiny v kolínské středohornoněmčině a latině
  1230–1500, záhlaví a poznámky editora). Oddíly textilních a oděvních řemesel: tkalci přikrývek, barvíři, výrobkyně
  příze, kupci se suknem, přadleny zlaté nitě, kloboučníci, kožešníci, tkalci plátna a obchodníci s plátnem, tkalci
  cíchovin, barchetu a závojů, krejčí, přadleny hedvábí a hedvábnice, tkalci tirety, postřihači, obchodníci
  s borytem, vyšívači erbů, tkalci vlny (soukeníci) a dodatky k nim (s. 98–102, 104–109, 152–210, 261–262, 288–293, 307–314, 322–332, 355–376,
  385–394, 418–435, 456–471, 478–528, 572–573, 576–586; krajní strany jen
  s vybranými oddíly). Id stran = strana tisku,
  `titul`; `sken` = strana PDF (= strana tisku + 7), v prohlížeči Internet Archive snímek n = strana PDF − 1
  (ověřeno). PDF má textovou vrstvu (OCR Google) v `zdroje/ocr/`; originál přepsán ze skenu. Náhledy oříznuté na
  sazbu. Import: `nastroje/archiv/import_loesch.py`.
- `bar-1898` (M. Bär, Urkunden und Akten zur Geschichte der Verfassung und Verwaltung der Stadt Koblenz bis zum Jahre
  1500, Bonn 1898, Publikationen der Gesellschaft für Rheinische Geschichtskunde XVII; Internet Archive
  urkundenundakte00brgoog): oddíl VIII „Einige Quellen aus dem Bereiche des Handwerks“ (s. 225–241) – úvod editora,
  ceny chleba 1405, nařízení rady o mzdách 1416 (mzdy krejčích a kožešníka), řád tkalců vlny 1432, mistrovská zkouška
  krejčích 1454, manželský původ u krejčích 1459, řád kloboučníků 1471; na s. 241 jen konec řádu kloboučníků. Id stran
  = strana tisku, `titul`; `sken` = strana PDF (= strana tisku + 26), v prohlížeči Internet Archive snímek n = strana
  PDF − 1 (ověřeno). PDF bez textové vrstvy → pomocné OCR Tesseract v `zdroje/ocr/`; originál přepsán ze skenu.
  Import: `nastroje/archiv/import_bar.py`.

## Zdroje

| Kniha | Instituce | Odkaz | Licence |
|---|---|---|---|
| burguen-1618 | Bibliothèque nationale de France (Gallica) | [ark:/12148/bpt6k8549738](https://gallica.bnf.fr/ark:/12148/bpt6k8549738) (V-2980; f = strana PDF − 2) | nekomerční užití s uvedením „Source gallica.bnf.fr / BnF“ |
| garsault-1769 | Bibliothèque nationale de France (Gallica) | [ark:/12148/bpt6k1067622n](https://gallica.bnf.fr/ark:/12148/bpt6k1067622n) (Rés. V-3934 (2); f = strana PDF − 2) | nekomerční užití s uvedením „Source gallica.bnf.fr / BnF“ |
| alcega-1580 | Biblioteca Nacional de España (BNE Digital) | [R/7641](https://bnedigital.bne.es/bd/es/card?id=78a8a5d5-1944-43dc-b1ff-0e614c20b81e) (snímek = ⌊(strana PDF + základ) / 2⌋, viz kniha.yaml) | volné dílo, uvedení zdroje BNE |
| lespinasse-1897 | Bibliothèque historique de la Ville de Paris (Gallica) | [ark:/12148/bpt6k5541512j](https://gallica.bnf.fr/ark:/12148/bpt6k5541512j) (f = strana PDF − 2) | nekomerční užití s uvedením „Source gallica.bnf.fr / Ville de Paris / Bibliothèque historique“ |
| lespinasse-1892 | Bibliothèque historique de la Ville de Paris (Gallica) | [ark:/12148/bpt6k55440899](https://gallica.bnf.fr/ark:/12148/bpt6k55440899) (f = strana PDF − 2) | nekomerční užití s uvedením „Source gallica.bnf.fr / Ville de Paris / Bibliothèque historique“ |
| secousse-1750 | Bibliothèque nationale de France (Gallica) | [ark:/12148/bpt6k1189716](https://gallica.bnf.fr/ark:/12148/bpt6k1189716) (f = strana PDF − 2) | nekomerční užití s uvedením „Source gallica.bnf.fr / BnF“ |
| secousse-1755 | Bibliothèque nationale de France (Gallica) | [ark:/12148/bpt6k1189763](https://gallica.bnf.fr/ark:/12148/bpt6k1189763) (f = strana PDF − 2) | nekomerční užití s uvedením „Source gallica.bnf.fr / BnF“ |
| thierry-1853 | Bibliothèque nationale de France (Gallica) | [ark:/12148/bpt6k2515d](https://gallica.bnf.fr/ark:/12148/bpt6k2515d) (f = strana PDF − 2) | nekomerční užití s uvedením „Source gallica.bnf.fr / BnF“ |
| thierry-1870 | Bibliothèque nationale de France (Gallica) | [ark:/12148/bpt6k315784](https://gallica.bnf.fr/ark:/12148/bpt6k315784) (f = strana PDF − 2) | nekomerční užití s uvedením „Source gallica.bnf.fr / BnF“ |
| pastoret-1811 | Bibliothèque nationale de France (Gallica) | [ark:/12148/bpt6k1086868](https://gallica.bnf.fr/ark:/12148/bpt6k1086868) (f = strana PDF − 2) | nekomerční užití s uvedením „Source gallica.bnf.fr / BnF“ |
| loesch-1907 | Internet Archive (digitalizace Google Books) | [bub_gb_qXRKAAAAYAAJ](https://archive.org/details/bub_gb_qXRKAAAAYAAJ) (snímek n = strana PDF − 1) | volné dílo (editor † 1947) |
| bar-1898 | Internet Archive (digitalizace Google Books) | [urkundenundakte00brgoog](https://archive.org/details/urkundenundakte00brgoog) (snímek n = strana PDF − 1) | volné dílo (editor † 1928) |
