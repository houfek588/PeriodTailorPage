"""Archiv – jednorázový import pro knihu garsault-1769 (Garsault, Art du tailleur, Paříž 1769), ponecháno jako vzor.
Spouští se z kořene projektu: python -I nastroje/archiv/import_garsault.py [--zkouska]

Vstup (mimo git):  raw/garsault_transkripce_FR.txt – francouzská transkripce po stranách tisku
                   raw/garsault_preklad_CZ.txt     – český překlad se stejnými značkami stran a řádky
                   raw/obrazky/Planche_NN_PDF_str_P.jpg, 00_Titulni_list_1769.jpg
                   raw/Art_du_tailleur.pdf         – sken BnF/Gallica (103 stran: 1–2 průvodní listy Gallica)
Výstup:            knihy/garsault-1769/strany/<id>.yaml, obrazky/*.jpg, zdroje/import_report.txt

Formát vstupu: „ORIGINÁLNÍ STRANA: N (PDF str. P)“ mezi řádky „=====“, pak řádky; řádek = odstavec tisku, FR a CS 1 : 1.
 - první řádek strany, za nímž je prázdný řádek, je souhrnný popisek: vynechá se, pokud se nadpis opakuje níže,
   jinak je to nadpis části na začátku strany (úroveň 1),
 - „[Poznámka: …]“ (jen CS) → poznámka strany, značka [^n] na konec posledního textového bloku,
 - „[MARGINÁLIE] text“ → marginálie tisku: odkaz na tabuli/obrázek zůstává v hranatých závorkách na začátku odstavce
   (u nadpisu na konci), ostatní marginálie jsou nadpisy úrovně 3; hvězdičky poznámek pod čarou (*) → (∗),
 - po sobě jdoucí krátké položky „a, …“, „N°. 2, …“, „Fig. I. …“, „1. …“ → blok seznam,
 - nadpisy: kapitoly a části → úroveň 1, verzálky a články z obsahu → úroveň 2.
Francouzské termíny v CS v závorkách „(*culotte*)“, „(culotte)“ převede na {…} v podobě z tisku (první výskyt na
straně), další výskyty na téže straně odstraní. Co nenajde v originálu strany, nechá v závorce.

Id stran: `titul` (PDF 5), `001`–`060` = strana tisku (PDF 7–66), `obsah` (PDF 67), tabule `tab-01`–`tab-16`
(PDF 69–99, liché; tabule 16 je svázána před tabulí 15). Pole `sken` = číslo strany PDF; Gallica f = sken − 2.
"""
import re, sys, pathlib, shutil, unicodedata
from collections import Counter

KOREN = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(KOREN / 'nastroje'))
from yaml_io import dump  # noqa: E402

RAW = KOREN / 'raw'
KNIHA = KOREN / 'knihy' / 'garsault-1769'
ZKOUSKA = '--zkouska' in sys.argv

MK = re.compile(r'^ORIGINÁLNÍ STRANA: (.*?)(?: \(PDF (?:str|p)\. (\d+)\))?\s*$')
TABULE = re.compile(r'^(?:Planche|Tabule) (\d+) \(PDF (?:str|p)\. (\d+)\): (?:Planche|Tabule) \d+ — (.*?)(?:\s+\[soubor: ([^\]]+)\])?$')
RIMSKE = ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII', 'XIII', 'XIV', 'XV', 'XVI']

UROVEN1 = re.compile(r"^(AVANT-PROPOS|CHAPITRE|CHAP\.|LES CULOTTES DE PEAU|LE TAILLEUR DE CORPS|L'ART DE LA COUTURIERE|"
                     r"DE LA MARCHANDE DE MODES|EXPLICATION DES FIGURES|TABLE DES CHAPITRES|ART DU TAILLEUR)")
ODKAZ = re.compile(r'^(PLANCHE|Planche|Pl\.|Figure|Fig\.|FIG\.)\s*[\dIVXLC]', re.I)
ODKAZ_CS = re.compile(r'^(TABULE|Tabule|Tab\.|Obr\.|OBR\.)\s*[\dIVXLC]', re.I)
POLOZKA = re.compile(r"^(?:[A-Za-z]{1,3}(?: [a-z]{1,2})?,|N°\.? ?[\dIVXL]+[,.]|Č\. ?[\dIVXL]+[,.]|Fig\. [\dIVXL]+\.|Obr\. [\dIVXL]+\.|\d+\.|\d+,) ")


