"""Bezpečná optimalizace obrázků v knihy/*/obrazky/ (bez změny názvů souborů ani ztráty čitelnosti).

- JPG: progresivní optimalizovaný JPEG (quality=78, strip EXIF), šířka max. 1200 px, výška max. 3200 px
  (vysoké úzké šiky se zmenšují jen nad tuto výšku). Hodnoty: konstanty JPG_KVALITA, MAX_SIRKA, MAX_VYSKA.
- PNG: převod zbytečně neprůhledného RGBA → RGB + maximální bezztrátová komprese (compress_level=9, optimize=True).
- Soubor přepíše jen tehdy, pokud úspora činí alespoň 5 %.

Použití:
  python -I nastroje/optimalizuj_obrazky.py --zkouska        # jen spočítá úsporu
  python -I nastroje/optimalizuj_obrazky.py                  # optimalizuje všechny knihy
  python -I nastroje/optimalizuj_obrazky.py knihy/solms-1559 # jen vybranou knihu
Vyžaduje Pillow: pip install -r requirements-dev.txt
"""
import io
import pathlib
import sys

try:
    from PIL import Image, ImageOps
except ImportError:
    sys.exit('Chybí knihovna Pillow – nainstaluj: pip install -r requirements-dev.txt')

KOREN = pathlib.Path(__file__).resolve().parent.parent
MAX_SIRKA = 1200
MAX_VYSKA = 3200
JPG_KVALITA = 78
MIN_USPORA = 0.05


def optimalizuj_soubor(cesta, zkouska=False):
    """Optimalizuje jeden obrázek. Vrací (puvodni_B, novy_B, zmeneno)."""
    puv = cesta.stat().st_size
    ext = cesta.suffix.lower()
    if ext not in ('.jpg', '.jpeg', '.png'):
        return puv, puv, False

    with Image.open(cesta) as im:
        im = ImageOps.exif_transpose(im)
        w, h = im.size
        # Zachovej vysoké úzké šiky ostré: omez šířku na MAX_SIRKA a výšku jen nad MAX_VYSKA
        scale = min(1.0, MAX_SIRKA / max(1, w), MAX_VYSKA / max(1, h))
        if scale < 1.0:
            im = im.resize((max(1, round(w * scale)), max(1, round(h * scale))), Image.Resampling.LANCZOS)

        buf = io.BytesIO()
        if ext in ('.jpg', '.jpeg'):
            if im.mode != 'RGB':
                im = im.convert('RGB')
            im.save(buf, format='JPEG', quality=JPG_KVALITA, optimize=True, progressive=True)
        else:
            if im.mode == 'RGBA':
                alpha = im.getchannel('A')
                if alpha.getextrema() == (255, 255):
                    im = im.convert('RGB')
            im.save(buf, format='PNG', optimize=True, compress_level=9)

    data = buf.getvalue()
    if len(data) <= puv * (1.0 - MIN_USPORA):
        if not zkouska:
            cesta.write_bytes(data)
        return puv, len(data), True
    return puv, puv, False


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    if {'-h', '--help'} & set(sys.argv[1:]):
        print(__doc__)
        return
    zkouska = '--zkouska' in sys.argv
    args = [pathlib.Path(a) for a in sys.argv[1:] if not a.startswith('--')]
    knihy_dir = KOREN / 'knihy'
    if args:
        knihy = args
    else:
        knihy = sorted(d for d in knihy_dir.iterdir() if (d / 'obrazky').is_dir()) if knihy_dir.is_dir() else []

    celk_puv = celk_nov = celk_zmen = celk_soub = 0
    for k in knihy:
        od = k / 'obrazky' if (k / 'obrazky').is_dir() else k
        if not od.is_dir():
            continue
        k_puv = k_nov = k_zmen = 0
        for f in sorted(od.iterdir()):
            if not f.is_file():
                continue
            celk_soub += 1
            p, n, zm = optimalizuj_soubor(f, zkouska=zkouska)
            k_puv += p
            k_nov += n
            if zm:
                k_zmen += 1
        celk_puv += k_puv
        celk_nov += k_nov
        celk_zmen += k_zmen
        uspora = (1 - k_nov / k_puv) * 100 if k_puv else 0.0
        print(f'{k.name}: {k_zmen} upraveno · {k_puv / 1048576:.2f} MB → {k_nov / 1048576:.2f} MB (−{uspora:.1f} %)')

    uspora_c = (1 - celk_nov / celk_puv) * 100 if celk_puv else 0.0
    rezim = 'ZKOUŠKA' if zkouska else 'HOTOVO'
    print(f'— {rezim}: {celk_zmen}/{celk_soub} obrázků · {celk_puv / 1048576:.2f} MB → {celk_nov / 1048576:.2f} MB (−{uspora_c:.1f} %)')


if __name__ == '__main__':
    main()
