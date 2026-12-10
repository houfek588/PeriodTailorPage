"""Označí strany jako ověřené člověkem (ruční kontrola překladu), nebo označení zruší.

Použití:
  python -I nastroje/overeno_clovekem.py knihy/fronsberger-1564 001r 001v 002r          # označit
  python -I nastroje/overeno_clovekem.py knihy/fronsberger-1564 001r..010v --kdo "J. Novák" # rozsah stran + jméno
  (rozsah: od..do v pořadí skenů; zápis od-do platí jen tam, kde id stran samy pomlčku neobsahují)
  python -I nastroje/overeno_clovekem.py knihy/fronsberger-1564 004v --zrusit             # zrušit označení
  python -I nastroje/overeno_clovekem.py knihy/fronsberger-1564 --prehled                 # kolik je ověřeno (a změněno)
  python -I nastroje/overeno_clovekem.py knihy/fronsberger-1564 --zmeny                   # ověřené strany změněné
                                                                                           # nebo odznačené oproti
                                                                                           # poslednímu commitu (git)

V souboru strany nastaví:
  overeno_clovekem: true
  overeno_datum: 'RRRR-MM-DD'
  overeno_kdo: jméno            (jen s --kdo)
  overeno_otisk: otisk obsahu   (nastroje/overeni.py – over_strany.py hlásí každou pozdější změnu jako CHYBU)
Ostatní obsah souboru zůstane beze změny. Strana by měla mít stav `zkontrolovano`; jinak skript varuje.
Po schválené opravě ověřené strany ji stačí ověřit znovu (otisk se přepočítá).
"""
import argparse, datetime, re, subprocess, sys, pathlib
import yaml   # jen yaml.YAMLError; načítání přes yaml_io (stejný parser jako build.py a over_strany.py)

KOREN = pathlib.Path(__file__).resolve().parent.parent
if str(KOREN) not in sys.path:
    sys.path.insert(0, str(KOREN))
from nastroje import yaml_io
from nastroje.build import poradi   # pořadí stran edice = pořadí skenů (stejné jako na webu)
from nastroje.overeni import otisk_strany, stav_overeni


def _rozsah(a, vse):
    """(od, do) pro zápis rozsahu, jinak None. `od..do` vždy; `od-do` jen když celé `od-do` není id strany
    a rozdělení na dvě existující id je jednoznačné (id jako 1-001r, tab-01, predmluva-1 pomlčku obsahují)."""
    if '..' in a:
        od, do = a.split('..', 1)
        if od not in vse or do not in vse:
            sys.exit(f'Neznámá strana v rozsahu {a}: {od if od not in vse else do}')
        return od, do
    if a in vse or '-' not in a:
        return None
    deleni = [(a[:i], a[i + 1:]) for i, z in enumerate(a) if z == '-' and a[:i] in vse and a[i + 1:] in vse]
    if len(deleni) > 1:
        sys.exit(f'Nejednoznačný rozsah {a} – zapiš ho jako od..do (např. {deleni[0][0]}..{deleni[0][1]})')
    return deleni[0] if deleni else None


def rozbal(args, vse):
    """Seznam id stran z argumentů (jednotlivá id i rozsahy od..do / od-do) v pořadí skenů."""
    out = []
    for a in args:
        r = _rozsah(a, vse)
        if r:
            i, j = vse.index(r[0]), vse.index(r[1])
            if i > j:
                sys.exit(f'Rozsah {a} je obráceně – {r[0]} je v pořadí skenů až za {r[1]}')
            out += vse[i:j + 1]
        elif a in vse:
            out.append(a)
        else:
            sys.exit(f'Neznámá strana: {a}')
    return out


def nastav(text, pole, hodnota):
    """Nahradí řádek `pole: …`, nebo ho vloží za řádek overeno_clovekem / stav."""
    nl = '\r\n' if '\r\n' in text else '\n'
    radek = f'{pole}: {hodnota}'
    if re.search(rf'^{pole}: .*$', text, flags=re.M):
        return re.sub(rf'^{pole}: [^\r\n]*', radek, text, count=1, flags=re.M)
    kotva = {'overeno_clovekem': 'stav', 'overeno_otisk': 'overeno_datum'}.get(pole, 'overeno_clovekem')
    return re.sub(rf'^({kotva}: [^\r\n]*)', lambda m: m.group(1) + nl + radek, text, count=1, flags=re.M)


def smaz(text, pole):
    return re.sub(rf'^{pole}: [^\r\n]*\r?\n', '', text, flags=re.M)


