"""Integrační kontrola invariantů vygenerovaného webu v docs/.

Kontroluje web sestavený z aktuálních dat: bez knih nebo bez docs/ se přeskočí, stejně tak když je docs/ starší než
zdroje (knihy/, glosar/, projekt.yaml, nastroje/build.py, nastroje/web/) – pak nejdřív python -I nastroje/build.py.
S proměnnou prostředí VYZADOVAT_DOCS=1 (CI po sestavení webu) chybějící nebo zastaralé docs/ test neprojde.
"""
import html as htmlmod
import json
import os
import pathlib
import re
import sys
import unittest

KOREN = pathlib.Path(__file__).resolve().parent.parent
if str(KOREN) not in sys.path:
    sys.path.insert(0, str(KOREN))

DOCS = KOREN / 'docs'
KNIHY = KOREN / 'knihy'


def _nejnovejsi_zdroj():
    """(mtime, cesta) nejnovějšího zdroje webu – pro rozpoznání zastaralého docs/."""
    vzory = ['projekt.yaml', 'nastroje/build.py', 'nastroje/glosar_io.py', 'nastroje/web/**/*', 'glosar/zaklad.yaml', 'glosar/jazyky/*.yaml',
             'knihy/*/kniha.yaml', 'knihy/*/glosar.yaml', 'knihy/*/strany/*.yaml']
    nej = (0.0, None)
    for vzor in vzory:
        for f in KOREN.glob(vzor):
            if f.is_file():
                nej = max(nej, (f.stat().st_mtime, f))
    return nej


def _instituce_skenu(knihy):
    """Instituce skenů z kniha.yaml (bez závorky na konci – tak je vypisuje o-projektu.html)."""
    from nastroje import yaml_io
    out = set()
    for slug in knihy:
        meta = yaml_io.nacti(KNIHY / slug / 'kniha.yaml', {})
        inst = str((meta.get('sken') or {}).get('instituce') or '').strip()
        if inst:
            out.add(re.sub(r'\s*\([^)]*\)\s*$', '', inst).strip() or inst)
    return sorted(out)


def _nacti_edici(slug):
    cesta = DOCS / slug / 'data.js'
    raw = cesta.read_text(encoding='utf-8')
    data = json.loads(raw.removeprefix('window.EDICE = ').rstrip().rstrip(';'))
    if data.get('casti'):
        bloky = [None] * data['bloky_pocet']
        for c in data['casti']:
            soub = DOCS / slug / c['f'].split('?')[0]
            assert soub.exists(), f'Chybí část {soub}'
            craw = soub.read_text(encoding='utf-8').strip()
            prefix = f'window.EDICE_CAST({c["i"]},'
            assert craw.startswith(prefix) and craw.endswith(');'), f'Neplatný formát {soub}'
            arr = json.loads(craw[len(prefix):-2])
            assert len(arr) == c['do'] - c['od'], f'Nesedí počet bloků v {soub}'
            bloky[c['od']:c['do']] = arr
        assert all(b is not None for b in bloky), f'{slug}: mezery v částech bloků'
        data['bloky'] = bloky
    return data


