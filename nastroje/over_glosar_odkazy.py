"""Kontrola nefunkčních odkazů do glosáře ({Termín}) napříč knihami.

V textu YAML se odborné termíny zapisují jako `{Termín}`. Prohlížeč (`app.js`) je převádí na
klikatelný odkaz do věcného rejstříku podle stejného pravidla jako `build.py`:
  najdiHeslo(norm(t.split('/')[0])) || najdiHeslo(norm(t))
Pokud `{Termín}` nenajde žádné heslo v glosáři, zobrazí se na webu jen jako neklikatelný text
`[Termín]` – přesně tato místa skript najde a vypíše.

Použití:
  python -I nastroje/over_glosar_odkazy.py                         # všechny knihy (přehled + výskyty)
  python -I nastroje/over_glosar_odkazy.py knihy/fronsberger-1564  # vybraná kniha (nebo více knih)
  python -I nastroje/over_glosar_odkazy.py --souhrn                # jen seskupený souhrn podle termínu
  python -I nastroje/over_glosar_odkazy.py --detail                # podrobný výpis každého výskytu s kontextem
  python -I nastroje/over_glosar_odkazy.py --limit 30              # omezí počet vypsaných položek na knihu

Návratový kód: 0 = vše propojeno, 1 = nalezeny nefunkční odkazy do glosáře.
"""
from collections import defaultdict
import pathlib
import re
import sys

KOREN = pathlib.Path(__file__).resolve().parent.parent
if str(KOREN) not in sys.path:
    sys.path.insert(0, str(KOREN))

from nastroje import build, glosar_io

RX_TERM = re.compile(r'\{([^}]*)\}\*?')


def _iter_texty(hodnota):
    """Vydá všechny řetězce z hodnoty (řetězec, seznam i vnořený seznam tabulky)."""
    if hodnota is None:
        return
    if isinstance(hodnota, list):
        for x in hodnota:
            yield from _iter_texty(x)
    else:
        yield str(hodnota)


def _kontext(text, od, do_, okoli=40):
    a = max(0, od - okoli)
    z = min(len(text), do_ + okoli)
    uk = ' '.join(text[a:z].split())
    return ('…' if a else '') + uk + ('…' if z < len(text) else '')


def zkontroluj_knihu(kniha_dir, glosar_dir=None):
    """Najde všechny nefunkční odkazy `{Termín}` v knize (glosar_dir viz glosar_io.nacti_glosar).

    Vrací slovník:
      kniha: slug knihy
      jazyk: kód jazyka
      celkem_odkazu: celkový počet `{...}` v knize
      nefunkcni: seznam záznamů {strana, sken, list, strana_l, misto, term, norm, kontext}
    """
    kniha_dir = pathlib.Path(kniha_dir)
    meta = build.nacti_yaml((kniha_dir / 'kniha.yaml').read_text(encoding='utf-8'))
    jazyk = meta.get('jazyk') or getattr(build, 'VYCHOZI_JAZYK', 'de')
    glos = glosar_io.nacti_glosar(kniha_dir, jazyk=jazyk, glosar_dir=glosar_dir)
    ji = build.jazyk_info(jazyk)
    norm = ji['norm']
    de_map, _ = build.mapa_tvaru(glos, norm, ji['koncovky'])   # stejná mapa jako web i over_strany.py

    celkem = 0
    nefunkcni = []

    for pid in build.poradi(kniha_dir, meta):
        cesta = kniha_dir / 'strany' / f'{pid}.yaml'
        d = build.nacti_yaml(cesta.read_text(encoding='utf-8')) or {}
        sken = d.get('sken')
        list_ozn = d.get('list')
        strana_l = d.get('strana')

        def prover_text(misto, text):
            nonlocal celkem
            for m in RX_TERM.finditer(text):
                celkem += 1
                raw = m.group(1)
                if not glosar_io.heslo_znacky(raw, de_map, norm):
                    n1, n2 = norm(raw.split('/')[0]), norm(raw)
                    nefunkcni.append(dict(
                        strana=pid,
                        sken=sken,
                        list=list_ozn,
                        strana_l=strana_l,
                        misto=misto,
                        term=raw,
                        norm=n1 or n2,
                        kontext=_kontext(text, m.start(), m.end()),
                    ))

        for bi, b in enumerate(d.get('bloky') or [], 1):
            for txt in _iter_texty(b.get('cs')):
                prover_text(f'blok {bi}', txt)
            for txt in _iter_texty(b.get('popis')):
                prover_text(f'blok {bi} (popis)', txt)
        for p in d.get('poznamky') or []:
            for txt in _iter_texty(p.get('text')):
                prover_text(f'poznámka {p.get("n")}', txt)

    return dict(kniha=meta.get('id') or kniha_dir.name, jazyk=jazyk, celkem_odkazu=celkem, nefunkcni=nefunkcni)


