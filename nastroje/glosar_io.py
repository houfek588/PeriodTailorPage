"""Třívrstvé načítání a slučování glosáře (Varianta A – viz GLOSAR.md).

Vrstvy (od nejnižší po nejvyšší prioritu):
  1. glosar/zaklad.yaml           – jazykově nezávislé pojmy a kategorie
  2. glosar/jazyky/<jazyk>.yaml   – tvary originálu a jazykové bez_odkazu
  3. knihy/<slug>/glosar.yaml     – knižní specifika, doplňkové tvary a přepisy

Pokud v projektu (např. v izolovaném testovacím adresáři) složka `glosar/` neexistuje,
načte se samostatný `knihy/<slug>/glosar.yaml` stejně jako dříve.
"""
import pathlib
import sys

KOREN = pathlib.Path(__file__).resolve().parent.parent
if str(KOREN) not in sys.path:
    sys.path.insert(0, str(KOREN))
from nastroje import yaml_io


def _nacti_yaml(cesta):
    return yaml_io.nacti(cesta, {})


def vychozi_jazyk():
    """Jazyk knihy bez pole `jazyk` v kniha.yaml: `VYCHOZI_JAZYK` z build.py (bez něj 'de').

    build.py importuje tento modul, proto se build načítá až při volání (a přednostně už načtený modul).
    """
    for jmeno in ('nastroje.build', '__main__'):
        m = sys.modules.get(jmeno)
        if m is not None and hasattr(m, 'VYCHOZI_JAZYK') and hasattr(m, 'mapa_tvaru'):
            return m.VYCHOZI_JAZYK
    try:
        from nastroje import build
    except Exception:  # build.py nejde načíst (např. chybí projekt.yaml) – glosář se načte i tak
        return 'de'
    return getattr(build, 'VYCHOZI_JAZYK', 'de')


def heslo_znacky(termin, de_map, norm):
    """Id hesla, na které vede značka `{Termín}` (stejné pravidlo jako build.py a app.js):
    nejdřív text před lomítkem (`{Oberst/Obersten}` → Oberst), pak celý text; nenalezeno → None."""
    return de_map.get(norm(termin.split('/')[0])) or de_map.get(norm(termin))


def _dedup(seznam):
    videne, out = set(), []
    for x in seznam or []:
        if x not in videne:
            videne.add(x)
            out.append(x)
    return out