def parse(f):
    pages, tabule, cur = {}, [], None
    lines = (RAW / f).read_text(encoding='utf-8').splitlines()
    for i, ln in enumerate(lines):
        m = MK.match(ln)
        if m:
            cur = dict(nazev=m.group(1).strip(), pdf=int(m.group(2)) if m.group(2) else None, raw=[])
            pages[cur['nazev']] = cur
            continue
        if ln.startswith('====='):
            continue
        if re.match(r'^(PLANCHES|TABULE) I–XVI', ln):
            cur = None
            continue
        t = TABULE.match(ln.strip())
        if t:
            tabule.append(dict(n=int(t.group(1)), pdf=int(t.group(2)), titul=t.group(3).strip(), soubor=t.group(4)))
            continue
        if cur is not None:
            # hvězdičky poznámek pod čarou tisku: (*) → (∗), aby se nepletly s kurzívou
            cur['raw'].append(re.sub(r'\((\*+)\)', lambda m: '(' + '∗' * len(m.group(1)) + ')', ln.rstrip()))
    for p in pages.values():
        r = p['raw']
        while r and not r[0].strip():
            r.pop(0)
        while r and not r[-1].strip():
            r.pop()
        p['souhrn'] = r[0].strip() if len(r) > 1 and not r[1].strip() else None
        p['lines'] = [x.strip() for x in (r[2:] if p['souhrn'] else r) if x.strip()]
    return pages, tabule


