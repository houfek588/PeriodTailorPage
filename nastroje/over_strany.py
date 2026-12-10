"""Kontrola datových souborů stran (struktura, párování, poznámky, terminologie).

Použití:
  python -I nastroje/over_strany.py knihy/fronsberger-1564            # všechny strany
  python -I nastroje/over_strany.py knihy/fronsberger-1564 018r 018v  # vybrané
  … --prisne   # u stran se stavem prelozeno/zkontrolovano hlásí i varování terminologie;
                 chybějící dřevoryt (drevorez-*.jpg) je CHYBA místo varování
Terminologie: zakázaný výraz (`nepouzivat`) se hlásí jen v bloku, jehož originál obsahuje tvar téhož hesla
(nebo na heslo ukazuje {Termín}) – „desátník“ je chyba u Rottmeister (rotmistr), ne u Corporal (desátník).
Ověřené strany (overeno_clovekem: true) jsou chráněné otiskem obsahu (overeno_otisk, nastroje/overeni.py):
každá změna textu, poznámek nebo obrázků ověřené strany je CHYBA, dokud ji člověk znovu neověří.
Výstup: CHYBA = musí se opravit; VAROVÁNÍ = zkontroluj.
"""
import argparse, re, sys, pathlib

KOREN = pathlib.Path(__file__).resolve().parent.parent
if str(KOREN) not in sys.path:
    sys.path.insert(0, str(KOREN))
from nastroje import build, glosar_io, yaml_io
from nastroje.overeni import stav_overeni

TYPY = {'nadpis', 'odstavec', 'seznam', 'verse', 'obrazek', 'tabulka'}
STAVY = {'chybi_original', 'chybi_preklad', 'castecne', 'prelozeno', 'zkontrolovano'}
MAX_OBRAZEK_KB = 500
VYCHOZI_JAZYK = getattr(build, 'VYCHOZI_JAZYK', 'de')   # jazyk knihy bez pole `jazyk` v kniha.yaml
# Typické chyby OCR v originále podle jazyka knihy: (regulární výraz, text varování). Kontrolují se jen u OCR,
# ne u ručního přepisu (kniha se složkou zdroje/dta). Jazyk bez záznamu se nekontroluje – přidej řádek.
OCR_PODEZRELE = {
    'de': (re.compile(r'\bf(oll|ift|ein)\b'), 'v de možná chyba OCR (foll/ift/fein)'),
    'it': (re.compile(r'\bf(i|e|ono|opra|ua|ue|econdo)\b|ſ'),
           'v originále možná chyba OCR (ſ čtené jako f: fi/fe/fono/fopra/fua… nebo nepřevedené ſ)'),
}


def text_of(v):
    if v is None:
        return ''
    if isinstance(v, list):
        return ' '.join(text_of(x) for x in v)
    return str(v)


