# Sporná místa – Alcega, Libro de geometria, practica y traça (1580)

Body k rozhodnutí autora edice po strojové revizi (12/2026). Podrobnosti jsou ve zprávách
`zdroje/kontrola/001-036.md`, `037-068.md`, `069-100.md`, `101-135.md`, `136-172.md`, `173-190.md`.

## A. Rozhodnutí pro celou knihu (sjednoceno, ke schválení)

1. **Název edice**: „Kniha o geometrii, praxi a střihu“ (titul v exempláři BNE chybí, převzat z katalogu BNE).
2. **raxa** = raš (ne „raže“), *raxa de Florencia* = florentský raš; **carisea** = kersej.
3. **capilla** = kápě (ne kapuce); **muceta** = moceta (podle glosáře a Burguena; revize měla „mozeta“).
4. **cabeçon** = průkrčník (výstřih), u plášťů jako samostatný díl límec; *sacadura del cabeçon* = výkroj průkrčníku.
5. **sisa** = průramek; **ribete** = lemovka; **repulgado** = podehnutý okraj; **braones** = ramenní křidélka.
6. **marca** = „úřední šíře“ (glosář z Burguena má „stanovená šíře“ – sjednotit heslo, nebo text).
7. **ropa para leuantar** = domácí župan (i v tabulce s. 186); **adreço de cauallo** = koňský čabrak (heslo glosáře
   „koňský postroj (čabraka)“); **adreço/recados** u oděvu = drobné díly (bez odkazu do glosáře).
8. **galente** = „kružidlový oblouk“ (u Burguena „výstupek“) – význam nejistý; **abanillos** = prostřihávané proužky.
9. **cuera / sayuelo** u ženských šatů (s. 146–149, 156): nadpis „kabátek {sayuelo}“, text „kazajka {cuera}“ –
   ponechat, nebo cuera u šatů = „živůtek“?
10. **Zápis hodnot šifer**: „(bbbbtt = 4 2/3 vary | btt = 1 2/3 vary)“ jako u Burguena (ne Unicode zlomky).
11. **Převodní věty** (s. 4–33) jsou v CS sjednoceny generátorem podle španělské věty („X var sukna o šířce …
    je tolik jako Y var jiného sukna nebo látky o úřední šířce …“); číslovky „jedenadvacet“, „dvaadvacet“.
12. *Largo de quarta* (s. 180, 182–183) = „délka dílu“ (alternativa „délka těla“); *mongil trançado* = dělený mnišský
    šat; *puerta* (s. 139) = rozparek (nejisté); *paño frisado* = frýz.

## B. Tiskové chyby a nesrovnalosti předlohy (v `de` ponechány, s poznámkou)

- **Převodní kapitoly**: s. 7 (1 vara = „vna bara y dos tercias“, má být 1⅓), s. 20 (vara a půl = 3⅓, má být 3½;
  šíře „quatro quartas“ místo tří), s. 21 (vypadlo „dos baras y“), s. 24 (11 var = 18½, má být 16½); jinak jen
  zaokrouhlení nahoru.
- **Střihy**: s. 42, 43, 48 – součty délek v textu nesouhlasí se šifrou; s. 139 nadpis raxa × text paño; s. 156 věta
  „quinze baras y media“ převzatá ze s. 149; prapor s. 169 × 171 rozdílné rozměry (4⅔ × 4¼ × 4½ × 4 vary);
  s. 128 plán „bs“ × text „bara y quarta“; s. 127 „paño angosto“ se šíří |bb|.
- **Tabulky**: s. 178 ř. 3, s. 181 ř. 2, s. 184 ř. 1, s. 189 ř. 1 – hodnota vybočuje z řady (pravděpodobné opravy
  ve zprávě 173-190.md).
- **Foliace**: tisk má chyby (fol. „70“ místo 78 na s. 148, „96“ místo 66 na s. 124, „85“ na s. 175, „94“ na s. 184);
  na s. 67 a 71 jsou čísla oříznutá (dopočteno [36], [38]).
- Drobné tiskové chyby (capila, dolanteros, delāreros, Sanctigo, quarra, euera, cuchilillos …) – poznámky na stranách.

## C. Nejistá čtení

- Okraje s. 1–3 (doplňky v [..]); s. 111 šifra „xbbt“; s. 181 „13. palmos“ (nebo 18); s. 180 poslední buňka.
- Znak „η“ v plánech (s. 69–72, 95, 97) čten jako ligatura ĳ = dva prsty; obloučky „ↄ“ a písmena a/B v plánech.
- Písmena skrytá ve hřbetu rozkládacích listů (s. 96, 103, 110) – doplněna v [ ].
- s. 51 „espalda dal sayo“; s. 41 a 34 „por pulgada“ (měření na palce).

## D. Glosář

- Do `glosar/zaklad.yaml` + `glosar/jazyky/es.yaml` přidáno 35 hesel (zbytky mezi díly, průkrčník, nohama k hlavě,
  po vlasu, kersej, marlota, albornoz, kapitulní plášť, komtur, ramenní křidélka, díly čabraku …) a tvary k
  existujícím heslům (sisa → průramek, verdugado → obručová spodnice, muceta → moceta, faldamentos → šos …).
  Tvar „tabla“ (jedn. č.) už neodkazuje na „přeložky“ – nadpisy tabulek („Tabla de…“) se tak nepropojují chybně.
- V knize zůstává ~100 výskytů `{…}` bez hesla (`python -I nastroje/over_glosar_odkazy.py knihy/alcega-1580`) –
  většinou slovesné tvary a jednorázové termíny; návrhy ve zprávách agentů.
- Rejstřík: řád sv. Jana, řád sv. Jakuba, řád z Calatravy, Florencie, Segovia, Římané (římská stopa).
