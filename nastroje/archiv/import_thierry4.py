"""Archiv – jednorázový import pro knihu thierry-1870 (Augustin Thierry [ed. F. Bourquelot a Ch. Louandre], Recueil
des monuments inédits de l'histoire du Tiers État, 1re série, Région du Nord, t. IV: Abbeville a Basse-Picardie, Paříž
1870) – jen listiny pro textilní a oděvní řemesla. Spouští se z kořene projektu: python -I nastroje/archiv/import_thierry4.py

Vstup (mimo git):  raw/Recueil_des_monuments_inédits_de_[...]Thierry_Augustin_bpt6k315784.pdf (Gallica, 901 stran,
                   BEZ textové vrstvy; skeny 2592 × 3508 px, 1 bit). Strana tisku N = strana PDF N + 15; PDF 1–2 jsou
                   průvodní listy Gallica, PDF 6 = titulní list.
Pomocné OCR:      Tesseract (model eng – bez francouzské diakritiky) po stranách PDF ve složce OCR_ZDROJ (scratchpad);
                   kopíruje se do zdroje/ocr/<id>.txt. Chybí-li, strana se založí bez OCR.
Výstup:            knihy/thierry-1870/strany/<id>.yaml (stav chybi_original, bez bloků – originál přepisuje agent ze
                   skenu), obrazky/sken-NNNN.png (náhled 1100 px, 4 odstíny šedi), raw/skeny-thierry4/sken-NNNN.png
                   (plné rozlišení, šedotón, oříznuté na zrcadlo sazby), zdroje/ocr/<id>.txt.

Vybrané listiny (strany tisku; krajní strany obsahují i konec/začátek jiné listiny, ty se nepřepisují):
  29 prix des draps (XIIIᵉ s.)            52–53 filature au rouet           66–67 draps fabriqués (1300)
  69–70 draperie, Saint-Riquier           71–72 contraventions industrielles  130–133 métier de draperie
  233–237 teinturiers                     243 chaussetiers                  249–254 bonnetiers
  311–314 parmentiers, pourpointiers et tailleurs (v. 1480)                 320–323 chapeliers
  323–325 vayriers-fourreurs              332–334 drapiers-chaussetiers     341–347 peintres… brodeurs, tapissiers
  359–366 sayeteurs (1518)                504–510 tailleurs d'habits (1644) 510–511 manufacture Van Robais
  511–512 manufactures d'étoffes (1670)   524–525 budget d'un ouvrier tisseur (1764)
  624–625 drapiers de Doullens            668 draperie de Rue
"""
import sys, os, pathlib, shutil, subprocess
from PIL import Image

KOREN = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(KOREN / 'nastroje'))
from yaml_io import dump  # noqa: E402

RAW = KOREN / 'raw'
KNIHA = KOREN / 'knihy' / 'thierry-1870'
SKENY = RAW / 'skeny-thierry4'
OCR_ZDROJ = pathlib.Path(os.environ.get('OCR_ZDROJ', ''))
POSUN = 15
ROZSAHY = [(29, 29), (52, 53), (66, 67), (69, 72), (130, 133), (233, 237), (243, 243), (249, 254), (311, 314),
           (320, 325), (332, 334), (341, 347), (359, 366), (504, 512), (524, 525), (624, 625), (668, 668)]
TITUL_PDF = 6
NAHLED_VYSKA, NAHLED_BARVY = 1100, 4
# Sazba (včetně marginálních dat a živého záhlaví) zabírá střed snímku – ořez s rezervou (x0, y0, x1, y1).
OREZ = (0.13, 0.13, 0.87, 0.84)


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
    pdf = next(RAW.glob('Recueil_des_monuments*bpt6k315784.pdf'))
    # pdfimages (MiKTeX) neotevře cestu s diakritikou – pracovní kopie s ASCII názvem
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
