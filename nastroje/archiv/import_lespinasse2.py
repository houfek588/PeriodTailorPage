"""Archiv – jednorázový import pro knihu lespinasse-1892 (René de Lespinasse, Les métiers et corporations de la ville
de Paris, II: Orfèvrerie, sculpture, mercerie, ouvriers en métaux, bâtiment et ameublement, Paříž 1892) – jen vybraná
textilní a příbuzná řemesla. Kopie nastroje/archiv/import_lespinasse.py (sv. III) s jinými konstantami.
Spouští se z kořene projektu: python -I nastroje/archiv/import_lespinasse2.py [--zkouska]

Vstup (mimo git):  raw/Les_métiers_et_corporations_de_[...]Lespinasse_René_bpt6k55440899.pdf (Gallica, 792 stran,
                   textová vrstva = OCR Gallica). Strana tisku N = strana PDF N + 12 (od s. 233 + 14, od s. 467 + 16 – vložené tabule); PDF 1–2 jsou průvodní listy Gallica,
                   PDF 5 = titulní list.
Výstup:            knihy/lespinasse-1892/strany/<id>.yaml (stav chybi_preklad – jen `de` z OCR), obrazky/sken-NNNN.png
                   (náhled 800 px, 4 odstíny šedi), raw/skeny-lespinasse2/sken-NNNN.png (plné rozlišení),
                   zdroje/import_report.txt.

Vybrané tituly: III tireurs d'or et d'argent (s. 68–80), VIII passementiers-boutonniers (143–161), IX brodeurs-
chasubliers (162–186), XII merciers (232–285 + tabule s erby `232a`), XIII ouvriers en draps d'or et d'argent (286–312),
XXVIII aiguilliers, aiguilletiers (554–563), XXIX épingliers (564–575), XXXVIII tapissiers (687–721). Id strany = číslo strany tisku.
"""
import re, sys, io, glob, pathlib, subprocess
from PIL import Image

KOREN = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(KOREN / 'nastroje'))
from yaml_io import dump  # noqa: E402

RAW = KOREN / 'raw'
KNIHA = KOREN / 'knihy' / 'lespinasse-1892'
SKENY = RAW / 'skeny-lespinasse2'
ZKOUSKA = '--zkouska' in sys.argv
POSUN = 12
# (od, do, posun): za s. 232 je vložena tabule s erby merciers (PDF 245–246), za s. 466 další (PDF 481–482).
ROZSAHY = [(68, 80, 12), (143, 186, 12), (232, 232, 12), (233, 312, 14), (554, 575, 16), (687, 721, 16)]
TABULE = [('232a', 'tabule u s. 232', 245)]   # erby cechu merciers (Carnavalet)
TITUL_PDF = 5
NAHLED_VYSKA, NAHLED_BARVY = 800, 4

RIMSKE = re.compile(r'^[IVXLC]{1,7}\.?$')
DATUM = re.compile(r'^\d{3,4}(?:[,.]\s*[^.]{0,40})?\.$')
KONEC_VETY = re.compile(r'[.:;!?»)]\s*$')
ZAHLAVI = re.compile(r"^(LES M[EÉ]TIERS DE PARIS\.?|[A-ZÀ-ÜŒÆ' ,.\-—]{4,80}\.)$")


def pdf_text(pdf):
    t = subprocess.run(['pdftotext', '-enc', 'UTF-8', str(pdf), '-'], capture_output=True).stdout.decode('utf-8', 'replace')
    return t.replace('\r\n', '\n').split('\f')


def cisti(s):
    s = re.sub(r'\s+', ' ', s).strip()
    s = s.replace('*', '∗').replace('\\', '/')
    return s


ZAHOD = re.compile(r"^(LES|M[EÉ]TIERS DE PARIS\.?|LES M[EÉ]TIERS DE PARIS\.?|(?:TROISI|QUATRI|CINQUI)[EÈ]ME PARTIE\.|ORF[EÈ]VRERIE, SCULPTURE, MERCERIE\.|"
                   r"OUVRIERS EN M[EÉ]TAUX\.|B[AÂ]TIMENT ET AMEUBLEMENT\.|IMPRIMERIE ?NATIONALE\.?|\d{1,3})$")
ZAHLAVI_REM = re.compile(r"^[A-ZÀ-ÜŒÆ'’ ,\-—]{4,70}\.$")   # živé záhlaví = název řemesla verzálkami


