"""Stáhne OCR digitalizátu a uloží čistý text po skenech do knihy/<kniha>/zdroje/<slozka>/NNNN.txt.

Číslo souboru NNNN = číslo skenu (to, které se píše do pole `sken` strany).
Zdroje (--zdroj):
  bsb    MDZ / digitale-sammlungen.de (BSB): IIIF manifest + hOCR každého plátna; id např. bsb00045899.
         Uloží i zdroje/manifest_<id>.json (potřebuje ho vyrez_drevorezy.py). Výchozí složka ocr_bsb.
  erara  e-rara.ch: id = titleinfo-id; sken = pořadí plátna v manifestu, id strany e-rara se bere z obrázkové
         služby plátna (čísla stran nejsou souvislá). Text z https://www.e-rara.ch/<portal>/download/fulltext/plain/<id>.
         --portal = část adresy (zut = ETH-Bibliothek, bes_1 = UB Bern …), výchozí zut.
         Uloží zdroje/manifest_<id>.json a do cílové složky ids.tsv (sken → id strany e-rara → štítek plátna).
         Výchozí složka ocr_erara.
  ia     Internet Archive: id = identifikátor položky; stáhne <id>_djvu.xml do zdroje/ a rozdělí ho po listech
         (soubory <id>_NNNN.djvu; barevná tabulka na začátku má číslo 0) – stejné číslo jako v IIIF adrese
         https://iiif.archive.org/iiif/<id>%24<sken>/…  Výchozí složka ocr_ia.
Už stažené soubory stran (bsb, erara) se nepřepisují – po přerušení stačí spustit znovu.

Použití:
  python -I nastroje/stahni_ocr.py --zdroj bsb knihy/<kniha> <bsb-id> [--slozka ocr_bsb]
  python -I nastroje/stahni_ocr.py --zdroj erara knihy/<kniha> <titleinfo-id> [--portal zut] [--slozka ocr_erara]
  python -I nastroje/stahni_ocr.py --zdroj ia knihy/<kniha> <ia-id> [--slozka ocr_ia]
"""
import argparse, html, json, pathlib, re, sys, time, urllib.request

UA = {'User-Agent': 'Mozilla/5.0 (edice; skript)'}


def stahni(url, pokusu=3, timeout=60):
    """Obsah URL (bytes); při chybě několik pokusů s prodlevou, nakonec None."""
    for pokus in range(pokusu):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout).read()
        except Exception as e:
            print('chyba', url, e)
            time.sleep(3 * (pokus + 1))
    return None


def manifest(zdroje, ident, url):
    """IIIF manifest (uložený v zdroje/manifest_<id>.json, jinak se stáhne)."""
    mf = zdroje / f'manifest_{ident}.json'
    if not mf.exists():
        data = stahni(url)
        if data is None:
            sys.exit(f'Manifest se nepodařilo stáhnout: {url}')
        mf.write_bytes(data)
    return json.loads(mf.read_text(encoding='utf-8'))


def zapis(f, text):
    f.write_text(text, encoding='utf-8', newline='\n')


def bsb(zdroje, out, ident, _a):
    man = manifest(zdroje, ident, f'https://api.digitale-sammlungen.de/iiif/presentation/v2/{ident}/manifest')
    n = 0
    for i, c in enumerate(man['sequences'][0]['canvases'], 1):
        f = out / f'{i:04d}.txt'
        if f.exists():
            continue
        s = stahni(c['seeAlso']['@id'])
        if s is None:
            continue
        radky = []
        for l in re.findall(r'<span class=.ocr_line.*?</span>\s*</span>', s.decode('utf-8'), flags=re.S):
            w = re.findall(r'class=.ocrx_word[^>]*>([^<]*)<', l)
            radky.append(' '.join(html.unescape(x) for x in w))
        zapis(f, '\n'.join(radky))
        n += 1
        time.sleep(0.3)
    print('hotovo, nově staženo skenů:', n, '→', out)


def erara(zdroje, out, ident, a):
    man = manifest(zdroje, ident, f'https://www.e-rara.ch/i3f/v20/{ident}/manifest')
    radky = []
    for i, c in enumerate(man['sequences'][0]['canvases'], 1):
        pid = c['images'][0]['resource']['service']['@id'].rstrip('/').rsplit('/', 1)[-1]
        radky.append(f"{i}\t{pid}\t{c.get('label', '')}")
        f = out / f'{i:04d}.txt'
        if f.exists():
            continue
        b = stahni(f'https://www.e-rara.ch/{a.portal}/download/fulltext/plain/{pid}', pokusu=4)
        if b is None:
            continue
        zapis(f, b.decode('utf-8', errors='replace').strip())
        time.sleep(0.3)
    zapis(out / 'ids.tsv', 'sken\tid\tstitek\n' + '\n'.join(radky) + '\n')
    print('hotovo', len(radky), 'skenů →', out)


def ia(zdroje, out, ident, _a):
    xml = zdroje / f'{ident}_djvu.xml'
    if not xml.exists():
        data = stahni(f'https://archive.org/download/{ident}/{ident}_djvu.xml', timeout=120)
        if data is None:
            sys.exit(f'Soubor {ident}_djvu.xml se nepodařilo stáhnout')
        xml.write_bytes(data)
    s = xml.read_text(encoding='utf-8')
    n = 0
    for obj in re.findall(r'<OBJECT.*?</OBJECT>', s, flags=re.S):
        m = re.search(r'usemap="[^"]*_(\d+)\.djvu"', obj)
        if not m:
            continue
        radky = [' '.join(html.unescape(w) for w in re.findall(r'<WORD[^>]*>([^<]*)</WORD>', l))
                 for l in re.findall(r'<LINE>(.*?)</LINE>', obj, flags=re.S)]
        zapis(out / f'{int(m.group(1)):04d}.txt', '\n'.join(radky))
        n += 1
    print('stran OCR:', n, '→', out)


ZDROJE = {'bsb': bsb, 'erara': erara, 'ia': ia}


def main(argv=None):
    sys.stdout.reconfigure(encoding='utf-8')
    ap = argparse.ArgumentParser(description='Stáhne OCR digitalizátu po skenech do zdroje/<slozka>/NNNN.txt.')
    ap.add_argument('--zdroj', required=True, choices=sorted(ZDROJE), help='odkud OCR stáhnout')
    ap.add_argument('kniha', help='složka knihy, např. knihy/fronsberger-1564')
    ap.add_argument('id', help='identifikátor digitalizátu u zdroje (bsb-id, titleinfo-id e-rara, id položky IA)')
    ap.add_argument('--slozka', help='cílová podsložka v zdroje/ (výchozí ocr_<zdroj>)')
    ap.add_argument('--portal', default='zut', help='jen erara: portál v adrese (zut, bes_1 …), výchozí zut')
    a = ap.parse_args(argv)
    zdroje = pathlib.Path(a.kniha) / 'zdroje'
    out = zdroje / (a.slozka or f'ocr_{a.zdroj}')
    out.mkdir(parents=True, exist_ok=True)
    ZDROJE[a.zdroj](zdroje, out, a.id, a)


if __name__ == '__main__':
    main()