def nacti_glosar(kniha_dir, jazyk=None, glosar_dir=None):
    """Vrátí sloučený slovník glosáře `{kategorie, bez_odkazu, hesla}` pro danou knihu.

    Každé heslo má sjednocené pole `de` (seznam tvarů originálu – z `tvary` i zpětně z `de`).
    Knižní hesla a knižně přepsaná hesla stojí v `hesla` dříve než zbývající sdílená hesla,
    takže knižní homonyma (např. Laden = pažba vs. lafeta) mají při mapování vždy přednost.
    """
    kniha_dir = pathlib.Path(kniha_dir)
    if jazyk is None:
        kf = kniha_dir / 'kniha.yaml'
        jazyk = (_nacti_yaml(kf).get('jazyk') if kf.exists() else None) or vychozi_jazyk()
    if glosar_dir is None:
        # Pro knihy/<slug> je sdílený glosář v <koren>/glosar; v dočasném testovacím adresáři nemusí existovat.
        glosar_dir = kniha_dir.parent.parent / 'glosar'
    else:
        glosar_dir = pathlib.Path(glosar_dir)

    kategorie = {}
    bez_odkazu = []
    zaklad_poradi = []
    hesla_mapa = {}

    zaklad_f = glosar_dir / 'zaklad.yaml'
    if zaklad_f.exists():
        z = _nacti_yaml(zaklad_f)
        kategorie.update(z.get('kategorie') or {})
        bez_odkazu.extend(z.get('bez_odkazu') or [])
        for h in z.get('hesla') or []:
            hid = h['id']
            zaklad_poradi.append(hid)
            hesla_mapa[hid] = dict(
                id=hid,
                cs=h.get('cs', ''),
                kategorie=h.get('kategorie'),
                de=_dedup(h.get('tvary') or h.get('de') or []),
                hledat=list(h.get('hledat') or []),
                nepouzivat=list(h.get('nepouzivat') or []),
                pozn=h.get('pozn') or '',
            )

        jaz_f = glosar_dir / 'jazyky' / f'{jazyk}.yaml'
        if jaz_f.exists():
            jd = _nacti_yaml(jaz_f)
            bez_odkazu.extend(jd.get('bez_odkazu') or [])
            for hid, tv in (jd.get('tvary') or {}).items():
                if hid in hesla_mapa:
                    hesla_mapa[hid]['de'] = _dedup(list(tv or []) + hesla_mapa[hid]['de'])

    kniha_poradi = []
    kniha_f = kniha_dir / 'glosar.yaml'
    if kniha_f.exists():
        kd = _nacti_yaml(kniha_f)
        kategorie.update(kd.get('kategorie') or {})
        bez_odkazu.extend(kd.get('bez_odkazu') or [])
        for kh in kd.get('hesla') or []:
            hid = kh['id']
            if kh.get('vynechat'):
                hesla_mapa.pop(hid, None)
                continue
            tvary_k = kh.get('tvary') if kh.get('tvary') is not None else kh.get('de')
            if hid in hesla_mapa:
                h = hesla_mapa[hid]
                zmenene_cs = 'cs' in kh and kh['cs'] != h['cs']
                for klic in ('cs', 'kategorie', 'pozn'):
                    if klic in kh and kh[klic] is not None:
                        h[klic] = kh[klic]
                if tvary_k is not None:
                    h['de'] = _dedup(tvary_k) if kh.get('nahradit_tvary') else _dedup(list(tvary_k) + h['de'])
                if 'hledat' in kh and kh['hledat'] is not None:
                    h['hledat'] = list(kh['hledat'])
                if 'nepouzivat' in kh and kh['nepouzivat'] is not None:
                    h['nepouzivat'] = list(kh['nepouzivat']) if zmenene_cs else _dedup(h['nepouzivat'] + list(kh['nepouzivat']))
                # Přepis cs nesmí hlásit varování sám proti sobě
                cs_mala = str(h['cs']).strip().lower()
                h['nepouzivat'] = [x for x in h['nepouzivat'] if str(x).strip().lower() != cs_mala]
            else:
                hesla_mapa[hid] = dict(
                    id=hid,
                    cs=kh.get('cs', ''),
                    kategorie=kh.get('kategorie'),
                    de=_dedup(tvary_k or []),
                    hledat=list(kh.get('hledat') or []),
                    nepouzivat=list(kh.get('nepouzivat') or []),
                    pozn=kh.get('pozn') or '',
                )
            if hid not in kniha_poradi:
                kniha_poradi.append(hid)

    # Knižní/přepsaná hesla nejdříve (priorita homonym), poté zbývající sdílená v pořadí zaklad.yaml
    vysledna_hesla = []
    pridana = set()
    for hid in kniha_poradi + zaklad_poradi:
        if hid in hesla_mapa and hid not in pridana:
            pridana.add(hid)
            vysledna_hesla.append(hesla_mapa[hid])

    return dict(kategorie=kategorie, bez_odkazu=_dedup(bez_odkazu), hesla=vysledna_hesla)


def vypis(kniha_dir, s_poznamkami=False):
    """Textový přehled sloučeného glosáře knihy (pro překladatele a agenty): jedno heslo na řádek."""
    g = nacti_glosar(kniha_dir)
    radky = []
    for h in sorted(g['hesla'], key=lambda h: str(h['cs']).lower()):
        if not h['de'] and not h['nepouzivat']:
            continue  # heslo bez tvarů jazyka knihy i bez zákazů agentovi nic neřekne
        r = f"{h['cs']}  ← {', '.join(map(str, h['de'])) or '–'}"
        if h['nepouzivat']:
            r += f"  ✗ nepoužívat: {', '.join(map(str, h['nepouzivat']))}"
        if s_poznamkami and h['pozn']:
            r += f"  · {h['pozn']}"
        radky.append(r)
    return '\n'.join(radky)


if __name__ == '__main__':
    import sys
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    if {'-h', '--help'} & set(sys.argv[1:]):
        print(__doc__)
        sys.exit(0)
    argv = [a for a in sys.argv[1:] if not a.startswith('--')]
    if len(argv) != 1:
        sys.exit('Použití: python -I nastroje/glosar_io.py knihy/<kniha> [--pozn]\n'
                 'Vypíše závaznou terminologii knihy (zaklad ← jazyk ← kniha): český termín ← tvary originálu ✗ zakázané varianty.')
    print(vypis(argv[0], s_poznamkami='--pozn' in sys.argv))
