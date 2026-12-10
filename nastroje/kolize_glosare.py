"""Podklad k rozhodnutí kolizí tvarů v glosáři (`k_rozhodnuti` v glosar/jazyky/<jazyk>.yaml).

Kolize = tvar originálu, který po normalizaci vede na víc hesel (Feldoberster → nejvyšší polní hejtman i polní
plukovník). Build ho tiše přiřadí prvnímu heslu v pořadí glosáře, takže odkaz do rejstříku i kontextová kontrola
zákazů (over_strany.py) mohou ukazovat na jiný pojem, než jak text přeložil překladatel.

Pro každou dvojici (trojici) hesel vypíše po knihách: kolikrát tvar stojí v originálu, které heslo dnes vyhrává
a jak překladatel tvar u značky {Termín} skutečně přeložil (slova těsně před závorkou).

Použití:
  python -I nastroje/kolize_glosare.py                    # zapíše glosar/KOLIZE_K_ROZHODNUTI.md
  python -I nastroje/kolize_glosare.py --vystup cesta.md
"""
from collections import Counter, defaultdict
import pathlib
import re
import sys

KOREN = pathlib.Path(__file__).resolve().parent.parent
if str(KOREN) not in sys.path:
    sys.path.insert(0, str(KOREN))

from nastroje import build, glosar_io, yaml_io

RX_PRED_TERMINEM = re.compile(r'((?:[\wÀ-ž]+[  ]){0,2}[\wÀ-ž]+)\s*\{([^}]*)\}')


def nacti(cesta):
    return yaml_io.nacti(cesta, {}) if cesta.exists() else {}


