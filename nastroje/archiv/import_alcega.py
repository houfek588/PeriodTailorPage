"""Archiv – jednorázový import pro knihu alcega-1580 (Alcega, Libro de geometria, practica y traça, Madrid 1580).
Spouští se z kořene projektu: python -I nastroje/archiv/import_alcega.py [--zkouska]

Vstup (mimo git):  raw/alcega_transkripce_ES.txt  – španělská transkripce po stranách PDF (exemplář BNE R/7641)
                   raw/alcega_preklad_CZ.txt      – český překlad se stejnými značkami stran, řádky 1 : 1
                   raw/Alcega_Krejcovska_kniha_ES_CZ.docx – dvojjazyčná sazba se 136 výřezy střihových plánů
                                                    („Obr. str. N: popis“), obrázky ve správné orientaci
                   raw/skeny-alcega/s-NNN.jpg     – snímky stran z PDF (pdfimages -j, strana PDF = NNN + 1)
Výstup:            knihy/alcega-1580/strany/<id>.yaml, obrazky/, zdroje/import_report.txt

Formát vstupu: „STRANA N“ nebo „STRANA N (folio F)“ mezi řádky „=====“, pak odstavce oddělené řádky.
Zvláštní řádky:
 - „[Poznámka: …]“ (jen CS) → poznámka strany, značka [^n] na konec posledního textového bloku,
 - první řádek strany, který se na straně dál opakuje (souhrnný popisek), se vynechá,
 - tabulka: řádek „a | b | …“, pod ním „-----…“ a řádky „x | y | …“ → blok tabulka (první řádek = záhlaví),
 - nadpis střihu „Název. ✠ šifra |šíře|“ (případně „[1] … / [2] …“ pro dva střihy na straně) → nadpis úrovně 2;
   v CS se „(spotřeba: X; šířka látky: Y)“ převede na „(šifra = X | šíře = Y)“ jako u Burguena,
 - převodní řádky „… es tanto como …“ jdoucí za sebou → blok seznam.
Španělské termíny v CS v kulatých závorkách „plášť (capa)“ → {…} v podobě z tisku (první výskyt na straně).

Id stran = číslo strany PDF (001–190), `list` = foliace z tisku (dopočtená v hranatých závorkách), `sken` = strana PDF.
"""
import re, sys, io, json, pathlib, zipfile, unicodedata
from collections import Counter
from PIL import Image, ImageFilter

KOREN = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(KOREN / 'nastroje'))
from yaml_io import dump  # noqa: E402

RAW = KOREN / 'raw'
KNIHA = KOREN / 'knihy' / 'alcega-1580'
OBR = KNIHA / 'obrazky'
ZKOUSKA = '--zkouska' in sys.argv
SKEN_SIRKA, SKEN_Q = 1000, 62
TRACA_MAX, TRACA_Q = 1400, 72


def parse(f):
    t = (RAW / f).read_text(encoding='utf-8')
    parts = re.split(r'=+\nSTRANA (\d+)(?: \(folio (\d+)\))?[^\n]*\n=+\n', t)
    out = {}
    for i in range(1, len(parts), 3):
        out[int(parts[i])] = dict(fol=parts[i + 1] or '', lines=[l.strip() for l in parts[i + 2].split('\n') if l.strip()])
    return out


# folia, která přepis přečetl chybně (číslo na skenu ořezané): s. 67 „30“ a s. 71 „36“ jsou fol. 36 a 38
FOLIO_OPRAVY = {67: '[36]', 71: '[38]'}


def foliace(es):
    prev, last, res = None, 2, {}
    for n in sorted(es):
        f = es[n]['fol']
        if n in FOLIO_OPRAVY:
            side, fol, last = 'recto', FOLIO_OPRAVY[n], int(FOLIO_OPRAVY[n].strip('[]'))
        elif f:
            side, fol, last = 'recto', f, int(f)
        elif prev == 'recto':
            side, fol = 'verso', res[n - 1][0]
        else:
            last += 1
            side, fol = 'recto', f'[{last}]'
        prev = side
        res[n] = (fol, side)
    return res


