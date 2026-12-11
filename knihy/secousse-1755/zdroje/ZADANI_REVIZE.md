# Zadání revize – secousse-1755

Revize překladu a přepisu po stranách. Závazné jsou `PRAVIDLA_PREKLADU.md`, `PROFIL_OBORU.md`, `poznamky_k_prekladu`
v `kniha.yaml` a `zdroje/ZADANI_AGENTUM.md` (struktura, marginálie, poznámky). Překladatelské zprávy jsou
v `zdroje/kontrola/preklad-*.md` – projdi u svých stran uvedená nejistá místa.

## Co kontrolovat
1. **Přepis `de` proti skenu** (`raw/skeny-secousse9/sken-NNNN.png`, NNNN = pole `sken`; čti po vodorovných pruzích,
   okrajový sloupec zvlášť): vynechaná nebo zdvojená slova, čtení ſ/f, e/c, n/u, akcenty, glosy a odkazová písmena,
   přiřazení poznámek NOTES ke správné listině, hranice listin na krajních stranách.
2. **Věrnost a plynulost `cs`**: posuny smyslu, vynechávky, negace, čísla, částky a data (letopočty v překladu
   arabsky; data psaná „1407“ před Velikonocemi = 1408 n. st. – vysvětleno v poznámce, text ponechán).
3. **Terminologie** podle glosáře (`python -I nastroje/glosar_io.py knihy/secousse-1755`) a tabulky níže.
4. Po úpravách `python -I -X utf8 nastroje/over_strany.py knihy/secousse-1755 <id…> --prisne` → 0 chyb.

## Sjednocení termínů (rozhodnuto po překladu)
| fr | cs | pozn. |
|---|---|---|
| varlet, varlez, varlès | pacholek | jako secousse-1750; výjimka s. 167–168, kde editor vykládá Varlez = Compagnons → tovaryši |
| compagnon, compaignons | tovaryš | |
| accuseur, acuseur | oznamovatel | ne „žalobce“ |
| exposans, supplians | předkladatelé / prosebníci | exposans = předkladatelé (ne „navrhovatelé“) |
| gardes; jurez | strážci; přísežní | „jurez & gardes“ = přísežní a strážci |
| ouvrier | řemeslník | |
| mercier, mercerie | kramář, kramářství | jako lespinasse-1892 |
| esmouleur de grandes forces | brusič velkých (postřihačských) nůžek | forces = nůžky (postřihačské), ciseaux = nůžky |
| mégissier, mégisserie; tanneur | jirchář, jirchářství; koželuh | |
| bourre (vlna) | vlněný odpad | drap de bourre = hrubé sukno (podle glosy editora); bourre de soie = hedvábný odpad |
| Boujon | ponech „boujon“ s {Boujon}, při prvním výskytu na straně vysvětli (úřední míra / cejch sukna) | v sv. VIII „míra“ |
| lames / roes | listy brda / paprsky (Évreux, kde stojí vedle sebe) | sv. VIII má lames = paprsky – ponech, zapiš do zprávy |
| drap apprêté / moillé / retondu | upravené / vymočené / znovu postřižené sukno | |
| Aides; Imposition; Esleuz | dávky; daň; volení úředníci | |
| seel aux causes | soudní pečeť | |
| Prevost de Paris | pařížský prévôt | |
| Lieutenant | zástupce | |

Zprávu zapiš do `zdroje/kontrola/revize-<prvni>-<posledni>.md`: opravy (strana, co a proč), sporná místa, která
zůstávají, a návrhy do glosáře. Měň jen svoje strany; glosář nech beze změny.
