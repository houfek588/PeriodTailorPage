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

## Zdroje

| Kniha | Instituce | Odkaz | Licence |
|---|---|---|---|
| burguen-1618 | Bibliothèque nationale de France (Gallica) | [ark:/12148/bpt6k8549738](https://gallica.bnf.fr/ark:/12148/bpt6k8549738) (V-2980; f = strana PDF − 2) | nekomerční užití s uvedením „Source gallica.bnf.fr / BnF“ |