def bez_diakritiky(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')


def norm(w):
    w = bez_diakritiky(w.lower()).replace('œ', 'oe').replace('æ', 'ae')
    w = re.sub(r'(.)\1+', r'\1', w)
    return w


def klic(s):
    """Porovnání nadpisů: jen písmena, bez diakritiky a velikosti."""
    return re.sub(r'[^a-z]', '', bez_diakritiky(s.lower().replace('&', 'et')))


def page_id(nazev, pdf):
    if nazev.startswith('Titul'):
        return 'titul', 'titulní list'
    if nazev.startswith('Obsah'):
        return 'obsah', 'obsah'
    n = int(nazev)
    return f'{n:03d}', ('[1]' if n == 1 else str(n))


def marginalie(x):
    """„[A] [B] text“ → ([štítky], text)."""
    st = []
    while True:
        m = re.match(r'^\[([^\[\]]+)\]\s*', x)
        if not m:
            return st, x
        st.append(m.group(1).strip())
        x = x[m.end():]


def je_nadpis_verzalky(x):
    pis = [c for c in x if c.isalpha()]
    return len(x) < 90 and len(pis) >= 3 and sum(c.isupper() for c in pis) / len(pis) > 0.8


def main():
    fr, tab_fr = parse('garsault_transkripce_FR.txt')
    cs, tab_cs = parse('garsault_preklad_CZ.txt')
    assert list(fr) == list(cs), 'strany FR a CS se liší'
    obsah_klice = set()
    for l in fr['Obsah']['lines']:
        t = re.sub(r'\s+—\s+(Page )?\d+\.?$|\s+—\s+Ibid\.?$', '', l)
        t = re.sub(r'^(CHAP(ITRE|\.)\s+[IVXL]+\.?|CHAPITRE PREMIER\.)\s*', '', t)
        if len(t) < 120:
            obsah_klice.add(klic(t)[:28])
    report, nezavorky, nalezeno = [], Counter(), Counter()
    strany_dir = KNIHA / 'strany'
    if not ZKOUSKA:
        for d in (strany_dir, KNIHA / 'obrazky', KNIHA / 'zdroje'):
            d.mkdir(parents=True, exist_ok=True)

    for nazev in fr:
        a, b = fr[nazev], cs[nazev]
        pid, lst = page_id(nazev, a['pdf'])
        la = list(a['lines'])
        lb = [l for l in b['lines'] if not l.startswith('[Poznámka')]
        notes = [re.sub(r'^\[Poznámka:\s*|\]$', '', l) for l in b['lines'] if l.startswith('[Poznámka')]
        if len(la) != len(lb):
            report.append(f'{pid}: nesouhlasí počet řádků FR {len(la)} / CS {len(lb)}')
        # souhrnný řádek: opakuje-li se v textu, zahodit, jinak je to nadpis části na začátku strany
        if a['souhrn']:
            sk = klic(a['souhrn'].split(' — ')[0])[:24]
            if any(klic(l).startswith(sk) or sk.startswith(klic(l)[:24]) for l in la if klic(l)):
                report.append(f'{pid}: vynechán souhrnný řádek „{a["souhrn"][:60]}“')
            else:
                la.insert(0, a['souhrn'])
                lb.insert(0, b['souhrn'] or '')
                report.append(f'{pid}: souhrnný řádek ponechán jako nadpis „{a["souhrn"][:60]}“')
        bloky, i = [], 0
        while i < max(len(la), len(lb)):
            x = la[i] if i < len(la) else ''
            y = lb[i] if i < len(lb) else ''
            sx, x2 = marginalie(x)
            sy, y2 = marginalie(y)
            odkaz_x = [s for s in sx if ODKAZ.match(s)]
            text_x = [s for s in sx if not ODKAZ.match(s)]
            odkaz_y = [s for s in sy if ODKAZ_CS.match(s)]
            text_y = [s for s in sy if not ODKAZ_CS.match(s)]
            # „PLANCHE 5. — LE CRAN.“ v jednom štítku
            if len(sx) == 1 and ' — ' in sx[0] and len(sy) == 1 and ' — ' in sy[0]:
                px, qx = sx[0].split(' — ', 1)
                py, qy = sy[0].split(' — ', 1)
                odkaz_x, text_x, odkaz_y, text_y = [px], [qx], [py], [qy]
            if len(text_x) != len(text_y) or len(odkaz_x) != len(odkaz_y):
                report.append(f'{pid}: marginálie FR {sx} / CS {sy} nesouhlasí – ponechány v textu')
                text_x = text_y = odkaz_x = odkaz_y = []
                x2, y2 = x, y
            for tx, ty in zip(text_x, text_y):
                bloky.append(dict(typ='nadpis', uroven=3, de=tx, cs=ty))
            # nadpisy
            typ, uroven = 'odstavec', None
            kx = klic(x2)
            if UROVEN1.match(x2) and len(x2) < 140:
                typ, uroven = 'nadpis', 1
            elif len(x2) < 120 and not POLOZKA.match(x2) and (je_nadpis_verzalky(x2) or (kx and kx[:28] in obsah_klice)) \
                    and not re.search(r'[;:]\s', x2) and pid != 'obsah':
                typ, uroven = 'nadpis', 2
            if pid == 'obsah' and typ == 'nadpis' and not x2.startswith('TABLE'):
                typ, uroven = 'odstavec', None
            # kapitola na dvou řádcích: „CHAPITRE II.“ + „L'Art du Tailleur…“ → jeden nadpis
            if typ == 'nadpis' and uroven == 1 and re.match(r'^(CHAPITRE [IVXL]+|CHAPITRE PREMIER)\.?$', x2) \
                    and i + 1 < len(la) and len(la[i + 1]) < 120 and not la[i + 1].startswith('['):
                x2 = f'{x2} {la[i + 1]}'
                y2 = f'{y2} {lb[i + 1] if i + 1 < len(lb) else ""}'.strip()
                i += 1
            # odkaz na tabuli z okraje sazby: [Planche 5.] na začátek odstavce, u nadpisu na konec
            if odkaz_x:
                ox, oy = ' '.join(f'[{o}]' for o in odkaz_x), ' '.join(f'[{o}]' for o in odkaz_y)
                if typ == 'nadpis':
                    x2, y2 = f'{x2} {ox}', f'{y2} {oy}'
                else:
                    x2 = ox + (' ' + x2 if x2 else '')
                    y2 = oy + (' ' + y2 if y2 else '')
            blk = dict(typ=typ)
            if uroven:
                blk['uroven'] = uroven
            blk['de'], blk['cs'] = x2, y2
            if not x2 or not y2:
                blk['zarovnat'] = True
            bloky.append(blk)
            i += 1
        # seznamy: ≥ 2 po sobě jdoucí krátké položky
        sl, k = [], 0
        while k < len(bloky):
            j = k
            while j < len(bloky) and bloky[j]['typ'] == 'odstavec' and len(bloky[j]['de']) < 200 \
                    and POLOZKA.match(bloky[j]['de']) and not bloky[j]['de'].startswith('['):
                j += 1
            if j - k >= 2:
                sl.append(dict(typ='seznam', de=[b_['de'] for b_ in bloky[k:j]], cs=[b_['cs'] for b_ in bloky[k:j]]))
                k = j
            else:
                sl.append(bloky[k])
                k += 1
        bloky = sl
        # francouzské termíny v CS: (*term*) / (term) → {term}
        fr_tok = re.findall(r"[A-Za-zÀ-ÿœŒ]+", ' '.join(' '.join(b_['de']) if isinstance(b_['de'], list) else b_['de'] for b_ in bloky))
        fr_norm = [norm(t) for t in fr_tok]
        videno = set()

        def najdi(t):
            ws = re.findall(r"[A-Za-zÀ-ÿœŒ]+", t)
            if not ws:
                return None
            nw = [norm(w) for w in ws]
            for s in range(len(fr_norm) - len(nw) + 1):
                if fr_norm[s:s + len(nw)] == nw:
                    return ' '.join(fr_tok[s:s + len(nw)]) if "'" not in t else t
            return None

        def zamen(text):
            def f(m):
                t = m.group(1).strip('*').strip()
                orig = najdi(t)
                if not orig:
                    nezavorky[t] += 1
                    return m.group(0)
                nalezeno[t] += 1
                key = norm(orig)
                if key in videno:
                    return ''
                videno.add(key)
                return ' {' + orig + '}'
            return re.sub(r" \((\*?[^()\d=;,*]{2,45}\*?)\)", f, text)

        for b_ in bloky:
            if b_['typ'] == 'seznam':
                b_['cs'] = [zamen(c) for c in b_['cs']]
            elif b_.get('cs'):
                b_['cs'] = zamen(b_['cs'])
        poz = []
        if notes:
            cil = next((b_ for b_ in reversed(bloky) if b_['typ'] in ('odstavec', 'nadpis') and b_.get('cs')), None)
            for n, t in enumerate(notes, 1):
                poz.append(dict(n=n, text=t))
                if cil is not None:
                    cil['cs'] = cil['cs'].rstrip() + f'[^{n}]'
                else:
                    report.append(f'{pid}: poznámka bez textového bloku')
        if bloky and bloky[0]['typ'] == 'odstavec' and re.match(r'^[a-zàâçéèêëîïôûù]', bloky[0].get('de', '')):
            bloky[0] = dict(typ='odstavec', pokracovani=True, **{k_: v for k_, v in bloky[0].items() if k_ != 'typ'})
        d = dict(id=pid, list=lst, strana='recto' if a['pdf'] % 2 else 'verso', sken=a['pdf'], stav='prelozeno',
                 overeno_clovekem=False, bloky=bloky)
        if poz:
            d['poznamky'] = poz
        if not ZKOUSKA:
            dump(d, strany_dir / f'{pid}.yaml')

    # tabule
    assert [t['n'] for t in tab_fr] == [t['n'] for t in tab_cs]
    for t, u in zip(tab_fr, tab_cs):
        soubor = u.get('soubor') or f"Planche_{t['n']:02d}_PDF_str_{t['pdf']}.jpg"
        cil = f"tabule-{t['n']:02d}.jpg"
        if not (RAW / 'obrazky' / soubor).exists():
            report.append(f"tab-{t['n']:02d}: chybí soubor {soubor}")
        elif not ZKOUSKA:
            shutil.copy2(RAW / 'obrazky' / soubor, KNIHA / 'obrazky' / cil)
        r = RIMSKE[t['n']]
        d = dict(id=f"tab-{t['n']:02d}", list=f"tabule {r}", strana='recto', sken=t['pdf'], stav='prelozeno',
                 overeno_clovekem=False, bloky=[
                     dict(typ='nadpis', uroven=1, de=f'Pl. {r}.', cs=f'Tabule {r}.'),
                     dict(typ='obrazek', soubor=cil, popis=f"{u['titul']}. Vlevo dole signováno „De Garsault, inv.“"),
                 ])
        if not ZKOUSKA:
            dump(d, strany_dir / f"tab-{t['n']:02d}.yaml")
    if not ZKOUSKA and (RAW / 'obrazky' / '00_Titulni_list_1769.jpg').exists():
        shutil.copy2(RAW / 'obrazky' / '00_Titulni_list_1769.jpg', KNIHA / 'obrazky' / 'titulni-list.jpg')

    report.append('')
    report.append('Termíny v závorkách CS převedené na {…} (počet výskytů):')
    report += [f'  {k}: {v}' for k, v in nalezeno.most_common()]
    report.append('')
    report.append('Závorky CS ponechané (nenalezeny v originálu strany):')
    report += [f'  {k}: {v}' for k, v in nezavorky.most_common()]
    out = '\n'.join(report) + '\n'
    if ZKOUSKA:
        print(out[:8000])
    else:
        (KNIHA / 'zdroje' / 'import_report.txt').write_text(out, encoding='utf-8', newline='\n')
        print(f'{len(fr)} stran + {len(tab_fr)} tabulí, zpráva: knihy/garsault-1769/zdroje/import_report.txt')


if __name__ == '__main__':
    main()
