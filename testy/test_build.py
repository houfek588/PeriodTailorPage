"""Jednotkové a integrační testy pro nastroje/build.py."""
import json
import re
import pathlib
import sys
import tempfile
import unittest

KOREN = pathlib.Path(__file__).resolve().parent.parent
if str(KOREN) not in sys.path:
    sys.path.insert(0, str(KOREN))

from nastroje import build, yaml_io


class TestBuildPomocne(unittest.TestCase):
    def test_yaml_io_dump_kulaty_cyklus(self):
        with tempfile.TemporaryDirectory() as td:
            cesta = pathlib.Path(td) / 'strana.yaml'
            vstup = {
                'id': '001r',
                'bloky': [{'typ': 'odstavec', 'cs': 'Dlouhý text ' + ('slovo ' * 15) + '  \nDruhý řádek   '}],
            }
            yaml_io.dump(vstup, cesta)
            text = cesta.read_text(encoding='utf-8')
            self.assertIn('|-', text)
            nacteno = build.nacti_yaml(text)
            self.assertEqual(nacteno['id'], '001r')
            self.assertTrue(nacteno['bloky'][0]['cs'].endswith('Druhý řádek'))

    def test_esc(self):
        self.assertEqual(build.esc('<a "b"> & c'), '&lt;a &quot;b&quot;&gt; &amp; c')
        self.assertEqual(build.esc(None), '')

    def test_slug(self):
        self.assertEqual(build.slug('O úřadu plukovníka {Oberst}[^1]'), 'o-uradu-plukovnika')
        self.assertEqual(build.slug(''), 'oddil')

    def test_plain(self):
        self.assertEqual(build.plain('Viz [[002r|tabule I]] a **velitel** {Oberst}[^2].'),
                         'Viz tabule I a velitel [Oberst].')
        self.assertEqual(build.plain(['*a*', 'b']), 'a b')
        self.assertEqual(build.plain(None), '')

    def test_norm_de_a_it(self):
        self.assertEqual(build.norm_de('Kriegßlewt'), build.norm_de('Kriegssleut'))
        self.assertEqual(build.norm_de('ſchützen'), build.norm_de('schutzen'))
        self.assertEqual(build.norm_de('Zeügmaister'), build.norm_de('Zeugmeister'))
        self.assertEqual(build.norm_de('Veldtleger'), build.norm_de('Feltleger'))
        self.assertEqual(build.norm_it('Artiglierie'), build.norm_it('artiglieria'))
        self.assertEqual(build.norm_it('huomini'), build.norm_it('uomini'))

    def test_povinny_zacatek(self):
        self.assertEqual(build.povinny_zacatek(r'\bplukovní[kc]'), 'plukovní')
        self.assertEqual(build.povinny_zacatek(r'dělo|kanón'), '')
        self.assertEqual(build.povinny_zacatek(r'ab?'), '')

    def test_vyskyty_delsi_spojeni_zastini_kratsi_heslo(self):
        hesla = [dict(id='polni-hejtman', hledat=[r'poln\w* hejtman']),
                 dict(id='nejvyssi', hledat=[r'nejvyšš\w* poln\w* hejtman']),
                 dict(id='pluk', hledat=[r'\bpluk(u|em)?\b', r'\bpluk']),
                 dict(id='plukovnik', hledat=[r'plukovní[kc]'])]
        texty = ['Nejvyšší polní hejtman [Oberste Feldhauptman] a plukovník.',
                 'Polní hejtman velí; nejvyšší polní hejtman radí.',
                 'Nejvyšší polní hejtman, pluk.']
        zavorky = [[(m, build.norm_de(m.group(1))) for m in re.finditer(r'\[([^\]]+)\]', t)] for t in texty]
        klice = {'nejvyssi': {build.norm_de('Oberste Feldhauptman')}}
        v = build.vyskyty_hesel(hesla, texty, zavorky, klice)
        self.assertEqual([b for b, _, _ in v['polni-hejtman']], [1])        # blok 0 a 2 jen uvnitř delšího spojení
        self.assertEqual(v['polni-hejtman'][0][1], 0)                       # samostatný výskyt na začátku bloku 1
        self.assertEqual([b for b, _, _ in v['nejvyssi']], [0, 1, 2])
        self.assertEqual(texty[0][v['nejvyssi'][0][1]:v['nejvyssi'][0][2]], '[Oberste Feldhauptman]')  # značka
        self.assertEqual([b for b, _, _ in v['pluk']], [2])                 # „plukovník“ není pluk
        self.assertEqual([b for b, _, _ in v['plukovnik']], [0])

    def test_komprimuj_demap_shoda(self):
        presne_vse = {'oberst': 'oberst', 'mas': 'maz'}
        de_map = {
            'oberst': 'oberst',
            'obersten': 'oberst',
            'oberste': 'oberst',
            'mas': 'maz',
            # 'masen' úmyslně chybí (jako bez_odkazu)
        }
        presne, vyjimky = build.komprimuj_demap(presne_vse, de_map)
        poradi = {k: i for i, k in enumerate(presne)}
        self.assertEqual(vyjimky.get('masen'), '')
        for k in ('oberst', 'obersten', 'oberste', 'mas', 'masen'):
            vysl = vyjimky[k] if k in vyjimky else build.odvod_tvar(k, presne, poradi)
            self.assertEqual(vysl or None, de_map.get(k))

    def test_skeny_zdroje_html_deduplikace(self):
        html = build.skeny_zdroje_html([
            ('BSB München', 'digitale-sammlungen.de'),
            ('BSB München', 'digitale-sammlungen.de'),
            ('UB <Bern>', 'e-rara.ch'),
        ])
        self.assertEqual(html, 'BSB München (digitale-sammlungen.de), UB &lt;Bern&gt; (e-rara.ch)')


    def test_s_verzemi_jen_presny_nazev_souboru(self):
        html = ('<script src="../assets/app.js"></script><script src="../assets/myapp.js"></script>'
                '<link href="app.js.map"><script src="data.js"></script><a href="x" title="app.js">')
        out = build.s_verzemi(html, {'app.js': 'A', 'data.js': 'D'})
        self.assertIn(f'src="../assets/app.js?v={build.otisk("A")}"', out)
        self.assertIn('src="../assets/myapp.js"', out)          # jiný soubor se stejným koncem jména
        self.assertIn('href="app.js.map"', out)
        self.assertIn('title="app.js"', out)                      # jen v href/src
        self.assertIn(f'src="data.js?v={build.otisk("D")}"', out)

    def test_dosad_zastupne_znacky(self):
        self.assertEqual(build.dosad('{nazev}: {pocet} knih {neznamy}', nazev='Web', pocet=3), 'Web: 3 knih {neznamy}')
        self.assertEqual(build.dosad(None), '')


