# Zadání revize – pastoret-1811

Revize překladu a přepisu po stranách. Závazné jsou `PRAVIDLA_PREKLADU.md`, `PROFIL_OBORU.md`, `poznamky_k_prekladu`
v `kniha.yaml` a `zdroje/ZADANI_AGENTUM.md` (struktura, poznámky, krajní strany). Překladatelské zprávy jsou
v `zdroje/kontrola/preklad-*.md` – projdi u svých stran uvedená nejistá místa.

## Co kontrolovat
1. **Přepis `de` proti skenu** (`raw/skeny-pastoret/sken-NNNN.png`, NNNN = pole `sken`; čti po vodorovných pruzích,
   marginální sloupec a sloupce poznámek zvlášť): vynechaná nebo zdvojená slova, akcenty a cedily (OCR je čte
   anglickým modelem), e/c, n/u, l/I, číslice, odkazová písmena poznámek, přiřazení poznámek NOTES ke správné
   listině, hranice listin na krajních stranách.
2. **Věrnost a plynulost `cs`**: posuny smyslu, vynechávky, negace, čísla, částky a data (letopočty v překladu
   arabsky; „Mars 1461“ = březen 1462 n. st. – vysvětleno jednou v poznámce, text ponechán). U gaskonských stanov
   (s. 474–478) navíc soulad s vysvětlivkami editora a s francouzským potvrzením.
3. **Terminologie** podle glosáře (`python -I nastroje/glosar_io.py knihy/pastoret-1811`), `kniha.yaml` a tabulky níže.
4. Po úpravách `python -I -X utf8 nastroje/over_strany.py knihy/pastoret-1811 <id…> --prisne` → 0 chyb, pak
   `stav: zkontrolovano` (`overeno_clovekem` zůstává false).

## Sjednocení termínů (jako secousse-1750 / -1755)
| fr | cs | pozn. |
|---|---|---|
| varlet, varlez | pacholek | |
| garçon, gargon | pacholek (pomocník) | u krejčích v La Rochelle najímaný na rok, týden či den |
| compaignon | tovaryš | |
| maistres jurez; jurez; gardes | přísežní mistři; přísežní; strážci | |
| visiteurs | ohledači | |
| ouvrier | řemeslník | |
| exposans, supplians | předkladatelé, prosebníci | |
| taillenderie, pourpointerie / prepointerie | krejčovství, kabátcářství | |
| tailleur de robbes; pourpointier; couturier / cousturier; cordurey | krejčí (šatů); kabátcář; šič; šič (krejčí) | |
| garnemens / garnimens; habitz; robbe | oděvy; šaty; šat | |
| tenir ouvrouer | mít dílnu | |
| charité (Rouen) | bratrstvo | „charité du Saint-Sacrement“ = bratrstvo Nejsvětější svátosti |
| maire, eschevins, pers | starosta, konšelé, pairové | |
| sotz-mayer / soubz-maire; juratz; jurade | podstarosta; jurátové; jurade | Bordeaux |
| Lieutenant | zástupce | |
| seneschal | senešal | |

Zprávu zapiš do `zdroje/kontrola/revize-<prvni>-<posledni>.md`: opravy (strana, co a proč), sporná místa, která
zůstávají, a návrhy do glosáře. Měň jen svoje strany; glosář nech beze změny.
