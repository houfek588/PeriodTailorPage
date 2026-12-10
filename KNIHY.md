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

## Zdroje

| Kniha | Instituce | Odkaz | Licence |
|---|---|---|---|
| burguen-1618 | Bibliothèque nationale de France (Gallica) | [ark:/12148/bpt6k8549738](https://gallica.bnf.fr/ark:/12148/bpt6k8549738) (V-2980; f = strana PDF − 2) | nekomerční užití s uvedením „Source gallica.bnf.fr / BnF“ |
| garsault-1769 | Bibliothèque nationale de France (Gallica) | [ark:/12148/bpt6k1067622n](https://gallica.bnf.fr/ark:/12148/bpt6k1067622n) (Rés. V-3934 (2); f = strana PDF − 2) | nekomerční užití s uvedením „Source gallica.bnf.fr / BnF“ |
| alcega-1580 | Biblioteca Nacional de España (BNE Digital) | [R/7641](https://bnedigital.bne.es/bd/es/card?id=78a8a5d5-1944-43dc-b1ff-0e614c20b81e) (snímek = ⌊(strana PDF + základ) / 2⌋, viz kniha.yaml) | volné dílo, uvedení zdroje BNE |
