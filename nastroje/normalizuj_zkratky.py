"""Sjednotí přepis zkratek tisku v originálu (pole `orig`, u starších dat `de`) podle PRAVIDLA_PREKLADU.md § 2.

Pravidla jsou podle jazyka knihy (kniha.yaml → jazyk) v PRAVIDLA níže; dnes jen němčina:
  ꝛc. / rc. / 2c. → etc.     vñ → vnd     jiné ñ → nn (Wañ → Wann)     Herꝛ → Herr
Pro jiný jazyk doplň do PRAVIDLA seznam (regulární výraz, náhrada).
Použití: python -I nastroje/normalizuj_zkratky.py knihy/<kniha> <id> [<id> …]
Upravuje jen zadané strany (ať se nekříží s rozpracovanou prací agentů). Vypíše změny.
"""
import argparse, pathlib, re, sys

KOREN = pathlib.Path(__file__).resolve().parent.parent
if str(KOREN) not in sys.path:
    sys.path.insert(0, str(KOREN))
from nastroje import build, yaml_io  # yaml_io.dump = stejný formát YAML jako ostatní nástroje

# jazyk → [(regulární výraz, náhrada)] v pořadí použití
PRAVIDLA = {
    'de': [
        (r'(?<![\w])(ꝛc|rc|2c)\.', 'etc.'),
        (r'\bvñ\b', 'vnd'),
        (r'ñ', 'nn'),
        (r'Herꝛ', 'Herr'),
        (r'ꝛ', 'r'),
    ],
}


def norm(s, pravidla):
    for vzor, nahrada in pravidla:
        s = re.sub(vzor, nahrada, s)
    return s


def walk(v, pravidla):
    if isinstance(v, str):
        return norm(v, pravidla)
    if isinstance(v, list):
        return [walk(x, pravidla) for x in v]
    return v


def main(argv=None):
    sys.stdout.reconfigure(encoding='utf-8')
    ap = argparse.ArgumentParser(description='Sjednotí přepis zkratek tisku v originálu vybraných stran.')
    ap.add_argument('kniha', help='složka knihy, např. knihy/fronsberger-1564')
    ap.add_argument('strany', nargs='+', help='id stran k úpravě')
    a = ap.parse_args(argv)
    kniha = pathlib.Path(a.kniha)
    if not (kniha / 'kniha.yaml').is_file():
        ap.error(f'{kniha} není složka knihy (chybí kniha.yaml)')
    jazyk = yaml_io.nacti(kniha / 'kniha.yaml', {}).get('jazyk') or getattr(build, 'VYCHOZI_JAZYK', 'de')
    pravidla = PRAVIDLA.get(jazyk)
    if not pravidla:
        sys.exit(f'Pro jazyk „{jazyk}“ nejsou pravidla zkratek (doplň je do PRAVIDLA v {pathlib.Path(__file__).name}).')
    for pid in a.strany:
        f = kniha / 'strany' / f'{pid}.yaml'
        if not f.is_file():
            print(f'{pid}: strana neexistuje')
            continue
        d = yaml_io.nacti(f)
        n = 0
        for b in d.get('bloky') or []:
            pole = 'orig' if b.get('orig') is not None else 'de'   # stejně jako build.orig_bloku
            if b.get(pole) is not None:
                nove = walk(b[pole], pravidla)
                if nove != b[pole]:
                    n += 1
                    b[pole] = nove
        if n:
            yaml_io.dump(d, f)
            print(f'{pid}: upraveno {n} bloků')


if __name__ == '__main__':
    main()