class TestBuildProjekt(unittest.TestCase):
    """Údaje z projekt.yaml: nepovinné části (skupina, e-mail, sítě) se bez hodnot nevykreslí."""

    def setUp(self):
        self._puvodni = build.PROJEKT

    def tearDown(self):
        build.PROJEKT = self._puvodni

    def test_paticka_a_hlaseni_bez_volitelnych_udaju(self):
        build.PROJEKT = {'nazev': 'Web'}
        self.assertEqual(build.paticka_html(), '<a href="index.html">Knihovna</a> · <a href="hledani.html">Hledání</a> · '
                                               '<a href="o-projektu.html">O projektu</a>')
        self.assertEqual(build.hlaseni_html(), '')
        self.assertEqual(build.dar_html(), '')
        self.assertEqual(build.socialni_html(), '')
        self.assertNotIn('<a href=""', build.staticka_stranka('index.html', []))

    def test_skupina_volitelna_a_predmet_e_mailu(self):
        build.PROJEKT = {'nazev': 'Vojenské manuály', 'email': 'a@b.cz', 'skupina': {'nazev': 'Skupina'}}
        self.assertIn('pro skupinu Skupina', build.paticka_html())
        self.assertIn('mailto:a@b.cz?subject=Vojensk%C3%A9%20manu%C3%A1ly%20%E2%80%93%20oprava', build.hlaseni_html())
        build.PROJEKT = {'nazev': 'A & B', 'email': 'a@b.cz'}
        self.assertNotIn('skupin', build.paticka_html())
        self.assertIn('subject=A%20%26%20B%20%E2%80%93%20oprava', build.hlaseni_html())

    def test_socialni_site_zname_i_nezname(self):
        build.PROJEKT = {'nazev': 'Web', 'socialni': {'youtube': 'https://y.example/k', 'mastodon': 'https://m.example/@k',
                                                      'facebook': ''}}
        html = build.socialni_html()
        self.assertIn('aria-label="YouTube"><svg', html)
        self.assertIn('>Mastodon</a>', html)                      # neznámá síť = textový odkaz
        self.assertNotIn('Facebook', html)                        # prázdná adresa se nevypíše
        self.assertIn('title="YouTube"', html)                    # bez skupiny jen název sítě

    def test_web_bez_knih(self):
        with tempfile.TemporaryDirectory() as td:
            docs = pathlib.Path(td) / 'docs'
            knihy = build.postav_web(docs=docs, knihy_dir=pathlib.Path(td) / 'neexistuje')
            self.assertEqual(knihy, [])
            self.assertIn('const KNIHY = [];', (docs / 'index.html').read_text(encoding='utf-8'))
            self.assertTrue((docs / 'hledani.html').exists() and (docs / 'o-projektu.html').exists())
            self.assertIn('"knihy":[]', (docs / 'hledani' / 'katalog.js').read_text(encoding='utf-8'))


