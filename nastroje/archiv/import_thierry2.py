"""Archiv – jednorázový import pro knihu thierry-1853 (Augustin Thierry, Recueil des monuments inédits de l'histoire
du Tiers État, 1re série, Région du Nord, t. II: Amiens XVe–XVIe siècle, Paříž 1853) – jen 30 listin pro textilní
a oděvní řemesla. Spouští se z kořene projektu: python -I nastroje/archiv/import_thierry2.py

Vstup (mimo git):  raw/Recueil_des_monuments_inédits_de_[...]Thierry_Augustin_bpt6k2515d.pdf (Gallica, 1228 stran,
                   textová vrstva = OCR Gallica, ve dvousloupcové sazbě a v poznámkách často promíchané; skeny
                   3648 × 4961 px, 1 bit). Strana tisku N = strana PDF N + 84; PDF 1–2 jsou průvodní listy Gallica,
                   PDF 5 = titulní list.
Výstup:            knihy/thierry-1853/strany/<id>.yaml (stav chybi_original, bez bloků – originál přepisuje agent ze
                   skenu), obrazky/sken-NNNN.png (náhled 1100 px, 4 odstíny šedi), raw/skeny-thierry2/sken-NNNN.png
                   (plné rozlišení, šedotón, oříznuté na zrcadlo sazby), zdroje/ocr/<id>.txt (pomocný text z OCR Gallica).

Vybrané listiny (strany tisku; krajní strany obsahují i konec/začátek jiné listiny, ty se nepřepisují):
  26–30 tisserands (s maçons a savetiers)   49–52 parmentiers 1408      52–53 tondeurs de draps
  53–54 drapiers                            58–59 draperie (complément)  91–92 tisserands (statuts compl.)
  110–112 pourpointiers 1429                150–151 draperie 1442        178–183 bonneterie
  193–195 chaussetiers (2e ordonnance)      195–197 pareurs de draps 1449 216–218 chaussetiers (statuts addit.)
  245–248 tapissiers 1461                   278–282 tondeurs de draps 1464 376–384 sayeteurs 1480
  440–445 chapeliers 1491                   453–457 hautelisseurs 1492   459–463 drapiers et pareurs 1494
  472–475 houppes à faire sayette 1496      475–480 draperie 1498        488–493 tisserands 1502
  540–550 sayeteurs 1511                    559–561 sayeteurs 1518       595–598 François Ier, sayeterie 1537
  708–711 couturiers et pourpointiers       782–789 sayeteurs drapants 1570 790–792 draperie 1570
  804–806 édit, sceau des sayeteries 1572   809–815 sayeterie 1573       903–908 sayeteurs 1578
"""
import sys, pathlib, subprocess
from PIL import Image

KOREN = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(KOREN / 'nastroje'))
from yaml_io import dump  # noqa: E402

RAW = KOREN / 'raw'
KNIHA = KOREN / 'knihy' / 'thierry-1853'
SKENY = RAW / 'skeny-thierry2'
POSUN = 84
ROZSAHY = [(26, 30), (49, 54), (58, 59), (91, 92), (110, 112), (150, 151), (178, 183), (193, 197), (216, 218),
           (245, 248), (278, 282), (376, 384), (440, 445), (453, 457), (459, 463), (472, 480), (488, 493), (540, 550),
           (559, 561), (595, 598), (708, 711), (782, 792), (804, 806), (809, 815), (903, 908)]
TITUL_PDF = 5
NAHLED_VYSKA, NAHLED_BARVY = 1100, 4
# Sazba zabírá jen střed snímku (široké okraje, šum na krajích) – ořez na zrcadlo sazby s rezervou (x0, y0, x1, y1).
OREZ = (0.22, 0.17, 0.92, 0.80)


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


def ocr(pdf, pdf_str, id_):
    cil = KNIHA / 'zdroje' / 'ocr' / f'{id_}.txt'
    if not cil.exists():
        t = subprocess.run(['pdftotext', '-enc', 'UTF-8', '-layout', '-f', str(pdf_str), '-l', str(pdf_str), str(pdf), '-'],
                           capture_output=True).stdout.decode('utf-8', 'replace')
        cil.write_text(t.replace('\r\n', '\n').replace('\f', ''), encoding='utf-8')


def main():
    pdf = next(RAW.glob('Recueil_des_monuments*bpt6k2515d.pdf'))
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
