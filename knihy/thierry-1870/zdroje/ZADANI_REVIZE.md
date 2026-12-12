# Zadání revize – thierry-1870

Revize překladu a přepisu po stranách. Závazné jsou `PRAVIDLA_PREKLADU.md`, `PROFIL_OBORU.md`, `poznamky_k_prekladu`
v `kniha.yaml` a `zdroje/ZADANI_AGENTUM.md` (struktura, krajní strany, poznámky pod čarou). Překladatelské zprávy jsou
v `zdroje/kontrola/preklad-*.md` – projdi u svých stran uvedená nejistá místa.

## Co kontrolovat
1. **Přepis `de` proti skenu** (`raw/skeny-thierry4/sken-NNNN.png`, NNNN = pole `sken`; čti po vodorovných pruzích
   s překryvem, viz ZADANI_AGENTUM.md): vynechané nebo zdvojené řádky, slova, čísla a římské částky, **akcenty** (pomocné OCR Tesseract
   diakritiku nezná – překladatelé ji doplňovali ze skenu), pikardské tvary, horní indexy odkazů, přiřazení poznámek pod čarou,
   hranice kusu na krajních stranách (cizí kus se nepřepisuje).
2. **Věrnost a plynulost `cs`**: posuny smyslu, vynechávky, negace, čísla, částky a data (římské částky v překladu
   arabsky; rok počítaný od Velikonoc – text podle tisku, vysvětlení v poznámce).
3. **Terminologie** podle glosáře (`python -I nastroje/glosar_io.py knihy/thierry-1870`) a tabulky níže – tady se
   dávky rozcházely, sjednoť.
4. Po úpravách `python -I -X utf8 nastroje/over_strany.py knihy/thierry-1870 <id…> --prisne` → 0 chyb; pak nastav
   `stav: zkontrolovano` (overeno_clovekem zůstává false).

## Sjednocení termínů (rozhodnuto po překladu)
| fr | cs | pozn. |
|---|---|---|
| saie, saye, sayes | saie (nesklonně, **ženský rod**: „řečená saie“, „dobré saie“) | |
| sayeteur, saieteur; sayeterie | sajetář; sajetářství (zboží: sajetářské zboží) | sayeteurs drapans = soukeničtí sajetáři; sayeterie drapée = soukenické sajetářství |
| fil(s) / fillés de saiette | sajetová příze | |
| eswars, eswards, esgards, esgardz | ohledači | eswart = ohledání, eswarder = ohledat; esgardz en blanc / en noir = ohledači na bílo / na černo |
| jurés | přísežní | |
| brief, briefz, bref, brefs | **řád** (cechovní) | ne „předpisy“, „listy“, „cechovní listy“; v citaci pramene „reg. aux brefs“ nepřekládat |
| conreur, conroieur, conreteur, conroiz; conrée | **apretér**; apretura | ne „úpravce“ (= pareur), ne „přípravce“ |
| pareur | úpravce (sukna) | |
| calendreur; calandre | kalandrář; kalandr | |
| houppier; houppes | výrobce chomáčů; chomáče | |
| aulneur; aulnaige | měřič (loktem); měření loktem | |
| fer, fer des jurés, fer des eswards | pečetidlo, pečetidlo přísežných, pečetidlo ohledačů | sceau, seau = pečeť; plomb, plonc, plont = olověná plomba; ferrer = zaplombovat; flatrir = ocejchovat |
| estille, estil | tkalcovský stav | stil = odvětví |
| rocs, rocq | paprsky (brda) | gardes (na stavu) = krajní žebra – bez {} |
| varlet | pacholek | výjimka: „varlet du mestier / dudit mestier“ = sluha řemesla (placený sluha bratrstva) |
| cierge, chierge | svíce (cechovní) | clerc du cierge = písař svíce; maître du cierge = mistr svíce |
| drap mortuaire, drap des corps | pohřební sukno | |
| bonnet; bonnetier | čepice; čepičář | coiffe = čepec |
| boure, bourre (vlna) | vlněný odpad | u vycpávky kabátců (s. 110–112) podle smyslu „chlupy“ s poznámkou |
| ville de loy | město s vlastním právem | |
| procureur pour office | úřední prokurátor | procureur du roi = královský prokurátor |
| procureur fiscal | fiskální prokurátor | městský žalobce; ne „úřední prokurátor“ |
| viésier / frepier | starinář / vetešník | linger = plátenec |
| entrebatte(s) | vetkané značky | pruh se znamením mistra na koncích kusu |
| lieutenant du roi | královský místodržitel | |
| tondeur à fresque / à sèche table | postřihač na mokrém / suchém stole | |
| tapissier | tapisér | hautelisseur = tkadlec vysokého stavu |
| parmentier | krejčí | couturier = šič; pourpointier = kabátcář |
| mayeur, maire; eschevins | starosta; konšelé | |
| clocque aux ouvriers | zvon řemeslníků | |

**Jména konšelů a svědků** v seznamech přítomných: „Přítomni: pan Jehan Picquet, pan …“ (1. pád za dvojtečkou);
kde to věta vyžaduje (v přítomnosti …), skloňovat. **Citace pramene** (Archives d'Abbeville, Registre des statuts…, p./fol.) – číslo ověř na skenu.

Zprávu zapiš do `zdroje/kontrola/revize-<prvni>-<posledni>.md`: opravy (strana, co a proč), sporná místa, která
zůstávají, a návrhy do glosáře. Měň jen svoje strany; glosář nech beze změny.

## Doplněk pro thierry-1870
- Listiny 13.–14. století jsou ve staré pikardské francouzštině (le = la, se = sa, chil, faiche, ki, kief, cose, as):
  zkontroluj hlavně výklad těchto tvarů a jestli poznámky překladatele nejistotu poctivě přiznávají.
- Marginální data („Vers 1480.“, „1644. 13 Avril.“) jsou samostatné odstavce; čísla v závorce v komentářích editora
  („(art. 4)“, „(9)“) jsou odkazy na články, ne poznámky pod čarou.
- maieur de bannière = starosta korouhve; bastonnier = bâtonnier (představený bratrstva; ne „korouhevník“); esgardz / eswars = ohledači.