def zkontroluj_knihu(kniha, ids=None, prisne=False, glosar_dir=None):
    """Zkontroluje YAML strany knihy. Vrací (pocet_stran, pocet_chyb, pocet_varovani, zpravy).

    glosar_dir = sdílený glosář; výchozí <kořen projektu>/glosar podle umístění knihy (glosar_io.nacti_glosar).
    """
    kniha = pathlib.Path(kniha)
    jazyk = yaml_io.nacti(kniha / 'kniha.yaml', {}).get('jazyk') or VYCHOZI_JAZYK
    glos = glosar_io.nacti_glosar(kniha, jazyk=jazyk, glosar_dir=glosar_dir)
    zakaz = [(re.compile(r'\b' + re.escape(x) + r'\b', re.I), h['id'], h['cs'])
             for h in glos['hesla'] for x in h.get('nepouzivat', [])]
    ji = build.jazyk_info(jazyk)
    norm = ji['norm']
    de_map, _ = build.mapa_tvaru(glos, norm, ji['koncovky'])
    max_slov = max([len(re.findall(r'\w+', str(v))) for h in glos['hesla'] for v in h['de']] + [1])

    def pojmy_bloku(orig, cs):  # heslo → tvar z originálu (nebo {Termín}), k němuž se zákaz vztahuje
        pojmy = build.hesla_v_originalu(build.plain(orig), de_map, norm, max_slov)
        for m in re.finditer(r'\{([^}]*)\}', cs):
            hid = glosar_io.heslo_znacky(m.group(1), de_map, norm)
            if hid:
                pojmy.setdefault(hid, m.group(1))
        return pojmy
    files = [kniha / 'strany' / f'{i}.yaml' for i in ids] if ids else sorted((kniha / 'strany').glob('*.yaml'))
    ocr = None if (kniha / 'zdroje' / 'dta').exists() else OCR_PODEZRELE.get(jazyk)
    ids_stran = {x.stem for x in (kniha / 'strany').glob('*.yaml')}

    def odkazy(text):  # [[id strany|text]] – cíl musí existovat, text bez dalších značek
        chyby = []
        for m in re.finditer(r'\[\[([^|\]]*)\|([^\]]*)\]\]', text):
            if m.group(1) not in ids_stran:
                chyby.append(f'odkaz na neexistující stranu [[{m.group(1)}|…]]')
            if re.search(r'[{}]|\[\^', m.group(2)):
                chyby.append(f'v textu odkazu [[{m.group(1)}|…]] nesmí být {{Termín}} ani [^n]')
        if text.count('[[') != len(re.findall(r'\[\[[^|\]]*\|[^\]]*\]\]', text)):
            chyby.append('neúplná značka odkazu [[id|text]]')
        return chyby

    # u ručního přepisu (DTA) kontrola chyb OCR nedává smysl
    n_err = n_warn = 0
    zpravy = []
    for f in files:
        errs, warns = [], []
        try:
            d = yaml_io.nacti(f)
        except Exception as e:
            zpravy.append(f'{f.stem}: CHYBA YAML: {e}')
            n_err += 1
            continue
        if not isinstance(d, dict):
            zpravy.append(f'{f.stem}: CHYBA YAML: prázdný nebo neplatný kořenový objekt')
            n_err += 1
            continue
        if d.get('id') != f.stem:
            errs.append(f'id {d.get("id")} ≠ název souboru')
        if d.get('stav') not in STAVY:
            errs.append(f'neznámý stav {d.get("stav")}')
        ov = d.get('overeno_clovekem')
        if ov not in (True, False):
            errs.append('chybí nebo je neplatné pole overeno_clovekem (true/false)')
        elif ov and d.get('stav') != 'zkontrolovano':
            warns.append(f'overeno_clovekem: true, ale stav je {d.get("stav")}')
        elif ov and not d.get('overeno_datum'):
            warns.append('overeno_clovekem: true bez overeno_datum')
        if ov is True:
            chyba_overeni = stav_overeni(d)[1]
            if chyba_overeni:
                errs.append(chyba_overeni)
        elif d.get('overeno_otisk') or d.get('overeno_datum'):
            warns.append('strana není ověřená, ale má zbylé overeno_otisk / overeno_datum – smaž je (overeno_clovekem.py --zrusit)')
        sj = d.get('sken_jinde')
        if sj is not None and not (isinstance(sj, dict) and all(sj.get(k) for k in ('obrazek', 'strana', 'popis'))
                                   and '{sirka}' in str(sj.get('obrazek'))):
            errs.append('sken_jinde musí mít obrazek (s {sirka}), strana a popis')
        hotovo = d.get('stav') in ('prelozeno', 'zkontrolovano')
        refs = set()
        for k, b in enumerate(d.get('bloky') or [], 1):
            t = b.get('typ')
            if t not in TYPY:
                errs.append(f'blok {k}: neznámý typ {t}')
                continue
            if t == 'obrazek':
                soubor = str(b.get('soubor') or '').strip()
                if not soubor:
                    errs.append(f'blok {k}: obrázek bez názvu souboru')
                else:
                    obr_cesta = kniha / 'obrazky' / soubor
                    if not obr_cesta.exists():
                        if soubor.startswith('drevorez-') and not prisne:
                            warns.append(f'blok {k}: obrázek {soubor} zatím neexistuje (dřevoryt k doplnění)')
                        else:
                            errs.append(f'blok {k}: obrázek {soubor} neexistuje')
                    elif obr_cesta.stat().st_size > MAX_OBRAZEK_KB * 1024:
                        kb = obr_cesta.stat().st_size // 1024
                        warns.append(f'blok {k}: obrázek {soubor} má {kb} kB (> {MAX_OBRAZEK_KB} kB – zvaž optimalizuj_obrazky.py)')
                errs += [f'blok {k}: {x}' for x in odkazy(text_of(b.get('popis')))]
                if hotovo and not b.get('popis'):
                    warns.append(f'blok {k}: obrázek bez popisu')
                continue
            de = b.get('orig') if b.get('orig') is not None else b.get('de')
            cs = b.get('cs')
            if b.get('zarovnat'):
                (errs if hotovo and d['stav'] == 'zkontrolovano' else warns).append(f'blok {k}: zarovnat: true (nespárováno)')
            if hotovo and not cs:
                errs.append(f'blok {k}: chybí cs')
            if not de and d.get('stav') != 'chybi_original':
                errs.append(f'blok {k}: chybí originál (de/orig)')
            if t == 'nadpis' and b.get('uroven') not in (1, 2, 3):
                errs.append(f'blok {k}: nadpis bez úrovně 1–3')
            if t in ('seznam', 'verse', 'tabulka'):
                if de is not None and not isinstance(de, list) or cs is not None and not isinstance(cs, list):
                    errs.append(f'blok {k}: {t} musí mít de i cs jako seznam')
                elif de and cs and len(de) != len(cs):
                    warns.append(f'blok {k}: {t} má DE {len(de)} a CS {len(cs)} položek')
            ct = text_of(cs)
            errs += [f'blok {k}: {x}' for x in odkazy(ct)]
            refs |= {int(x) for x in re.findall(r'\[\^(\d+)\]', ct)}
            if re.search(r'\}\*', ct):
                errs.append(f'blok {k}: nevyřešená značka {{…}}* (poznámka)')
            if '...' in ct or ct.strip().startswith('…') or ct.strip().endswith('…'):
                warns.append(f'blok {k}: „...“/„…“ na hranici – pokračování má být pokracovani: true')
            if re.search(r'[*\\]', text_of(de)):
                warns.append(f'blok {k}: v de zůstalo * nebo \\')
            if de and cs and t == 'odstavec':
                r = len(re.sub(r'\[\[[^|\]]*\|([^\]]*)\]\]', r'\1', ct)) / max(1, len(text_of(de)))
                if r < 0.55 or r > 1.9:
                    warns.append(f'blok {k}: nepoměr délek CS/DE {r:.2f} – chybí nebo přebývá text?')
            if hotovo and (prisne or d['stav'] == 'zkontrolovano'):
                ct_bez = re.sub(r'\{[^}]*\}', ' ', ct)
                nalez = [(m, hid, spr) for rx, hid, spr in zakaz for m in [rx.search(ct_bez)] if m]
                pojmy = pojmy_bloku(de, ct) if nalez else {}
                for m, hid, spr in nalez:
                    if hid in pojmy:
                        warns.append(f'blok {k}: „{m.group(0)}“ → podle glosáře „{spr}“ (v originálu „{pojmy[hid]}“)')
            if ocr and ocr[0].search(text_of(de)):
                warns.append(f'blok {k}: {ocr[1]}')
        for n in d.get('poznamky') or []:
            errs += [f'poznámka {n.get("n")}: {x}' for x in odkazy(str(n.get('text') or ''))]
        notes = {int(n['n']) for n in d.get('poznamky') or []}
        if refs - notes:
            errs.append(f'odkaz na neexistující poznámku {sorted(refs - notes)}')
        if notes - refs:
            warns.append(f'poznámka bez odkazu v textu {sorted(notes - refs)}')
        for e in errs:
            zpravy.append(f'{f.stem}: CHYBA {e}')
        for w in warns:
            zpravy.append(f'{f.stem}: VAROVÁNÍ {w}')
        n_err += len(errs)
        n_warn += len(warns)
    return len(files), n_err, n_warn, zpravy


