"""Archiv – jednorázový import pro knihu burguen-1618 (Burguen, Geometria y traça, Valencie 1618), ponecháno jako vzor.
Spouští se z kořene projektu: python -I nastroje/archiv/import_burguen.py [--zkouska]

Vstup (mimo git):  raw/burguen_transkripce_ES.txt  – španělská transkripce po stranách PDF Gallica
                   raw/burguen_preklad_CZ.txt      – český překlad se stejnými značkami stran a řádky
                   raw/obrazky/str_NNN_obr_K_*.jpg  – výřezy vyobrazení
Výstup:            knihy/burguen-1618/strany/<id>.yaml, obrazky/<soubor>.jpg, zdroje/import_report.txt

Formát vstupu: „=== PDF str. N ===“ nebo „=== PDF str. N | Orig. fol. F ===“, pak řádky; řádek = odstavec tisku.
Řádky ES a CS si odpovídají 1 : 1 (kromě obrázků a poznámek). Zvláštní řádky:
 - „[Imagen: soubor]“ / „[Vyobrazení: soubor — popis]“ → blok obrazek,
 - „Poznámka překladatele: …“ (jen CS) → poznámka strany, značka [^n] na konec posledního textového bloku,
 - první řádek strany je často souhrnný popisek (opakuje nadpis níže nebo spojuje nadpisy střihů „A | B | C“) – vynechá se,
 - „[n] Název. kód | kód. — text“ (střihy) → nadpis úrovně 2 + odstavec; „[n] text“ (bez „ — “) → odstavec.
Španělské termíny v CS v kulatých závorkách „krátký plášť (ferreruelo)“ převede na {…} v podobě z tisku
(první výskyt na straně), další výskyty na téže straně odstraní. Co nenajde v originálu strany, nechá v závorce.

Id stran: předsádka = list [N] r/v počítaný od titulu (PDF 9 = [1] r → id `titul`, PDF 11 = [2] r → `p02r`),
listy se střihy = pořadí (PDF 63 = `001`, … PDF 298 = `236`; `list` = foliace v tisku podle transkripce),
skládané tabule zkoušky = `tab-01` … Pole `sken` = číslo strany PDF.
"""
import re, sys, pathlib, shutil, unicodedata
from collections import Counter

KOREN = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(KOREN / 'nastroje'))
from yaml_io import dump  # noqa: E402

RAW = KOREN / 'raw'
KNIHA = KOREN / 'knihy' / 'burguen-1618'
ZKOUSKA = '--zkouska' in sys.argv

MK = re.compile(r'^=== PDF str\. (\d+)(?: \| Orig\. fol\. ([^=]*?))? ===\s*$')
ARTEFAKTY = {'},{diagrams:[],is_landscape:false,notes_cz:', '}]}}'}

NADPIS_PRED = re.compile(r'^(GEOMETRIA, Y TRA|GEOMETRIE A |TASSA\.|ÚŘEDNÍ CENA|Fee de Erratas\.|Potvrzení tiskových|El Rey\.|Král\.|Priuilegio|AL ILLVSTRISSIMO|CANCION\.|AL LECTOR|Carta del examen|Declaracion de la|TABLA DE LAS|Tabla de traças|Traças extrauagantes|Examen hecho|Otros vestidos)')
NADPIS_TRATADO = re.compile(r'^Tratado ')


def parse(f):
    pages, cur = [], None
    for ln in (RAW / f).read_text(encoding='utf-8').splitlines():
        m = MK.match(ln)
        if m:
            fol = (m.group(2) or '').strip()
            cur = dict(pdf=int(m.group(1)), fol=fol if fol.isdigit() else '', lines=[])
            pages.append(cur)
            continue
        if cur is not None and ln.strip() and ln.strip() not in ARTEFAKTY:
            cur['lines'].append(ln.strip())
    return {p['pdf']: p for p in pages}


