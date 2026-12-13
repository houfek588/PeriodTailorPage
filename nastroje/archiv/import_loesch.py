"""Archiv – jednorázový import pro knihu loesch-1907 (Heinrich von Loesch, Die Kölner Zunfturkunden nebst anderen
Kölner Gewerbeurkunden bis zum Jahre 1500, sv. II – Spezieller Teil, Bonn 1907) – jen oddíly textilních a oděvních
řemesel. Spouští se z kořene projektu: python -I nastroje/archiv/import_loesch.py

Vstup (mimo git):  raw/bub_gb_qXRKAAAAYAAJ.pdf (Internet Archive, digitalizace Google; 767 stran, textová vrstva OCR
                   Google; skeny vrstvené MRC 2500 × 3744 px). Strana tisku N = strana PDF N + 7; PDF 5 = titulní list.
Výstup:            knihy/loesch-1907/strany/<id>.yaml (stav chybi_original, bez bloků – originál přepisuje agent ze
                   skenu s oporou v OCR), obrazky/sken-NNNN.png (náhled 1100 px, 4 odstíny šedi),
                   raw/skeny-loesch/sken-NNNN.png (vykresleno pdftoppm 400 dpi, šedotón, oříznuto na sazbu),
                   zdroje/ocr/<id>.txt (textová vrstva PDF – pdftotext).

Vybrané oddíly (strany tisku; krajní strany obsahují i konec/začátek jiného oddílu, ty se nepřepisují):
  98–102  Decklaken- und Scharzenweber       104–108 Färber            152–162 Garnmacherinnen
  163–210 Gewandschneider (Waitmenger)        261     Goldspinnerinnen  288–292 Hutmacher
  307–313 Kürschner (Buntwörter und Pelzer)   322–330 Leineweber        331     Leinwandhändler
  355–359 Sacktuchweber (Ziechenweber)        360–375 Sartuchweber (Barchentweber)
  376     Schleier-(Kopftuch-)weber           385–394 Schneider (Schröder)
  418–420 Seidspinnerinnen                    421–435 Seidweberinnen    456 Tirteiweber   457–462 Tuchscherer
  463     Waidhändler                         464–470 Wappensticker     478–528 Wollenweber (Gewandmacher)
  Nachträge: 572–573 Kürschner, Leineweber; 576–578 Seidfärber, Seidweberinnen; 580 Tirteiweber, Tuchscherer;
             581–584 Wappensticker; 585 Wollenweber
  (s. 109, 262, 293, 314, 332, 435, 471, 573, 577–579 a 586 kvůli dokončení listin, které přecházejí z vybraných stran; které přecházejí z vybraných stran.)
"""
import sys, pathlib, subprocess, shutil
from PIL import Image

KOREN = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(KOREN / 'nastroje'))
from yaml_io import dump  # noqa: E402

RAW = KOREN / 'raw'
KNIHA = KOREN / 'knihy' / 'loesch-1907'
SKENY = RAW / 'skeny-loesch'
POSUN = 7
ROZSAHY = [(98, 102), (104, 109), (152, 210), (261, 262), (288, 293), (307, 314), (322, 332), (355, 376),
           (385, 394), (418, 435), (456, 471), (478, 528), (572, 573), (576, 586)]
TITUL_PDF = 5
DPI = 400
NAHLED_VYSKA, NAHLED_BARVY = 1100, 4
# Sazba (včetně čísel řádků na okraji); dole se vynechává vodoznak „Digitized by Google“ (x0, y0, x1, y1).
OREZ = (0.04, 0.06, 0.97, 0.905)


def sken(pdf, pdf_str):
    cil = SKENY / f'sken-{pdf_str:04d}.png'
    if not cil.exists():
        tmp = SKENY / '_tmp'
        tmp.mkdir(exist_ok=True)
        subprocess.run(['pdftoppm', '-f', str(pdf_str), '-l', str(pdf_str), '-r', str(DPI), '-gray', '-png',
                        str(pdf), str(tmp / 'i')], capture_output=True)
        obr = sorted(tmp.glob('i*.png'))
        im = Image.open(obr[0]).convert('L')
        w, h = im.size
        im.crop((round(w * OREZ[0]), round(h * OREZ[1]), round(w * OREZ[2]), round(h * OREZ[3]))).save(cil, optimize=True)
        shutil.rmtree(tmp)
    return cil


def nahled(plny, pdf_str):
    cil = KNIHA / 'obrazky' / f'sken-{pdf_str:04d}.png'
    if not cil.exists():
        im = Image.open(plny).convert('L')
        w, h = im.size
        im = im.resize((round(w * NAHLED_VYSKA / h), NAHLED_VYSKA), Image.LANCZOS)
        im.quantize(NAHLED_BARVY).save(cil, optimize=True)


def ocr(pdf, pdf_str, id_):
    cil = KNIHA / 'zdroje' / 'ocr' / f'{id_}.txt'
    if not cil.exists():
        subprocess.run(['pdftotext', '-enc', 'UTF-8', '-f', str(pdf_str), '-l', str(pdf_str), str(pdf), str(cil)],
                       capture_output=True)


def main():
    pdf = RAW / 'bub_gb_qXRKAAAAYAAJ.pdf'
    for d in (SKENY, KNIHA / 'obrazky', KNIHA / 'strany', KNIHA / 'zdroje' / 'ocr', KNIHA / 'zdroje' / 'kontrola'):
        d.mkdir(parents=True, exist_ok=True)
    strany = [('titul', TITUL_PDF)] + [(f'{n:03d}', n + POSUN) for a, b in ROZSAHY for n in range(a, b + 1)]
    for id_, pdf_str in strany:
        plny = sken(pdf, pdf_str)
        nahled(plny, pdf_str)
        ocr(pdf, pdf_str, id_)
        cil = KNIHA / 'strany' / f'{id_}.yaml'
        if cil.exists():
            continue
        strana = 'recto' if id_ == 'titul' or int(id_) % 2 else 'verso'
        dump(dict(id=id_, list=id_, strana=strana, sken=pdf_str, stav='chybi_original', overeno_clovekem=False,
                  bloky=[]), cil)
    print(len(strany), 'stran')


if __name__ == '__main__':
    main()
