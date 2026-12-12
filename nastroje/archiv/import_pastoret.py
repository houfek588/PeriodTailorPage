"""Archiv – jednorázový import pro knihu pastoret-1811 (Ordonnances des rois de France de la troisième race, sv. XV,
vyd. Claude-Emmanuel de Pastoret, Paříž 1811) – jen listiny pro textilní a oděvní řemesla.
Spouští se z kořene projektu: python -I nastroje/archiv/import_pastoret.py

Vstup (mimo git):  raw/Ordonnances_des_rois_de_France_[...]France_Auteur_bpt6k1086868.pdf (Gallica, 977 stran,
                   BEZ textové vrstvy; skeny 3508 × 4961 px, 1 bit). Strana tisku N = strana PDF N + 85; PDF 1–2 jsou
                   průvodní listy Gallica, PDF 3 = titulní list.
Pomocné OCR:      Tesseract (model eng – bez francouzské diakritiky) po stranách PDF ve složce OCR_ZDROJ (scratchpad);
                   kopíruje se do zdroje/ocr/<id>.txt. Chybí-li, strana se založí bez OCR.
Výstup:            knihy/pastoret-1811/strany/<id>.yaml (stav chybi_original, bez bloků – originál přepisuje agent ze
                   skenu), obrazky/sken-NNNN.png (náhled 1100 px, 4 odstíny šedi), raw/skeny-pastoret/sken-NNNN.png
                   (šedotón, oříznuté na zrcadlo sazby s marginálií), zdroje/ocr/<id>.txt.

Vybrané listiny (strany tisku; krajní strany obsahují i konec/začátek jiné listiny, ty se nepřepisují):
  30–33   drapiers de Montivilliers (23. 9. 1461)        60–64   tailleurs et pourpointiers de la Rochelle (IX 1461)
  402–405 tailleurs (taillenderie, pourpointerie) de Poitiers (III 1461/2)
  474–478 cordureys (couturiers) de Bordeaux, gaskonsky (V 1462)
  544–547 drapiers de Rouen – články o bratrstvu (VIII 1462)
"""
import sys, os, pathlib, shutil, subprocess
from PIL import Image

KOREN = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(KOREN / 'nastroje'))
from yaml_io import dump  # noqa: E402

RAW = KOREN / 'raw'
KNIHA = KOREN / 'knihy' / 'pastoret-1811'
SKENY = RAW / 'skeny-pastoret'
OCR_ZDROJ = pathlib.Path(os.environ.get('OCR_ZDROJ', ''))
POSUN = 85
ROZSAHY = [(30, 33), (60, 64), (402, 405), (474, 478), (544, 547)]
TITUL_PDF = 3
NAHLED_VYSKA, NAHLED_BARVY = 1100, 4
# Sazba (včetně marginálních dat a živého záhlaví) zabírá střed snímku – ořez s rezervou (x0, y0, x1, y1).
OREZ = (0.14, 0.11, 0.88, 0.90)


def sken(pdf, pdf_str):
    cil = SKENY / f'sken-{pdf_str:04d}.png'
    if not cil.exists():
        tmp = SKENY / '_tmp'
        tmp.mkdir(exist_ok=True)
        subprocess.run(['pdfimages', '-f', str(pdf_str), '-l', str(pdf_str), '-png', str(pdf), str(tmp / 'i')],
                       capture_output=True)
        obr = sorted(tmp.glob('i-*.png'), key=lambda p: p.stat().st_size, reverse=True)
        im = Image.open(obr[0]).convert('L')
        w, h = im.size
        im.crop((round(w * OREZ[0]), round(h * OREZ[1]), round(w * OREZ[2]), round(h * OREZ[3]))).save(cil, optimize=True)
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


def ocr(pdf_str, id_):
    cil = KNIHA / 'zdroje' / 'ocr' / f'{id_}.txt'
    zdroj = OCR_ZDROJ / f'{pdf_str:04d}.txt'
    if not cil.exists() and OCR_ZDROJ.name and zdroj.exists():
        shutil.copyfile(zdroj, cil)


def main():
    pdf = next(RAW.glob('Ordonnances_des_rois_de_France*bpt6k1086868.pdf'))
    # pdfimages neotevře cestu s hranatými závorkami / diakritikou spolehlivě – pracovní kopie s ASCII názvem
    kopie = SKENY / '_zdroj.pdf'
    for d in (SKENY, KNIHA / 'obrazky', KNIHA / 'strany', KNIHA / 'zdroje' / 'ocr', KNIHA / 'zdroje' / 'kontrola'):
        d.mkdir(parents=True, exist_ok=True)
    if not kopie.exists():
        shutil.copyfile(pdf, kopie)
    strany = [('titul', TITUL_PDF)] + [(f'{n:03d}', n + POSUN) for a, b in ROZSAHY for n in range(a, b + 1)]
    for id_, pdf_str in strany:
        plny = sken(kopie, pdf_str)
        nahled(plny, pdf_str)
        ocr(pdf_str, id_)
        cil = KNIHA / 'strany' / f'{id_}.yaml'
        if cil.exists():
            continue
        strana = 'recto' if id_ == 'titul' or int(id_) % 2 else 'verso'
        dump(dict(id=id_, list=id_, strana=strana, sken=pdf_str, stav='chybi_original', overeno_clovekem=False,
                  bloky=[]), cil)
    kopie.unlink()
    print(len(strany), 'stran')


if __name__ == '__main__':
    main()