class TestBuildSyntetickaKniha(unittest.TestCase):
    def _vytvor_knihu(self, root, rozbity_yaml=False, s_drevorezem=False):
        kdir = root / 'test-1555'
        (kdir / 'strany').mkdir(parents=True)
        (kdir / 'obrazky').mkdir(parents=True)
        (kdir / 'kniha.yaml').write_text(
            'id: test-1555\n'
            'nazev: "Test <Kniha> & \\"Řád\\""\n'
            'nazev_orig: "Kriegsordnung"\n'
            'autor: "Jan <Autor>"\n'
            'rok: 1555\n'
            'jazyk: de\n'
            'vydani: "Praha 1555"\n'
            'sken:\n'
            '  instituce: "Testovací knihovna"\n'
            '  portal: "example.org"\n'
            '  id: "test1"\n'
            '  url_dilo: "https://example.org/test1"\n'
            '  url_strana: "https://example.org/test1/{sken}"\n'
            '  url_obrazek: "https://example.org/test1/{sken}/{sirka}.jpg"\n',
            encoding='utf-8',
        )
        (kdir / 'glosar.yaml').write_text(
            'kategorie:\n'
            '  urady: Úřady\n'
            'hesla:\n'
            '  - id: oberst\n'
            '    cs: plukovník\n'
            '    kategorie: urady\n'
            '    de: [Oberst]\n'
            '    hledat: ["\\\\bplukovn[ií]"]\n',
            encoding='utf-8',
        )
        (kdir / 'strany' / 'titul.yaml').write_text(
            'id: titul\n'
            'sken: 1\n'
            'list: titul\n'
            'stav: zkontrolovano\n'
            'overeno_clovekem: true\n'
            'overeno_datum: 2026-01-01\n'
            'bloky:\n'
            '  - typ: nadpis\n'
            '    uroven: 1\n'
            '    de: "Vom Obersten"\n'
            '    cs: "O plukovníkovi"\n'
            '  - typ: odstavec\n'
            '    de: "Der Oberst regiert das Regiment."\n'
            '    cs: "Plukovník {Oberst} velí pluku."\n',
            encoding='utf-8',
        )
        if rozbity_yaml:
            (kdir / 'strany' / '002r.yaml').write_text('id: 002r\nsken: 2\nbloky: [neuzavreno\n', encoding='utf-8')
        if s_drevorezem:
            (kdir / 'obrazky' / 'drevorez-1.jpg').write_bytes(b'\xff\xd8\xff\xd9')
        return kdir

    def test_build_escapovani_a_titul_zaloha(self):
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td)
            out_root = root / 'docs'
            kdir = self._vytvor_knihu(root, s_drevorezem=False)
            build.build_kniha(kdir, prisne=True, out_root=out_root)
            html = (out_root / 'test-1555' / 'index.html').read_text(encoding='utf-8')
            self.assertIn('Test &lt;Kniha&gt; &amp; &quot;Řád&quot;', html)
            self.assertIn('Jan &lt;Autor&gt;', html)
            self.assertNotIn('Test <Kniha>', html)
            raw = (out_root / 'test-1555' / 'data.js').read_text(encoding='utf-8')
            data = json.loads(raw.removeprefix('window.EDICE = ').rstrip().rstrip(';'))
            self.assertIsNone(data['titul_zaloha'])
            self.assertEqual(len(data['hesla']), 1)

            (kdir / 'obrazky' / 'drevorez-1.jpg').write_bytes(b'\xff\xd8\xff\xd9')
            build.build_kniha(kdir, prisne=True, out_root=out_root)
            raw2 = (out_root / 'test-1555' / 'data.js').read_text(encoding='utf-8')
            data2 = json.loads(raw2.removeprefix('window.EDICE = ').rstrip().rstrip(';'))
            self.assertEqual(data2['titul_zaloha'], 'drevorez-1.jpg')

    def test_build_data_pro_hledani(self):
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td)
            out_root = root / 'docs'
            kdir = self._vytvor_knihu(root, s_drevorezem=False)
            souhrn = build.build_kniha(kdir, prisne=True, out_root=out_root)
            kat = souhrn['_hledani']
            self.assertEqual(kat['id'], 'test-1555')
            texty = []
            for cast, pripona in enumerate(('cs', 'or')):   # překlad a originál zvlášť – načítá se jen hledaný jazyk
                raw = (out_root / 'hledani' / f'test-1555.{pripona}.js').read_text(encoding='utf-8')
                prefix = f'window.HLEDANI_TEXT("test-1555",{cast},'
                self.assertTrue(raw.startswith(prefix))
                text = json.loads(raw.strip()[len(prefix):-2])
                self.assertEqual(len(text['b']), kat['bloku'])
                for t_bloku, oi, pi in text['b']:
                    self.assertNotIn('{', t_bloku)               # bez značek edice
                    self.assertTrue(0 <= oi < len(kat['oddily']))
                    self.assertTrue(0 <= pi < len(text['p']))
                texty.append(text)
            self.assertIn('Plukovník', texty[0]['b'][-1][0])
            self.assertIn('Der Oberst', texty[1]['b'][-1][0])
            self.assertTrue(kat['f'][0].startswith('hledani/test-1555.cs.js?v='))
            self.assertTrue(kat['f'][1].startswith('hledani/test-1555.or.js?v='))
            self.assertFalse((out_root / 'hledani' / 'test-1555.js').exists())
            # společný glosář bere jen hesla základní vrstvy, která mají výskyt v nějaké knize
            gdir = root / 'glosar'
            (gdir / 'jazyky').mkdir(parents=True)
            hid = kat['hesla'][0][0]
            (gdir / 'zaklad.yaml').write_text(
                'kategorie:\n  hodnosti: Hodnosti\n'
                f'hesla:\n  - id: {hid}\n    cs: ověřené heslo\n    kategorie: hodnosti\n'
                '  - id: nepouzite\n    cs: nikde\n    kategorie: hodnosti\n', encoding='utf-8')
            (gdir / 'jazyky' / 'de.yaml').write_text(f'tvary:\n  {hid}: [Tvar]\n', encoding='utf-8')
            k = build.katalog_hledani([kat], glosar_dir=gdir)
            self.assertEqual([h['id'] for h in k['glosar']], [hid])
            self.assertEqual(k['glosar'][0]['knihy'], [[0, kat['hesla'][0][3]]])
            self.assertEqual(k['glosar'][0]['tvary'], {'de': ['Tvar']})
            self.assertEqual(k['kategorie'], {'hodnosti': 'Hodnosti'})

    def test_build_sken_jinde(self):
        """Strana chybějící v hlavním skenu nese náhled z jiného exempláře (pole sken_jinde → `sj`)."""
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td)
            out_root = root / 'docs'
            kdir = self._vytvor_knihu(root)
            (kdir / 'strany' / '001v.yaml').write_text(
                'id: 001v\nsken: 1\nlist: titul\nstrana: verso\nstav: chybi_original\n'
                'overeno_clovekem: false\nbloky: []\nsken_jinde:\n'
                '  obrazek: "https://example.org/jiny/5/{sirka}.jpg"\n'
                '  strana: "https://example.org/jiny/5"\n'
                '  popis: "jiný exemplář, sken 5"\n', encoding='utf-8')
            build.build_kniha(kdir, prisne=True, out_root=out_root)
            raw = (out_root / 'test-1555' / 'data.js').read_text(encoding='utf-8')
            data = json.loads(raw.removeprefix('window.EDICE = ').rstrip().rstrip(';'))
            st = {s['id']: s for s in data['stranky']}
            self.assertEqual([s['id'] for s in data['stranky']], ['001v', 'titul'])   # stejný sken → podle id
            self.assertEqual(st['001v']['sj']['popis'], 'jiný exemplář, sken 5')
            self.assertNotIn('sj', st['titul'])

    def test_build_prisne_odmitne_rozbity_yaml(self):
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td)
            out_root = root / 'docs'
            kdir = self._vytvor_knihu(root, rozbity_yaml=True)
            with self.assertRaises(RuntimeError):
                build.build_kniha(kdir, prisne=True, out_root=out_root)
            # bez --prisne rozbitou stranu jen přeskočí
            build.build_kniha(kdir, prisne=False, out_root=out_root)

    def test_build_vicejazycna_kniha_fr_s_polem_orig(self):
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td)
            out_root = root / 'docs'
            kdir = root / 'fr-1600'
            (kdir / 'strany').mkdir(parents=True)
            (kdir / 'obrazky').mkdir(parents=True)
            (kdir / 'kniha.yaml').write_text(
                'id: fr-1600\nnazev: "Francouzský řád"\nnazev_orig: "L\'art militaire"\n'
                'autor: "Jean"\nrok: 1600\njazyk: fr\nvydani: "Paris 1600"\n'
                'sken:\n  instituce: "BnF"\n  portal: "gallica.bnf.fr"\n  id: "fr1"\n'
                '  url_dilo: "https://example.org/fr1"\n  url_strana: "https://example.org/fr1/{sken}"\n'
                '  url_obrazek: "https://example.org/fr1/{sken}.jpg"\n',
                encoding='utf-8',
            )
            (kdir / 'glosar.yaml').write_text(
                'kategorie:\n  opevneni: Opevnění\nhesla:\n'
                '  - id: basta\n    cs: bašta\n    kategorie: opevneni\n'
                '    tvary: [bastion, cœur]\n    hledat: ["\\\\bbašt"]\n'
                '  - id: bez-zavorky\n    cs: jádro\n    kategorie: opevneni\n'
                '    tvary: [noyau]\n    hledat: ["\\\\bjádr"]\n'
                '  - id: bez-tvaru\n    cs: pevně\n    kategorie: opevneni\n'
                '    hledat: ["\\\\bpevn"]\n',
                encoding='utf-8',
            )
            (kdir / 'strany' / 'titul.yaml').write_text(
                'id: titul\nsken: 1\nlist: titul\nstav: zkontrolovano\novereno_clovekem: false\n'
                'bloky:\n'
                '  - typ: odstavec\n    orig: "Le cœur du bastion tient ferme."\n'
                '    cs: "Jádro bašty {cœur} drží pevně."\n',
                encoding='utf-8',
            )
            souhrn = build.build_kniha(kdir, prisne=True, out_root=out_root)
            self.assertEqual(souhrn['jazyk'], 'fr')
            self.assertEqual(souhrn['jazyk_nazev'], 'Francouzština')
            raw = (out_root / 'fr-1600' / 'data.js').read_text(encoding='utf-8')
            data = json.loads(raw.removeprefix('window.EDICE = ').rstrip().rstrip(';'))
            self.assertEqual(data['orig_nazev'], 'Francouzský originál')
            self.assertEqual(data['oddily'][0]['de'], 'Page de titre')
            self.assertEqual(data['bloky'][0]['de'], 'Le cœur du bastion tient ferme.')
            self.assertEqual(data['demap'].get('coeur'), 'basta')
            # Do rejstříku smí jen heslo označené {Termín} s cizojazyčným ekvivalentem
            self.assertEqual([h['id'] for h in data['hesla']], ['basta'])
            # Neznámý jazykový kód nesmí spadnout
            self.assertEqual(build.jazyk_info('pt')['nazev'], 'PT')

    def test_minimalni_kniha_bez_volitelnych_klicu(self):
        """Jen povinné klíče (nazev, sken.url_strana, sken.url_obrazek): bez id, autora, roku, jazyka, glosáře
        i s prázdnou předsádkou se kniha sestaví."""
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td)
            kdir = root / 'mini'
            (kdir / 'strany').mkdir(parents=True)
            (kdir / 'kniha.yaml').write_text(
                'nazev: Mini\npredsadka: []\nsken:\n  url_strana: "https://example.org/{sken}"\n'
                '  url_obrazek: "https://example.org/{sken}/{sirka}.jpg"\n', encoding='utf-8')
            (kdir / 'strany' / '001.yaml').write_text('id: "001"\nsken: 1\nbloky:\n  - typ: odstavec\n    de: Text\n    cs: Text\n',
                                                    encoding='utf-8')
            souhrn = build.build_kniha(kdir, prisne=True, out_root=root / 'docs')
            self.assertEqual((souhrn['id'], souhrn['autor'], souhrn['rok'], souhrn['jazyk']), ('mini', '', '', build.VYCHOZI_JAZYK))
            html = (root / 'docs' / 'mini' / 'index.html').read_text(encoding='utf-8')
            self.assertIn('<title>Mini</title>', html)
            self.assertNotIn('{{', html)
            raw = (root / 'docs' / 'mini' / 'data.js').read_text(encoding='utf-8')
            data = json.loads(raw.removeprefix('window.EDICE = ').rstrip().rstrip(';'))
            self.assertEqual(data['oddily'][0]['cs'], 'Úvod')         # prázdná předsádka = bez „Titulní list“

    def test_chybejici_povinny_klic_citelna_chyba(self):
        with tempfile.TemporaryDirectory() as td:
            kdir = pathlib.Path(td) / 'bez-skenu'
            (kdir / 'strany').mkdir(parents=True)
            (kdir / 'kniha.yaml').write_text('nazev: X\nsken:\n  url_strana: "https://example.org/{sken}"\n', encoding='utf-8')
            with self.assertRaisesRegex(ValueError, r"kniha bez-skenu: chybí povinný klíč 'sken.url_obrazek'"):
                build.build_kniha(kdir, out_root=pathlib.Path(td) / 'docs')


if __name__ == '__main__':
    unittest.main()