def bez_diakritiky(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')


def norm(w):
    w = bez_diakritiky(w.lower()).replace('ç', 'c').replace('z', 'c')
    w = w.translate(str.maketrans('jvyu', 'iibb'))   # i/j/y, u/v/b se v tisku střídají (vasquiña = basquiña, gauan = gabán)
    w = re.sub(r'(.)\1+', r'\1', w)
    return w


KOD = re.compile(r'^[bdiomqstvxgBDIOMQSTVXG✠ ]+\.?$')


def page_id(pdf, fol):
    if pdf <= 62:
        leaf, side = (pdf - 9) // 2 + 1, 'rv'[(pdf - 9) % 2]
        return ('titul' if pdf == 9 else f'p{leaf:02d}{side}'), f'[{leaf}] {side}', ('recto' if side == 'r' else 'verso')
    if pdf <= 298:
        return f'{pdf - 62:03d}', (fol or f'[{pdf - 62}]'), 'recto'
    return None


def main():
    es, cs = parse('burguen_transkripce_ES.txt'), parse('burguen_preklad_CZ.txt')
    assert sorted(es) == sorted(cs)
    report, nezavorky, nalezeno = [], Counter(), Counter()
    tabule = sorted(p for p in es if p > 298)
    strany_dir = KNIHA / 'strany'
    if not ZKOUSKA:
        strany_dir.mkdir(parents=True, exist_ok=True)
    for pdf in sorted(es):
        a, b = es[pdf], cs[pdf]
        pi = page_id(pdf, a['fol'])
        if pi:
            pid, lst, strana = pi
        else:
            k = tabule.index(pdf) + 1
            pid, lst, strana = f'tab-{k:02d}', f'tabule {k}', 'recto'
        la = [l for l in a['lines']]
        lb = [l for l in b['lines'] if not l.startswith('Poznámka překladatele')]
        notes = [re.sub(r'^Poznámka překladatele:\s*', '', l) for l in b['lines'] if l.startswith('Poznámka překladatele')]
        ia = [l for l in la if l.startswith('[Imagen')]
        ib = [l for l in lb if l.startswith('[Vyobrazení')]
        ta = [l for l in la if not l.startswith('[Imagen')]
        tb = [l for l in lb if not l.startswith('[Vyobrazení')]
        if len(ta) != len(tb) or len(ia) != len(ib):
            # zbytek technického záznamu na str. 59 apod. – nahlásit, párovat po řádcích s přebytkem na konec
            report.append(f'{pid} (PDF {pdf}): nesouhlasí počet řádků ES {len(ta)} / CS {len(tb)}, obrázky {len(ia)}/{len(ib)}')
        polozky = any(re.match(r'^\[\d+\] ', l) for l in ta)
        strih = any(re.match(r'^\[\d+\] .* — ', l) for l in ta)
        # souhrnný první řádek
        drop0 = False
        if ta and (ta[0] in ta[1:] or (strih and pdf >= 63) or (' | ' in ta[0] and pdf < 63)):
            drop0 = True
        if pdf == 316:  # jediný střih bez [1]: první řádek je skutečný nadpis
            drop0 = False
        if drop0:
            ta, tb = ta[1:], tb[1:]
            report.append(f'{pid}: vynechán souhrnný 1. řádek „{a["lines"][0][:70]}“')
        bloky = []
        # obrázky jdou v pořadí podle ES (obvykle hned za nadpisem / na začátku)
        obr_bloky = []
        for x, y in zip(ia, ib):
            soubor = re.match(r'^\[Imagen:\s*([^\]\s]+)', x).group(1)
            m = re.match(r'^\[Vyobrazení:\s*([^\]—]+?)\s*(?:—\s*(.*))?\]$', y)
            popis = (m.group(2) or '').strip() if m else y
            if m and m.group(1).strip() != soubor:
                report.append(f'{pid}: obrázek ES {soubor} ≠ CS {m.group(1).strip()}')
            obr_bloky.append(dict(typ='obrazek', soubor=soubor, popis=popis))
            src = RAW / 'obrazky' / soubor
            if not src.exists():
                report.append(f'{pid}: chybí soubor obrázku {soubor}')
            elif not ZKOUSKA:
                shutil.copy2(src, KNIHA / 'obrazky' / soubor)
        # kde v ES stojí obrázky: před kolikátým textovým řádkem
        pozice, t_i = [], 0
        seq = a['lines'][1:] if drop0 else a['lines']
        for l in seq:
            if l.startswith('[Imagen'):
                pozice.append(t_i)
            else:
                t_i += 1
        text_bloky = []
        for i in range(max(len(ta), len(tb))):
            x = ta[i] if i < len(ta) else ''
            y = tb[i] if i < len(tb) else ''
            mx, my = re.match(r'^\[\d+\]\s*', x), re.match(r'^\[\d+\]\s*', y)
            x2, y2 = x[mx.end():] if mx else x, y[my.end():] if my else y
            if mx and ' — ' in x2:
                hx, bx = x2.split(' — ', 1)
                hy, by = (y2.split(' — ', 1) + [''])[:2] if ' — ' in y2 else (y2, '')
                text_bloky.append([dict(typ='nadpis', uroven=2, de=hx.strip(), cs=hy.strip()),
                                   dict(typ='odstavec', de=bx.strip(), cs=by.strip())])
                continue
            typ, uroven = 'odstavec', None
            if pdf < 63 or pdf in (276, 277, 298) or pdf >= 299:
                if NADPIS_PRED.match(x) and len(x) < 260:
                    typ, uroven = 'nadpis', 1
                elif NADPIS_TRATADO.match(x) and len(x) < 260:
                    typ, uroven = 'nadpis', 2
            if i == 0 and typ == 'odstavec' and ((63 <= pdf <= 275 and not strih) or pdf == 316) \
                    and len(x) < 200 and re.match(r'^[A-ZÇÑ]', x):
                typ, uroven = 'nadpis', 2   # jediný střih na straně: první řádek je jeho nadpis
            if 278 <= pdf <= 298 and i == 0 and not mx and polozky:
                typ, uroven = 'nadpis', 2
            blk = dict(typ=typ)
            if uroven:
                blk['uroven'] = uroven
            blk['de'], blk['cs'] = x2, y2
            if not x2 or not y2:
                blk['zarovnat'] = True
            text_bloky.append([blk])
        # složit: obrázky na své pozice
        vlozeno = 0
        for k, tb_ in enumerate(text_bloky + [[]]):
            while vlozeno < len(obr_bloky) and (vlozeno >= len(pozice) or pozice[vlozeno] <= k):
                bloky.append(obr_bloky[vlozeno]); vlozeno += 1
            bloky.extend(tb_)
        # španělské termíny v CS: (term) → {term}
        es_tok = re.findall(r"[A-Za-zÀ-ÿçÇñÑ]+", ' '.join(b_.get('de', '') for b_ in bloky))
        es_norm = [norm(t) for t in es_tok]
        videno = set()

        def najdi(fr):
            ws = re.findall(r"[A-Za-zÀ-ÿçÇñÑ]+", fr)
            if not ws or KOD.match(fr):
                return None
            nw = [norm(w) for w in ws]
            for s in range(len(es_norm) - len(nw) + 1):
                if es_norm[s:s + len(nw)] == nw:
                    return ' '.join(es_tok[s:s + len(nw)])
            return None

        def zamen(text):
            def f(m):
                fr = m.group(1)
                orig = najdi(fr)
                if not orig:
                    nezavorky[fr] += 1
                    return m.group(0)
                nalezeno[fr] += 1
                key = norm(orig)
                if key in videno:
                    return ''
                videno.add(key)
                return ' {' + orig + '}'
            return re.sub(r' \(([^()\d=;,]{2,40})\)', f, text)

        for b_ in bloky:
            if b_.get('cs') and b_['typ'] != 'obrazek':
                b_['cs'] = zamen(b_['cs'])
        poz = []
        if notes:
            posl = [b_ for b_ in bloky if b_['typ'] != 'obrazek' and b_.get('cs')]
            cil = posl[-1] if posl else None
            for n, t in enumerate(notes, 1):
                poz.append(dict(n=n, text=t))
                if cil is not None:
                    cil['cs'] = cil['cs'].rstrip() + f'[^{n}]'
                else:
                    report.append(f'{pid}: poznámka bez textového bloku')
        if bloky and bloky[0]['typ'] == 'odstavec' and pdf not in (9,) and re.match(r'^[a-zçñ]', bloky[0].get('de', '')):
            bloky[0] = dict(typ='odstavec', pokracovani=True, **{k: v for k, v in bloky[0].items() if k != 'typ'})
        d = dict(id=pid, list=lst, strana=strana, sken=pdf, stav='prelozeno', overeno_clovekem=False, bloky=bloky)
        if poz:
            d['poznamky'] = poz
        if not ZKOUSKA:
            dump(d, strany_dir / f'{pid}.yaml')
    report.append('')
    report.append('Termíny v závorkách CS převedené na {…} (počet výskytů):')
    report += [f'  {k}: {v}' for k, v in nalezeno.most_common()]
    report.append('')
    report.append('Závorky CS ponechané (nenalezeny v originálu strany):')
    report += [f'  {k}: {v}' for k, v in nezavorky.most_common()]
    out = '\n'.join(report) + '\n'
    if ZKOUSKA:
        print(out[:6000])
    else:
        (KNIHA / 'zdroje').mkdir(exist_ok=True)
        (KNIHA / 'zdroje' / 'import_report.txt').write_text(out, encoding='utf-8', newline='\n')
        print(f'{len(es)} stran, zpráva: knihy/burguen-1618/zdroje/import_report.txt')


if __name__ == '__main__':
    main()