def bloky_strany(txt, cislo, report):
    """Hrubé členění strany z OCR Gallica: kusy oddělené ≥ 2 prázdnými řádky, řádky v kusu spojené; kus, který
    nekončí větou, se spojí s dalším. Poznámky pod čarou „(n) …“ jsou samostatné odstavce na konci."""
    txt = re.sub(r'-\n+(?=[a-zàâçéèêëîïôûùüœ])', '', txt.replace('\r', ''))       # rozdělená slova na konci řádku
    kusy = [[r.strip() for r in k.split('\n') if r.strip()] for k in re.split(r'\n{2,}', txt)]
    kusy = [k for k in kusy if k]
    # archová signatura na konci strany („III.“, „24“, „IMPRIMERIE NATIONALE.“)
    if kusy and re.match(r'^IMPRIMERIE ?NATIONALE', kusy[-1][-1]):
        kusy[-1].pop()
        while kusy and (not kusy[-1] or all(re.fullmatch(r'(?:[IVX]+\.?|\d{1,3})', r) for r in kusy[-1])):
            kusy.pop()
    # záhlaví: prvních pár kusů
    while kusy and len(kusy[0]) <= 2 and all(ZAHOD.match(r) or (ZAHLAVI_REM.match(r) and not r.startswith('TITRE')) for r in kusy[0]):
        kusy.pop(0)
    kusy = [[r for r in k if not ZAHOD.match(r)] for k in kusy]
    kusy = [k for k in kusy if k]
    bloky, telo, pozn, buf = [], [], [], []
    v_pozn = False
    for k in kusy:
        for r in k:
            if re.match(r'^\(\d{1,2}\)', r):
                v_pozn = True
            (pozn if v_pozn else telo).append(r)
        if not v_pozn:
            telo.append('')        # hranice kusu
    def flush(cil, typ='odstavec'):
        s = cisti(' '.join(buf))
        if s:
            cil.append(dict(typ=typ, de=s))
        buf.clear()
    i = 0
    while i < len(telo):
        r = telo[i]
        m = re.match(r'^TITRE ([IVXL]+)\.?$', r)
        if m:
            flush(bloky)
            j = i + 1
            while j < len(telo) and not telo[j]:
                j += 1
            nazev = telo[j] if j < len(telo) else ''
            bloky.append(dict(typ='nadpis', uroven=1, de=cisti(f'TITRE {m.group(1)}. {nazev}')))
            i = j + 1
            continue
        if RIMSKE.match(r) and not buf:
            flush(bloky)
            h = r.rstrip('.') + '.'
            j = i + 1
            while j < len(telo) and not telo[j]:
                j += 1
            if j < len(telo) and re.match(r'^\d{4}(, .{0,30})?\.?$', telo[j]):
                h += ' ' + telo[j]
                i = j
            bloky.append(dict(typ='nadpis', uroven=2, de=h))
            i += 1
            continue
        if r == '':
            if buf and KONEC_VETY.search(buf[-1]):
                flush(bloky)
        else:
            buf.append(r)
        i += 1
    flush(bloky)
    for r in pozn:
        if re.match(r'^\(\d{1,2}\)', r) and buf:
            flush(bloky)
        buf.append(r)
    flush(bloky)
    if bloky and bloky[0]['typ'] == 'odstavec' and re.match(r'^[a-zàâçéèêëîïôûùüœ]', bloky[0]['de']):
        bloky[0] = dict(typ='odstavec', pokracovani=True, de=bloky[0]['de'])
    for b in bloky:
        b['cs'] = ''
    return bloky


def nahled(pdf, pdf_str, cil_nahled, cil_plne):
    if not cil_plne.exists():
        tmp = SKENY / '_tmp'
        tmp.mkdir(exist_ok=True)
        subprocess.run(['pdfimages', '-f', str(pdf_str), '-l', str(pdf_str), '-png', str(pdf), str(tmp / 'i')],
                       capture_output=True)
        obr = sorted(tmp.glob('i-*.png'), key=lambda p: p.stat().st_size, reverse=True)
        Image.open(obr[0]).save(cil_plne, optimize=True)
        for p in tmp.glob('*'):
            p.unlink()
    im = Image.open(cil_plne).convert('L')
    w = round(im.width * NAHLED_VYSKA / im.height)
    im.resize((w, NAHLED_VYSKA), Image.LANCZOS).quantize(NAHLED_BARVY).save(cil_nahled, optimize=True)


def main():
    pdf = next(RAW.glob('Les_m*Lespinasse*bpt6k55440899.pdf'))
    stranky = pdf_text(pdf)
    report = []
    seznam = [('titul', 'titulní list', TITUL_PDF)]
    for od, do, posun in ROZSAHY:
        seznam += [(f'{n:03d}', str(n), n + posun) for n in range(od, do + 1)]
        if od == 232:
            seznam += TABULE
    if not ZKOUSKA:
        for d in (KNIHA / 'strany', KNIHA / 'obrazky', KNIHA / 'zdroje', SKENY):
            d.mkdir(parents=True, exist_ok=True)
    for pid, lst, pdf_str in seznam:
        txt = stranky[pdf_str - 1]
        cislo = int(lst) if lst.isdigit() else None
        if pid == 'titul' or pid in [t[0] for t in TABULE]:
            radky = [cisti(r) for r in txt.split('\n') if r.strip()]
            bloky = [dict(typ='odstavec', de=r, cs='') for r in radky]
        else:
            bloky = bloky_strany(txt, cislo, report)
        if cislo and not re.search(rf'(^|\n)\s*{cislo}\s*(\n|$)', txt) and cislo % 2 == 0:
            report.append(f'{pid}: číslo strany nenalezeno v OCR (kontrola posunu PDF)')
        d = dict(id=pid, list=lst, strana='recto' if (cislo or 1) % 2 else 'verso', sken=pdf_str,
                 stav='chybi_preklad', overeno_clovekem=False, bloky=bloky)
        if ZKOUSKA:
            if pid in ('068', '143', '232', '233', '691'):
                print(pid, [(b['typ'], b.get('uroven'), b['de'][:60] + ' … ' + b['de'][-25:]) for b in bloky])
            continue
        dump(d, KNIHA / 'strany' / f'{pid}.yaml')
        nahled(pdf, pdf_str, KNIHA / 'obrazky' / f'sken-{pdf_str:04d}.png', SKENY / f'sken-{pdf_str:04d}.png')
    out = '\n'.join(report) + '\n'
    if ZKOUSKA:
        print(out[:3000])
    else:
        (KNIHA / 'zdroje' / 'import_report.txt').write_text(out, encoding='utf-8', newline='\n')
        print(f'{len(seznam)} stran, zpráva: knihy/lespinasse-1892/zdroje/import_report.txt')


if __name__ == '__main__':
    main()
