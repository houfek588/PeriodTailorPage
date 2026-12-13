"""Archiv – jednorázový import pro knihu bar-1898 (Max Bär, Urkunden und Akten zur Geschichte der Verfassung und
Verwaltung der Stadt Koblenz bis zum Jahre 1500, Bonn 1898; Publikationen der Gesellschaft für rheinische
Geschichtskunde XVII) – jen oddíl VIII „Einige Quellen aus dem Bereiche des Handwerks“ po řád kloboučníků.
Spouští se z kořene projektu: python -I nastroje/archiv/import_bar.py

Vstup (mimo git):  raw/urkundenundakte00brgoog.pdf (Internet Archive / Google Books, 296 stran, BEZ textové vrstvy
                   kromě úvodních listů Google; skeny 3602 × 5598 px, 1 bit, JBIG2, 600 dpi). Strana tisku
                   N = strana PDF N + 26; PDF 9 = titulní list. V prohlížeči IA snímek n = strana PDF − 1.
Render:            pdftoppm -r 300 -gray (vyhlazení 1bit skenu), ořez na zrcadlo sazby.
Pomocné OCR:       Tesseract (model eng) → zdroje/ocr/<id>.txt; originál přepisuje agent ze skenu.
Výstup:            knihy/bar-1898/strany/<id>.yaml (stav chybi_original), obrazky/sken-NNNN.png (náhled 1100 px,
                   4 odstíny šedi), raw/skeny-bar/sken-NNNN.png (šedotón 300 dpi, oříznutý).

Strany tisku 225–241:
  225–228 úvod editora k oddílu VIII (ševci, ceny a mzdy), č. 1 ceny a váha chleba 1405 (228)
  228–234 č. 2 nařízení rady o ochraně polí a o mzdách řemeslníků 1416 (mzdy krejčích § 25–30, kožešníků § 21)
  234–236 č. 3 řád tkalců vlny 1432 (Ordnung der Wollenweber)
  236–238 č. 4 mistrovská zkouška krejčích 1454; č. 5 manželský původ u krejčích 1459
  238–241 č. 6 řád kloboučníků 1471 (na s. 241 jen jeho konec; č. 7 vinní šroťáci se nepřepisuje)
"""
import sys, pathlib, subprocess
from PIL import Image

KOREN = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(KOREN / 'nastroje'))
from yaml_io import dump  # noqa: E402

RAW = KOREN / 'raw'
KNIHA = KOREN / 'knihy' / 'bar-1898'
SKENY = RAW / 'skeny-bar'
TESSERACT = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
POSUN = 26
ROZSAHY = [(225, 241)]
TITUL_PDF = 9
DPI = 300
NAHLED_VYSKA, NAHLED_BARVY = 1100, 4
OREZ = (0.05, 0.05, 0.96, 0.93)  # (x0, y0, x1, y1) – sazba se na lichých a sudých stranách posouvá


def sken(pdf, pdf_str):
    cil = SKENY / f'sken-{pdf_str:04d}.png'
    if not cil.exists():
        tmp = SKENY / '_tmp'
        tmp.mkdir(exist_ok=True)
        subprocess.run(['pdftoppm', '-r', str(DPI), '-gray', '-png', '-f', str(pdf_str), '-l', str(pdf_str),
                        str(pdf), str(tmp / 'i')], capture_output=True)
        src = next(tmp.glob('i-*.png'))
        im = Image.open(src).convert('L')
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


def ocr(plny, id_):
    cil = KNIHA / 'zdroje' / 'ocr' / f'{id_}.txt'
    if not cil.exists():
        subprocess.run([TESSERACT, str(plny), str(cil.with_suffix('')), '-l', 'eng', '--psm', '4'], capture_output=True)


def main():
    pdf = RAW / 'urkundenundakte00brgoog.pdf'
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
    print(len(strany), 'stran')


if __name__ == '__main__':
    main()
