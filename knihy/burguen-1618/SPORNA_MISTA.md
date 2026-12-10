# Sporná místa – Burguen, Geometria y traça (1618)

Souhrn z revize 2026-12-10 (11 dávek agenta `kontrola-prekladu`; podrobné zprávy v `zdroje/kontrola/`). Rozhoduje autor
projektu. Všechny strany mají `stav: zkontrolovano`, žádná `overeno_clovekem`.

## A. Rozhodnutí pro celou knihu

1. **Český název knihy** (`kniha.yaml` → `nazev`): navrženo „Geometrie a střih náležející k řemeslu krejčovskému“.
2. **jubón = „kabátec“** (glosář). Pro reenactment je běžné „dublet“ – změnit celoknižně? (glosář `kabatec`, ~všechny střihové listy).
3. **raxa = „raš“** (dříve v překladu „raže“; „raže“ není český název tkaniny). Sjednoceno v celé knize.
4. **cuello = „límec“** (dříve „stojáček“, ~140×), *sobrecuello* = „svrchní límec“. Sjednoceno.
5. **Oslovení Andrése Roiga** *V. S. Illustrissima* = „Vaše Jasnost“ – pro místokancléře možná příliš vysoké („Vaše Osvícenost“?). `titul`, p05r.
6. **Ornament v nadpisech střihů**: tisk má všude tentýž ornament (dva malé křížky nad sebou); přepis ho sjednoceně
   zapisuje jedním znakem ✠ (dříve nahodile ✠ / ✠✠). Ověřeno na skenech fol. 34, 78, 118, 167, 196.
7. **Měřítko pod plány**: pruhy s písmeny (C, B, A; jinde čteno „c – u – a“) jsou podle fol. 23 tři vyobrazené vary
   (kastilská, valencijská, aragonská), ne označení střihů. Které písmeno patří které varě, text neříká.
8. **Úvodní formule popisů střihů** se mezi dávkami liší slovy („Pro vystřižení…“, „Ke střihu…“, „Chceme-li ustřihnout…“);
   obsah je stejný. Sjednotit hromadně? (stylistika, ne věcná chyba)
9. **halda**: glosář „šos“; u obřadních a řeholních oděvů přeloženo „vlečka“, u ženských šatů „sukně“ (podle souvislosti).
   *cuera* u ženských šatů = „živůtek“ (glosář: kazajka). *socama* i *recuchillo* = „podklín“ (rozliší `{…}`).
10. **Jurados** = „přísežní“, *Veyntiquatros* = „radní“, *veedor* = „ohledač“, *examinador* = „zkoušející“.

## B. Tiskové chyby (ponechány v textu, vysvětleny poznámkou)

- **Foliace**: fol. 86 (import měl „286“, „2“ je obtisk) opraveno; skoky foliace id 099–113 jsou chyby tisku
  (listy id 101–104 nejspíš vloženy dodatečně, čísla 109–112 v tisku chybí; id 104 čteno „100“ – poslední číslice
  otištěná jen napůl).
- **Šifry nesedí s textem**: fol. 118 (Vbbt. 7⅓ × text 6⅔), 129 (qV. 4¾ × 5¼), 130, 149 (12⅚ × 11⅚), 169, 196, 212;
  tabule tab-02, tab-03; dalších ~15 šifer na fol. 220–235 (zpráva 215-tab11).
- **Převodní tabulky**: aritmetika odhalila chyby tisku na p13r, p13v, p14r, p15v, p17v, p18v, p24r, p24v.
- fol. 19: Valencie „seys baras menos quarta“ (patrně 6¾); fol. 126: přepočty nesedí s 8⅙ vary.

## C. Nejistá čtení a překlady k ověření

- **tab-06** (sken 309): okraj tabule je v digitalizaci uříznutý; text složen z detailních snímků a prosvítání,
  zbytek `[nečitelné]` – ověřit na jiném exempláři (BNE R/1675).
- *seualos* (fol. 10, 14), *galente* (182–183), *Galdres* (138), *capilla Iudia* (45), *galerilla* (169–170),
  *pellico* (128), *trençado* (193), *acalados del passaman* (188), *raspar* (p07r), *de platica* (p07v).
- „Vizcayno“ na p06r = Juan de Alcega (pravděpodobné, v textu neuvedeno).
- fol. 136 nadpis „R Opa“ = *Ropa* s iniciálou; rejstřík ho řadí pod O.
- Rejstřík (p26r) odkazuje *Manto … de san Iuan* na fol. 128, plášť je na fol. 127.
- tab-10 / tab-11: kustoda ukazuje, že v tisku stála tab-11 před tab-10 (pořadí podle snímků ponecháno).

## D. Glosář

Doplněn o shodné návrhy dávek (119 hesel). Zbývá 163 výskytů `{…}` bez hesla (dlouhý chvost jednotlivých termínů):
`python -I nastroje/over_glosar_odkazy.py knihy/burguen-1618 --souhrn`.