def main(argv=None):
    sys.stdout.reconfigure(encoding='utf-8')
    ap = argparse.ArgumentParser(description='Kontrola datových souborů stran knihy (CHYBA = oprav, VAROVÁNÍ = zkontroluj).')
    ap.add_argument('kniha', help='složka knihy, např. knihy/fronsberger-1564')
    ap.add_argument('strany', nargs='*', help='id stran ke kontrole (výchozí: všechny strany knihy)')
    ap.add_argument('--prisne', action='store_true',
                    help='varování terminologie i u stran ve stavu prelozeno; chybějící dřevoryt je CHYBA')
    argv = sys.argv[1:] if argv is None else argv
    if not {'-h', '--help'} & set(argv) and not [x for x in argv if not x.startswith('-')]:
        ap.error('zadej složku knihy (např. knihy/fronsberger-1564), případně i id stran')
    a = ap.parse_intermixed_args(argv)
    if not (pathlib.Path(a.kniha) / 'kniha.yaml').is_file():
        ap.error(f'{a.kniha} není složka knihy (chybí kniha.yaml)')
    n_files, n_err, n_warn, zpravy = zkontroluj_knihu(a.kniha, a.strany or None, prisne=a.prisne)
    for z in zpravy:
        print(z)
    print(f'— {n_files} stran, {n_err} chyb, {n_warn} varování')
    sys.exit(1 if n_err else 0)


if __name__ == '__main__':
    main()