def bez_diakritiky(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')


def norm(w):
    w = bez_diakritiky(w.lower()).replace('ç', 'c').replace('z', 'c')
    w = w.translate(str.maketrans('jyvu', 'iibb'))
    w = re.sub(r'^h', '', w)                       # herreruelo / erreruelo
    return re.sub(r'(.)\1+', r'\1', w)


def docx_obrazky():
    z = zipfile.ZipFile(RAW / 'Alcega_Krejcovska_kniha_ES_CZ.docx')
    x = z.read('word/document.xml').decode('utf-8')
    rel = z.read('word/_rels/document.xml.rels').decode('utf-8')
    rid = {a: b for a, b in re.findall(r'Id="(rId\d+)"[^>]*Target="(media/[^"]+)"', rel)}
    ev = [(m.start(), 'P', int(m.group(1))) for m in re.finditer(r'STRANA (\d+)', x)]
    ev += [(m.start(), 'I', rid[m.group(1)]) for m in re.finditer(r'r:embed="(rId\d+)"', x)]
    caps = [re.sub('<[^>]+>', '', m.group(0)) for m in
            re.finditer(r'<w:p[ >](?:(?!</w:p>).)*?Obr\. str\.(?:(?!</w:p>).)*</w:p>', x, flags=re.S)]
    page, res, k = 0, {}, 0
    for _, typ, v in sorted(ev):
        if typ == 'P':
            page = v
        else:
            cap = re.sub(r'^Obr\. str\. [\d.]+:\s*', '', caps[k]).strip()
            res.setdefault(page, []).append((v, cap))
            k += 1
    return z, res


def uloz_jpeg(im, cesta, q):
    im.save(cesta, 'JPEG', quality=q, progressive=True, optimize=True)


TAB_ODDEL = re.compile(r'^-{10,}$')
PREVOD = re.compile(r'\bes tanto como\b|\bes tanto, como\b|\bos tanto como\b')


def sifra(nadpis_es):
    """'Capa y ropilla de raxa. ✠ bbbbtt |btt|' → ('bbbbtt', 'btt')"""
    s = nadpis_es.split('✠', 1)[1] if '✠' in nadpis_es else re.sub(r'^.*?\.\s*', '', nadpis_es, count=1)
    casti = [c.strip().rstrip('.').strip() for c in s.split('|') if c.strip()]
    if len(casti) == 1 and ' ' in casti[0]:
        casti = casti[0].rsplit(' ', 1)
    return (casti + ['', ''])[:2]


def cs_nadpis(es_h, cs_h, report, pid):
    kod, sire = sifra(es_h)
    m = re.search(r'\s*\(spotřeba:\s*([^;()]*?);\s*šířka látky:\s*([^()]*?)\)\s*$', cs_h)
    if not m or not kod:
        report.append(f'{pid}: nadpis střihu bez převodu šifry: ES „{es_h}“ / CS „{cs_h}“')
        return cs_h
    f = lambda v: re.sub(r'(\d+) a (\d+/\d+)', r'\1 \2', v.strip())
    return cs_h[:m.start()] + f' ({kod} = {f(m.group(1))} | {sire} = {f(m.group(2))})'


def main():
    es, cs = parse('alcega_transkripce_ES.txt'), parse('alcega_preklad_CZ.txt')
    assert sorted(es) == sorted(cs)
    fol = foliace(es)
    z, obr = docx_obrazky()
    report, nezavorky, nalezeno = [], Counter(), Counter()
    if not ZKOUSKA:
        (KNIHA / 'strany').mkdir(parents=True, exist_ok=True)
        OBR.mkdir(parents=True, exist_ok=True)
    for n in sorted(es):
        pid = f'{n:03d}'
        la = list(es[n]['lines'])
        notes = [re.sub(r'^\[Poznámka:\s*', '', l).rstrip(']').strip() for l in cs[n]['lines'] if l.startswith('[Poznámka')]
        lb = [l for l in cs[n]['lines'] if not l.startswith('[Poznámka')]
        assert len(la) == len(lb), (n, len(la), len(lb))
        if la and la[0] in la[1:]:
            report.append(f'{pid}: vynechán souhrnný 1. řádek „{la[0][:70]}“')
            la, lb = la[1:], lb[1:]
        if n == 36 and len(la) > 1 and la[1].startswith('Por vna bara'):
            report.append(f'{pid}: vynechán souvislý přepis výkladu šifer (tentýž obsah je v tabulce)')
            del la[1], lb[1]
        bloky, i = [], 0
        strih = 37 <= n <= 172
        hl = []   # indexy nadpisů střihů v bloky
        while i < len(la):
            x, y = la[i], lb[i]
            # tabulka
            if ' | ' in x and i + 1 < len(la) and TAB_ODDEL.match(la[i + 1]):
                rx, ry = [[c.strip() for c in x.split('|')]], [[c.strip() for c in y.split('|')]]
                i += 2
                while i < len(la) and '|' in la[i]:
                    rx.append([c.strip() for c in la[i].split('|')])
                    ry.append([c.strip() for c in lb[i].split('|')])
                    i += 1
                bloky.append(dict(typ='tabulka', de=[r for r in rx], cs=[r for r in ry]))
                continue
            # převodní řádky
            if PREVOD.search(x) and len(x) < 330 and not x.startswith('Capitulo'):
                dx, dy = [], []
                while i < len(la) and PREVOD.search(la[i]) and len(la[i]) < 330 and not la[i].startswith('Capitulo'):
                    dx.append(la[i]); dy.append(lb[i]); i += 1
                bloky.append(dict(typ='seznam', de=dx, cs=dy))
                continue
            i += 1
            if '✠' in x or (strih and not bloky and len(x) < 220 and re.search(r'\|', x)):
                hx = [h.strip() for h in re.split(r'\s+/\s+(?=\[\d\])', x)]
                hy = [h.strip() for h in re.split(r'\s+/\s+(?=\[\d\])', y)]
                if len(hx) != len(hy):
                    hx, hy = [x], [y]
                for a, b in zip(hx, hy):
                    a, b = re.sub(r'^\[\d\]\s*', '', a), re.sub(r'^\[\d\]\s*', '', b)
                    hl.append(len(bloky))
                    bloky.append(dict(typ='nadpis', uroven=2, de=a, cs=cs_nadpis(a, b, report, pid)))
                continue
            if re.match(r'^(Declaracion|Capitulo|Tabla de)', x) and len(x) < 260:
                ur = 1 if (n in (1, 36, 173) and x.startswith('Declaracion')) else 2
                if n == 174 and x.startswith('Declaracion'):
                    ur = 3
                bloky.append(dict(typ='nadpis', uroven=ur, de=x, cs=y))
                continue
            mx, my = re.match(r'^\[(\d)\]\s*', x), re.match(r'^\[(\d)\]\s*', y)
            blk = dict(typ='odstavec', de=x[mx.end():] if mx else x, cs=y[my.end():] if my else y)
            if mx and len(hl) >= int(mx.group(1)):
                blk['_strih'] = int(mx.group(1))
            bloky.append(blk)
        # odstavce [1]/[2] za své nadpisy
        if len(hl) > 1 and any('_strih' in b for b in bloky):
            hlav = [bloky[k] for k in hl]
            ostatni = [b for k, b in enumerate(bloky) if k not in hl and '_strih' not in b]
            nove = []
            for j, h in enumerate(hlav, 1):
                nove.append(h)
                nove += [b for b in bloky if b.get('_strih') == j]
            bloky = nove + ostatni
            hl = [k for k, b in enumerate(bloky) if b in hlav]
        for b in bloky:
            b.pop('_strih', None)
        # obrázky
        ob = []
        for k, (media, cap) in enumerate(obr.get(n, []), 1):
            jmeno = ('mira-' if n == 1 else 'traca-') + pid + (f'-{k}' if len(obr[n]) > 1 else '') + '.jpg'
            if not ZKOUSKA:
                im = Image.open(io.BytesIO(z.read('word/' + media))).convert('L')
                if im.width > TRACA_MAX:
                    im = im.resize((TRACA_MAX, round(im.height * TRACA_MAX / im.width)), Image.LANCZOS)
                uloz_jpeg(im, OBR / jmeno, TRACA_Q)
            ob.append(dict(typ='obrazek', soubor=jmeno, popis=cap))
        if ob:
            if hl and len(hl) == len(ob):
                for h, o in sorted(zip(hl, ob), reverse=True):
                    bloky.insert(h + 1, o)
            elif hl:
                for o in reversed(ob):
                    bloky.insert(hl[0] + 1, o)
            else:   # str. 1: měřítko „esta raya“ za první odstavec
                k = next((j for j, b in enumerate(bloky) if b['typ'] == 'odstavec'), len(bloky) - 1)
                for o in reversed(ob):
                    bloky.insert(k + 1, o)
        # španělské termíny v CS
        es_tok = re.findall(r"[A-Za-zÀ-ÿçÇñÑ]+", ' '.join(b.get('de', '') for b in bloky if isinstance(b.get('de'), str)))
        es_norm = [norm(t) for t in es_tok]
        videno = set()

        def najdi(fr):
            ws = re.findall(r"[A-Za-zÀ-ÿçÇñÑ]+", fr)
            if not ws:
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
            return re.sub(r' \(([^()\d=;,|]{2,40})\)', f, text)

        for b in bloky:
            if b['typ'] in ('odstavec', 'nadpis'):
                b['cs'] = zamen(b['cs'])
            elif b['typ'] == 'seznam':
                b['cs'] = [zamen(c) for c in b['cs']]
        poz = []
        if notes:
            cil = next((b for b in reversed(bloky) if b['typ'] in ('odstavec', 'nadpis', 'seznam')), None)
            for k, t in enumerate(notes, 1):
                poz.append(dict(n=k, text=t))
                if cil is not None and cil['typ'] == 'seznam':
                    cil['cs'][-1] = cil['cs'][-1].rstrip() + f'[^{k}]'
                elif cil is not None:
                    cil['cs'] = cil['cs'].rstrip() + f'[^{k}]'
                else:
                    report.append(f'{pid}: poznámka bez textového bloku')
        if bloky and bloky[0]['typ'] == 'odstavec' and re.match(r'^[a-zçñ]', bloky[0]['de']):
            bloky[0] = dict(typ='odstavec', pokracovani=True, **{k: v for k, v in bloky[0].items() if k != 'typ'})
        lst, strana = fol[n]
        if lst.startswith('['):
            lst = f"{lst} {'r' if strana == 'recto' else 'v'}"   # dopočtená foliace: „[37] r“
        d = dict(id=pid, list=lst, strana=strana, sken=n, stav='prelozeno', overeno_clovekem=False, bloky=bloky)
        if poz:
            d['poznamky'] = poz
        if not ZKOUSKA:
            dump(d, KNIHA / 'strany' / f'{pid}.yaml')
            im = Image.open(RAW / 'skeny-alcega' / f's-{n - 1:03d}.jpg').convert('L').rotate(-90, expand=True)
            im = im.filter(ImageFilter.MedianFilter(3))
            im = im.resize((SKEN_SIRKA, round(im.height * SKEN_SIRKA / im.width)), Image.LANCZOS)
            uloz_jpeg(im, OBR / f'sken-{n:04d}.jpg', SKEN_Q)
    report += ['', 'Termíny v závorkách CS převedené na {…} (počet výskytů):']
    report += [f'  {k}: {v}' for k, v in nalezeno.most_common()]
    report += ['', 'Závorky CS ponechané (nenalezeny v originálu strany):']
    report += [f'  {k}: {v}' for k, v in nezavorky.most_common()]
    out = '\n'.join(report) + '\n'
    if ZKOUSKA:
        print(out[:5000])
    else:
        (KNIHA / 'zdroje').mkdir(exist_ok=True)
        (KNIHA / 'zdroje' / 'import_report.txt').write_text(out, encoding='utf-8', newline='\n')
        print(f'{len(es)} stran, zpráva: knihy/alcega-1580/zdroje/import_report.txt')


if __name__ == '__main__':
    main()