def main(argv=None):
    sys.stdout.reconfigure(encoding='utf-8')
    ap = argparse.ArgumentParser(description='Označí strany jako ověřené člověkem, nebo označení zruší.')
    ap.add_argument('kniha', help='složka knihy, např. knihy/fronsberger-1564')
    ap.add_argument('strany', nargs='*', help='id stran nebo rozsahy od..do (v pořadí skenů)')
    ap.add_argument('--kdo', help='jméno ověřovatele (pole overeno_kdo)')
    ap.add_argument('--zrusit', action='store_true', help='zrušit označení (smaže i overeno_datum/kdo/otisk)')
    ap.add_argument('--prehled', action='store_true', help='kolik stran je ověřeno a které se od ověření změnily')
    ap.add_argument('--zmeny', action='store_true',
                    help='ověřené strany změněné, odznačené nebo smazané oproti poslednímu commitu (git)')
    argv = sys.argv[1:] if argv is None else argv
    if not {'-h', '--help'} & set(argv) and not [x for x in argv if not x.startswith('-')]:
        ap.error('zadej složku knihy (např. knihy/fronsberger-1564) a id stran, nebo --prehled / --zmeny')
    a = ap.parse_intermixed_args(argv)
    kniha = pathlib.Path(a.kniha)
    if not (kniha / 'strany').is_dir():
        ap.error(f'{kniha} není složka knihy (chybí podsložka strany)')
    vse = poradi(kniha)
    if a.prehled:
        ov, zmenene = [], []
        for i in vse:
            d = yaml_io.nacti_text((kniha / 'strany' / f'{i}.yaml').read_text(encoding='utf-8'))
            if d.get('overeno_clovekem'):
                (ov if stav_overeni(d)[0] else zmenene).append(i)
        print(f'Ověřeno člověkem: {len(ov)} z {len(vse)} stran')
        if ov:
            print(' '.join(ov))
        if zmenene:
            print(f'Označeno jako ověřené, ale obsah se od ověření změnil nebo chybí otisk: {len(zmenene)}')
            print(' '.join(zmenene))
        return
    if a.zmeny:
        zmeny(kniha, vse)
        return
    zrusit, kdo = a.zrusit, a.kdo
    if not a.strany:
        ap.error('zadej id stran (nebo rozsah od..do), případně --prehled / --zmeny')
    strany = rozbal(a.strany, vse)
    dnes = datetime.date.today().isoformat()
    for pid in strany:
        f = kniha / 'strany' / f'{pid}.yaml'
        t = f.read_bytes().decode('utf-8')
        if zrusit:
            t = nastav(t, 'overeno_clovekem', 'false')
            t = smaz(smaz(smaz(t, 'overeno_datum'), 'overeno_kdo'), 'overeno_otisk')
        else:
            stav = yaml_io.nacti_text(t).get('stav')
            if stav != 'zkontrolovano':
                print(f'{pid}: VAROVÁNÍ – stav je „{stav}“, ne „zkontrolovano“')
            t = nastav(t, 'overeno_clovekem', 'true')
            t = nastav(t, 'overeno_datum', f"'{dnes}'")
            if kdo:
                t = nastav(t, 'overeno_kdo', f"'{kdo}'")
            t = nastav(t, 'overeno_otisk', f"'{otisk_strany(yaml_io.nacti_text(t))}'")
        yaml_io.nacti_text(t)  # pojistka: soubor musí zůstat platný
        f.write_bytes(t.encode('utf-8'))
        print(f'{pid}: {"označení zrušeno" if zrusit else "ověřeno člověkem"}')


def strany_v_commitu(kniha):
    """Id stran knihy v posledním commitu (git ls-tree HEAD); None, pokud kniha není v gitu."""
    r = subprocess.run(['git', 'ls-tree', '-z', '--name-only', 'HEAD', '--', '.'],
                       cwd=kniha / 'strany', capture_output=True)
    if r.returncode:
        return None
    return [pathlib.PurePosixPath(x).stem for x in r.stdout.decode('utf-8').split('\0') if x.endswith('.yaml')]


def zmeny(kniha, vse):
    """Porovná ověřené strany s posledním commitem: odznačené, smazané a obsahově změněné."""
    v_commitu = strany_v_commitu(kniha)
    if v_commitu is None:
        sys.exit(f'{kniha}: nejde porovnat s posledním commitem (není v gitu nebo repozitář nemá commit)')
    nalez = 0
    for i in vse + sorted(set(v_commitu) - set(vse)):   # i strany smazané od posledního commitu
        f = kniha / 'strany' / f'{i}.yaml'
        r = subprocess.run(['git', 'show', f'HEAD:./{i}.yaml'], cwd=kniha / 'strany', capture_output=True)
        if r.returncode:
            continue  # v posledním commitu strana není
        try:
            puvodni = yaml_io.nacti_text(r.stdout.decode('utf-8'))
        except yaml.YAMLError:
            continue
        if not (isinstance(puvodni, dict) and puvodni.get('overeno_clovekem')):
            continue
        ted = yaml_io.nacti_text(f.read_text(encoding='utf-8')) if f.exists() else None
        if not isinstance(ted, dict):
            print(f'{i}: ověřená strana byla smazána nebo je nečitelná'); nalez += 1
        elif not ted.get('overeno_clovekem'):
            print(f'{i}: ověření bylo zrušeno (v posledním commitu byla strana ověřená)'); nalez += 1
        elif otisk_strany(ted) != otisk_strany(puvodni):
            print(f'{i}: obsah ověřené strany se oproti poslednímu commitu změnil'); nalez += 1
    print(f'— změn ověřených stran: {nalez}')
    sys.exit(1 if nalez else 0)


if __name__ == '__main__':
    main()
