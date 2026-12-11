"""Archiv – jednorázový import pro knihu secousse-1755 (Ordonnances des rois de France de la troisième race, sv. IX,
vyd. Denis-François Secousse, Paříž 1755) – jen listiny pro textilní a oděvní řemesla (a jircháře).
Spouští se z kořene projektu: python -I nastroje/archiv/import_secousse9.py

Vstup (mimo git):  raw/Ordonnances_des_rois_de_France_[...]Secousse_Denis-François_bpt6k1189763.pdf (Gallica, 1079 stran,
                   BEZ textové vrstvy; skeny 2481 × 3508 px, 1 bit). Strana tisku N = strana PDF N + 35; PDF 1–2 jsou
                   průvodní listy Gallica, PDF 6 = titulní list.
Výstup:            knihy/secousse-1755/strany/<id>.yaml (stav chybi_original, bez bloků – originál přepisuje agent ze
                   skenu), obrazky/sken-NNNN.png (náhled 1100 px, 4 odstíny šedi), raw/skeny-secousse9/sken-NNNN.png
                   (plné rozlišení), zdroje/ocr/<id>.txt (pomocné OCR Tesseract, model eng – dlouhé ſ čte jako f).

Vybrané listiny (strany tisku; krajní strany obsahují i konec/začátek jiné listiny, ty se nepřepisují):
  23–25   tailleurs Meaux                     34–35   chaussetiers Pontoise 1404
  90–92   étoffes des tailleurs de Paris (aides) 167–168 compagnons tailleurs Paris
  170–174 drapiers Évreux                     210–214 mégissiers Paris 1407
  269–274 esmouleurs de grandes forces à tondre draps   274–275 draps Auxerre
  300–301 draps Auxerre (vente en gros) 1407  303–309 merciers Paris
  353     teinturiers Paris                         437–439 draperie Amiens
  442–443 draps Louviers                      536–537 drapiers Saint-Omer
  603–605 tailleurs Pontoise
"""
import sys, pathlib, subprocess
from PIL import Image

KOREN = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(KOREN / 'nastroje'))
from yaml_io import dump  # noqa: E402

RAW = KOREN / 'raw'
KNIHA = KOREN / 'knihy' / 'secousse-1755'
SKENY = RAW / 'skeny-secousse9'
POSUN = 35
ROZSAHY = [(23, 25), (34, 35), (90, 92), (167, 168), (170, 174), (210, 214), (269, 275), (300, 301), (303, 309),
           (353, 353), (437, 439), (442, 443), (536, 537), (603, 605)]
TITUL_PDF = 6
NAHLED_VYSKA, NAHLED_BARVY = 1100, 4
TESSERACT = r'C:\Program Files\Tesseract-OCR\tesseract.exe'


def sken(pdf, pdf_str):
    cil = SKENY / f'sken-{pdf_str:04d}.png'
    if not cil.exists():
        tmp = SKENY / '_tmp'
        tmp.mkdir(exist_ok=True)
        subprocess.run(['pdfimages', '-f', str(pdf_str), '-l', str(pdf_str), '-png', str(pdf), str(tmp / 'i')],
                       capture_output=True)
        obr = sorted(tmp.glob('i-*.png'), key=lambda p: p.stat().st_size, reverse=True)
        Image.open(obr[0]).convert('L').save(cil, optimize=True)
        for p in tmp.glob('*'):
            p.unlink()
        tmp.rmdir()
    return cil


def nahled(plny, pdf_str):
    cil = KNIHA / 'obrazky' / f'sken-{pdf_str:04d}.png'
    if not cil.exists():
        im = Image.open(plny).convert('L')
        w, h = im.size
        im = im.resize((round(w * NAHLED_VYSKA / h), NAHLED_VYSKA), Image.LANCZOS)
        im.quantize(NAHLED_BARVY).save(cil, optimize=True)


def ocr(plny, id_):
    cil = KNIHA / 'zdroje' / 'ocr' / f'{id_}.txt'
    if not cil.exists():
        subprocess.run([TESSERACT, str(plny), str(cil.with_suffix('')), '-l', 'eng', '--psm', '4'], capture_output=True)


def main():
    pdf = next(RAW.glob('Ordonnances_des_rois_de_France*bpt6k1189763.pdf'))
    for d in (SKENY, KNIHA / 'obrazky', KNIHA / 'strany', KNIHA / 'zdroje' / 'ocr', KNIHA / 'zdroje' / 'kontrola'):
        d.mkdir(parents=True, exist_ok=True)
    strany = [('titul', TITUL_PDF)] + [(f'{n:03d}', n + POSUN) for a, b in ROZSAHY for n in range(a, b + 1)]
    for id_, pdf_str in strany:
        plny = sken(pdf, pdf_str)
        nahled(plny, pdf_str)
        ocr(plny, id_)
        cil = KNIHA / 'strany' / f'{id_}.yaml'
        if cil.exists():
            continue
        strana = 'recto' if id_ == 'titul' or int(id_) % 2 else 'verso'
        dump(dict(id=id_, list=id_, strana=strana, sken=pdf_str, stav='chybi_original', overeno_clovekem=False,
                  bloky=[]), cil)
        print(id_, pdf_str)
    print(len(strany), 'stran')


if __name__ == '__main__':
    main()
