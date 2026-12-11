"""Archiv – jednorázový import pro knihu secousse-1750 (Ordonnances des rois de France de la troisième race, sv. VIII,
vyd. Denis-François Secousse, Paříž 1750) – jen listiny pro textilní a oděvní řemesla.
Spouští se z kořene projektu: python -I nastroje/archiv/import_secousse.py

Vstup (mimo git):  raw/Ordonnances_des_rois_de_France_[...]France_Auteur_bpt6k1189716.pdf (Gallica, 932 stran,
                   BEZ textové vrstvy; skeny 2481 × 3508 px, 1 bit). Strana tisku N = strana PDF N + 25; PDF 1–2 jsou
                   průvodní listy Gallica, PDF 7 = titulní list.
Výstup:            knihy/secousse-1750/strany/<id>.yaml (stav chybi_original, bez bloků – originál přepisuje agent ze
                   skenu), obrazky/sken-NNNN.png (náhled 1100 px, 4 odstíny šedi), raw/skeny-secousse/sken-NNNN.png
                   (plné rozlišení), zdroje/ocr/<id>.txt (pomocné OCR Tesseract, model eng – dlouhé ſ čte jako f).

Vybrané listiny (strany tisku; krajní strany obsahují i konec/začátek jiné listiny, ty se nepřepisují):
  141–145 cardeurs (výrobci česel) Rouen 1397        297–301 tisserands en linge Rouen 1398
  301–302 chaussetiers Paříž 1398                    332–334 draperie Provins 1399
  334–339 draps Abbeville 1399                       339–344 tailleurs Rouen 1399
  384–389 couturiers, gipponniers, pourpointiers Troyes 1400
  507–509 tondeurs de draps Rouen 1402               513–514 foulons et laneurs Lormoye 1402
  548–553 tailleurs Paříž 1402                       606–611 tissutiers Rouen 1403
"""
import sys, pathlib, subprocess
from PIL import Image

KOREN = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(KOREN / 'nastroje'))
from yaml_io import dump  # noqa: E402

RAW = KOREN / 'raw'
KNIHA = KOREN / 'knihy' / 'secousse-1750'
SKENY = RAW / 'skeny-secousse'
POSUN = 25
ROZSAHY = [(141, 145), (297, 302), (332, 343), (384, 389), (507, 509), (513, 514), (548, 553), (606, 611)]
TITUL_PDF = 7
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
    pdf = next(RAW.glob('Ordonnances_des_rois_de_France*bpt6k1189716.pdf'))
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