class TestDataInvarianty(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.knihy = sorted(d.name for d in KNIHY.iterdir() if (d / 'kniha.yaml').exists()) if KNIHY.is_dir() else []
        vyzadovat = os.environ.get('VYZADOVAT_DOCS') == '1'
        if not cls.knihy:
            raise unittest.SkipTest('Žádná kniha (knihy/<kniha>/kniha.yaml) – web není co kontrolovat')
        index = DOCS / 'index.html'
        if not index.exists():
            duvod = 'Složka docs/ neexistuje – spusť nejdřív python -I nastroje/build.py'
            if vyzadovat:
                raise AssertionError(duvod)
            raise unittest.SkipTest(duvod)
        cas, zdroj = _nejnovejsi_zdroj()
        if cas > index.stat().st_mtime:
            duvod = (f'docs/ je starší než zdroj {zdroj.relative_to(KOREN).as_posix()} – '
                     'spusť python -I nastroje/build.py a testy znovu')
            if vyzadovat:
                raise AssertionError(duvod)
            raise unittest.SkipTest(duvod)

    def test_staticke_stranky_bez_nenahrazenych_placeholdu(self):
        for nazev in ('index.html', 'o-projektu.html', 'hledani.html'):
            cesta = DOCS / nazev
            self.assertTrue(cesta.exists(), f'Chybí {cesta}')
            html = cesta.read_text(encoding='utf-8')
            self.assertNotRegex(html, r'\{\{[A-Z0-9_]+\}\}', f'Nenahrazený placeholder v {nazev}')
        # o-projektu musí uvádět instituce skenů všech knih (kniha.yaml → sken.instituce)
        o_proj = (DOCS / 'o-projektu.html').read_text(encoding='utf-8')
        for inst in _instituce_skenu(self.knihy):
            self.assertIn(htmlmod.escape(inst, quote=True), o_proj, f'o-projektu.html neuvádí zdroj skenů {inst}')
        # SEO: meta description, Open Graph, sitemap.xml a robots.txt
        for nazev in ('index.html', 'o-projektu.html', 'hledani.html'):
            html = (DOCS / nazev).read_text(encoding='utf-8')
            self.assertIn('<meta name="description"', html)
            self.assertIn('property="og:title"', html)
        self.assertTrue((DOCS / 'sitemap.xml').exists())
        self.assertTrue((DOCS / 'robots.txt').exists())
        sm = (DOCS / 'sitemap.xml').read_text(encoding='utf-8')
        for slug in self.knihy:
            self.assertIn(f'/{slug}/</loc>', sm)

    def test_vsechny_knihy_maji_platna_data_a_obrazky(self):
        self.assertGreaterEqual(len(self.knihy), 1, 'knihy/ neobsahuje žádnou knihu')
        for slug in self.knihy:
            with self.subTest(kniha=slug):
                idx = DOCS / slug / 'index.html'
                self.assertTrue(idx.exists())
                self.assertNotRegex(idx.read_text(encoding='utf-8'), r'\{\{[A-Z0-9_]+\}\}')

                data = _nacti_edici(slug)
                stranky = data['stranky']
                bloky = data['bloky']
                oddily = data['oddily']
                self.assertGreater(len(stranky), 0)
                if bloky:   # kniha jen se založenými prázdnými stranami (chybi_original) oddíly nemá
                    self.assertGreater(len(oddily), 0)

                oddil_ids = {s['id'] for s in oddily}
                for s in oddily:
                    self.assertGreaterEqual(s['od'], 0)
                    self.assertLessEqual(s['od'], s['do'])
                    self.assertLessEqual(s['do'], len(bloky))
                    self.assertGreaterEqual(s['p'], 0)
                    self.assertLess(s['p'], len(stranky))
                    if s.get('rodic') is not None:
                        self.assertIn(s['rodic'], oddil_ids)

                obr_dir = DOCS / slug / 'obrazky'
                if data.get('titul_zaloha'):
                    self.assertTrue((obr_dir / data['titul_zaloha']).exists())

                for bi, b in enumerate(bloky):
                    self.assertIsNotNone(b.get('s'), f'{slug} blok {bi} nemá oddíl')
                    self.assertIn(b['s'], oddil_ids)
                    self.assertGreaterEqual(b['p'], 0)
                    self.assertLess(b['p'], len(stranky))
                    if b.get('img'):
                        self.assertTrue((obr_dir / b['img']).exists(), f'{slug}: chybí obrázek {b["img"]}')

                for h in data['hesla']:
                    self.assertTrue(h.get('de'), f'{slug}: heslo {h["id"]} v rejstříku nemá cizojazyčný ekvivalent')
                    for bi, od, do_ in h['v']:
                        self.assertGreaterEqual(bi, 0)
                        self.assertLess(bi, len(bloky))
                        self.assertGreaterEqual(od, 0)
                        self.assertLess(od, do_)


    def test_hledani_katalog_a_texty_knih(self):
        raw = (DOCS / 'hledani' / 'katalog.js').read_text(encoding='utf-8')
        kat = json.loads(raw.removeprefix('window.HLEDANI_KATALOG = ').rstrip().rstrip(';'))
        self.assertEqual(sorted(k['id'] for k in kat['knihy']), self.knihy)
        from nastroje import build
        zaklad_f = KOREN / 'glosar' / 'zaklad.yaml'
        zaklad = (build.nacti_yaml(zaklad_f.read_text(encoding='utf-8')) or {}) if zaklad_f.exists() else {}
        zaklad_ids = {h['id'] for h in zaklad.get('hesla') or []}
        for k in kat['knihy']:
            with self.subTest(kniha=k['id']):
                self.assertIn(k['jazyk'], kat['jazyky'])
                data = _nacti_edici(k['id'])
                self.assertEqual(k['bloku'], len(data['bloky']))
                self.assertEqual(len(k['f']), 2)                  # překlad (.cs.js) a originál (.or.js) zvlášť
                for cast, f in enumerate(k['f']):
                    soub = DOCS / f.split('?')[0]
                    prefix = f'window.HLEDANI_TEXT({json.dumps(k["id"])},{cast},'
                    traw = soub.read_text(encoding='utf-8').strip()
                    self.assertTrue(traw.startswith(prefix) and traw.endswith(');'))
                    text = json.loads(traw[len(prefix):-2])
                    self.assertEqual(len(text['b']), k['bloku'])
                    self.assertEqual(len(text['p']), len(data['stranky']))
                    for _t, oi, pi in text['b']:
                        self.assertTrue(0 <= oi < len(k['oddily']))
                        self.assertTrue(0 <= pi < len(text['p']))
                self.assertEqual([o[0] for o in k['oddily']], [s['id'] for s in data['oddily']])
        for h in kat['glosar']:
            self.assertIn(h['id'], zaklad_ids)
            self.assertTrue(h['knihy'])
            for ki, n in h['knihy']:
                self.assertTrue(0 <= ki < len(kat['knihy']))
                self.assertGreater(n, 0)
        # žádné osiřelé texty po smazaných knihách
        texty = {f.name for f in (DOCS / 'hledani').glob('*.js')} - {'katalog.js'}
        self.assertEqual(sorted(texty), sorted(f'{k}.{p}.js' for k in self.knihy for p in ('cs', 'or')))


if __name__ == '__main__':
    unittest.main()