def main():
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    if {'-h', '--help'} & set(sys.argv[1:]):
        print(__doc__)
        return
    argv = sys.argv[1:]
    vystup = pathlib.Path(argv[argv.index('--vystup') + 1]) if '--vystup' in argv else KOREN / 'glosar' / 'KOLIZE_K_ROZHODNUTI.md'
    zaklad = {h['id']: h for h in nacti(KOREN / 'glosar' / 'zaklad.yaml').get('hesla') or []}
    knihy_dir = KOREN / 'knihy'
    slozky = sorted(knihy_dir.iterdir()) if knihy_dir.is_dir() else []
    knihy = [(k, nacti(k / 'kniha.yaml')) for k in slozky if (k / 'kniha.yaml').exists()]
    vychozi = getattr(build, 'VYCHOZI_JAZYK', 'de')

    out = ['# Kolize tvarů glosáře k rozhodnutí', '',
           '> VYGENEROVÁNO – obnovíš: `python -I nastroje/kolize_glosare.py`. Ručně sem piš jen řádky',
           '> `Odpověď: …` pod nadpis skupiny – při přegenerování se zachovají.', '',
           'Tvar originálu vede po normalizaci na víc hesel; build ho přiřadí prvnímu heslu v pořadí glosáře (knižní hesla',
           'mají přednost). **Rozhodnutí:** buď tvar odeber z jednoho hesla (`glosar/jazyky/<jazyk>.yaml` → `tvary`, případně',
           'hesla slouč), nebo je to skutečné homonymum – pak záznam přesuň do `homonyma` a kniha si prioritu určí ve svém',
           '`glosar.yaml` (heslo uvedené v knize má přednost). Pak záznam z `k_rozhodnuti` smaž (hlídá `testy/test_glosar.py`).', '',
           'Sloupce: **výskyty** = bloky, kde tvar (i s pádovou koncovkou) stojí v originálu; **vyhrává** = heslo, na které',
           'dnes vede odkaz; **překlad u {Termín}** = česká slova těsně před značkou s tímto tvarem (nejčastější).', '']

    for jazyk_soubor in sorted((KOREN / 'glosar' / 'jazyky').glob('*.yaml')):
        jazyk = jazyk_soubor.stem
        kolize = nacti(jazyk_soubor).get('k_rozhodnuti') or {}
        if not kolize:
            continue
        ji = build.jazyk_info(jazyk)
        norm, koncovky = ji['norm'], ji['koncovky']
        skupiny = defaultdict(list)                      # (id, id…) → [tvary]
        for tvar, ids in kolize.items():
            skupiny[tuple(ids)].append(str(tvar))
        knihy_jaz = [(k, m) for k, m in knihy if (m.get('jazyk') or vychozi) == jazyk]
        # data knih načti jednou
        data = []
        for k, _ in knihy_jaz:
            glos = glosar_io.nacti_glosar(k, jazyk=jazyk)
            de_map, _ = build.mapa_tvaru(glos, norm, koncovky)
            bloky = []
            for f in sorted((k / 'strany').glob('*.yaml')):
                for b in (nacti(f).get('bloky') or []):
                    bloky.append((f.stem, build.plain(build.orig_bloku(b)), str(b.get('cs') or '')))
            data.append((k.name, de_map, bloky))

        out += [f'## Jazyk `{jazyk}` – {len(kolize)} tvarů v {len(skupiny)} skupinách', '']
        for ids, tvary in sorted(skupiny.items(), key=lambda x: x[0]):
            klice = {norm(t) for t in tvary}
            klice_s_konc = klice | {k + s for k in klice for s in koncovky}
            max_slov = max(len(re.findall(r'\w+', t)) for t in tvary)
            hlav = ' × '.join(f'**{zaklad.get(i, {}).get("cs", i)}** (`{i}`)' for i in ids)
            out += [f'### {hlav}', '', 'Tvary: ' + ', '.join(f'`{t}`' for t in tvary), '']
            radky = []
            for kniha, de_map, bloky in data:
                vyskyty, stranky, preklady = 0, [], Counter()
                for sid, orig, cs in bloky:
                    slova = re.findall(r'\w+', orig)
                    if any(norm(' '.join(slova[i:i + n])) in klice_s_konc
                           for n in range(1, max_slov + 1) for i in range(len(slova) - n + 1)):
                        vyskyty += 1
                        if sid not in stranky:
                            stranky.append(sid)
                    for m in RX_PRED_TERMINEM.finditer(cs):
                        if norm(m.group(2).split('/')[0]) in klice_s_konc:
                            preklady[m.group(1).lower()] += 1
                if not vyskyty and not preklady:
                    continue
                vyhrava = sorted({de_map.get(k) for k in klice} - {None})
                pr = ', '.join(f'„{p}“ {n}×' for p, n in preklady.most_common(4)) or '–'
                uk = ', '.join(stranky[:4]) + (' …' if len(stranky) > 4 else '')
                radky.append(f'| {kniha} | {vyskyty} | {", ".join(vyhrava) or "–"} | {pr} | {uk} |')
            if radky:
                out += ['| Kniha | Výskyty | Vyhrává | Překlad u {Termín} | Strany |', '|---|---|---|---|---|', *radky, '']
            else:
                out += ['_V textech žádné knihy se nevyskytuje – stačí tvar ponechat u jednoho hesla._', '']

    if not any(r.startswith('### ') for r in out):
        out += ['_Žádné kolize k rozhodnutí. Přijatá rozhodnutí jsou v `homonyma` v `glosar/jazyky/<jazyk>.yaml`, '
                'zásady v [GLOSAR.md](../GLOSAR.md)._', '']
    out = zachovej_odpovedi(out, vystup)
    vystup.write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
    print(f'Zapsáno: {vystup}')


def zachovej_odpovedi(out, vystup):
    """Řádky „Odpověď: …“, které člověk dopsal pod skupinu, vrátí pod stejný nadpis (### …) i po přegenerování."""
    if not vystup.exists():
        return out
    odpovedi, nadpis = {}, None
    for r in vystup.read_text(encoding='utf-8').splitlines():
        if r.startswith('### '):
            nadpis = r
        elif nadpis and r.startswith('Odpověď'):
            odpovedi.setdefault(nadpis, []).append(r)
    if not odpovedi:
        return out
    vysledek, nadpis = [], None
    for i, r in enumerate(out):
        if r.startswith('### ') or r.startswith('## '):
            if nadpis in odpovedi:
                vysledek += [*odpovedi.pop(nadpis), '']
            nadpis = r if r.startswith('### ') else None
        vysledek.append(r)
    if nadpis in odpovedi:
        vysledek += [*odpovedi.pop(nadpis), '']
    if odpovedi:   # skupina už není v k_rozhodnuti (vyřešená) – odpověď nezahodit
        vysledek += ['## Odpovědi u skupin, které už nejsou k rozhodnutí', '']
        for n, rr in odpovedi.items():
            vysledek += [n.replace('### ', '- '), *[f'  {x}' for x in rr]]
        vysledek.append('')
    return vysledek


if __name__ == '__main__':
    main()