def _format_strana(z):
    strn = 'levá' if z['strana_l'] == 'verso' else 'pravá' if z['strana_l'] == 'recto' else ''
    sk = f'sken {z["sken"]}' if z['sken'] is not None else 'bez skenu'
    return f'{z["strana"]} ({sk}{", " + strn if strn else ""})'


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    if {'-h', '--help'} & set(sys.argv[1:]):
        print(__doc__)
        return
    raw_args = sys.argv[1:]
    souhrn_jen = '--souhrn' in raw_args
    detail = '--detail' in raw_args
    limit = None
    cesty = []
    i = 0
    while i < len(raw_args):
        a = raw_args[i]
        if a == '--limit' and i + 1 < len(raw_args):
            limit = int(raw_args[i + 1])
            i += 2
            continue
        if not a.startswith('--'):
            cesty.append(pathlib.Path(a))
        i += 1

    if not cesty:
        knihy_dir = KOREN / 'knihy'
        cesty = sorted(d for d in knihy_dir.iterdir() if (d / 'kniha.yaml').exists()) if knihy_dir.is_dir() else []
        if not cesty:
            print('Žádná kniha (knihy/<kniha>/kniha.yaml) – není co kontrolovat.')

    celk_odk = celk_chyb = 0
    for k in cesty:
        vysl = zkontroluj_knihu(k)
        celk_odk += vysl['celkem_odkazu']
        nef = vysl['nefunkcni']
        celk_chyb += len(nef)

        if not nef:
            print(f"{vysl['kniha']}: OK ({vysl['celkem_odkazu']} odkazů, 0 nefunkčních)")
            continue

        skupiny = defaultdict(list)
        for z in nef:
            skupiny[z['term']].append(z)
        serazeno = sorted(skupiny.items(), key=lambda kv: (-len(kv[1]), kv[0].lower()))

        print(f"\n=== {vysl['kniha']} ({vysl['jazyk']}): {len(nef)} nefunkčních z {vysl['celkem_odkazu']} odkazů ({len(skupiny)} unikátních) ===")
        if detail:
            polozky = nef[:limit] if limit else nef
            for z in polozky:
                print(f"  CHYBA {_format_strana(z)} · {z['misto']} · {{{z['term']}}} → „{z['kontext']}“")
            if limit and len(nef) > limit:
                print(f"  … a dalších {len(nef) - limit} výskytů")
        else:
            polozky = serazeno[:limit] if limit else serazeno
            for term, zaznamy in polozky:
                mista = ', '.join(_format_strana(z) for z in zaznamy[:4])
                if len(zaznamy) > 4:
                    mista += f' (+{len(zaznamy) - 4})'
                ukazka = '' if souhrn_jen else f' · „{zaznamy[0]["kontext"]}“'
                print(f"  {len(zaznamy):3d}× {{{term}}} [{mista}]{ukazka}")
            if limit and len(serazeno) > limit:
                print(f"  … a dalších {len(serazeno) - limit} unikátních termínů")

    print(f"\n— CELKEM: {celk_chyb} nefunkčních odkazů do glosáře z {celk_odk} (v {len(cesty)} knihách)")
    sys.exit(1 if celk_chyb else 0)


if __name__ == '__main__':
    main()
