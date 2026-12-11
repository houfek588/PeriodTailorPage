# Zadání revize – lespinasse-1892

Revize navazuje na překlad 14 agentů (`zdroje/kontrola/preklad-*.md`). Dávky překládaly souběžně, takže se rozcházejí
v terminologii. **Závazné sjednocení** je v `kniha.yaml` → `poznamky_k_prekladu` → odstavec „ROZHODNUTÍ PO PŘEKLADU“
a ve sloučeném glosáři (`python -I nastroje/glosar_io.py knihy/lespinasse-1892`). Shrnutí změn, které je třeba v textu
provést:

| Originál | Sjednocený překlad | Nahradit |
|---|---|---|
| gardes, maîtres et gardes | strážci, mistři a strážci | „přísežní“ tam, kde originál má *gardes* (jurés zůstávají přísežní) |
| grand garde | vrchní strážce | |
| chasuble, chasublier | kasule, výrobce kasulí | „ornát“, „ornátník“, „výrobce ornátů“ |
| lieutenant civil | civilní lieutenant | „policejní lieutenant“ u lieutenant civil |
| bureau | úřadovna | „kancelář“ |
| poinçon | razidlo (otisk = punc) | „bodec“ |
| bourre (čalouníci, kramáři) | cupanina | „vycpávka“ jako termín (popisně smí zůstat) |
| cannetille | kanetila | „kantilka“ |
| gland | žalud | „střapec“ jako termín pro *gland* |
| cartisane | kartisána | „kartizána“ |
| cordelière | uzlová šňůra | „šňůrový pás“ |
| ouvrier | dělník (jako sv. III) | „řemeslník“ tam, kde originál má *ouvrier* |

Termín ve `{…}` uváděj jen tam, kde míří na správné heslo glosáře (např. *treillis* = mřížoví u špendlíkářů nemá
odkazovat na „treilis (hrubé plátno)“). Sporná místa ze zpráv překladatelů ke svým stranám rozhodni; co rozhodnout
nejde, nech v poznámce strany a zapiš do zprávy revize.
