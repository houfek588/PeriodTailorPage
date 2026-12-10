"""Testy třívrstvého sdíleného glosáře (glosar/zaklad.yaml + glosar/jazyky/*.yaml + knihy/*/glosar.yaml).

Strukturální kontroly jsou obecné (platí pro každý projekt); kontroly konkrétních rozhodnutí tohoto projektu
(očekávaná hesla, povinné jazykové vrstvy) jsou v datech: glosar/kontroly.yaml. Bez dat se testy přeskočí.
"""
import pathlib
import sys
import tempfile
import unittest
import yaml

KOREN = pathlib.Path(__file__).resolve().parent.parent
if str(KOREN) not in sys.path:
    sys.path.insert(0, str(KOREN))

from nastroje import build, glosar_io

GLOSAR_DIR = KOREN / 'glosar'
KNIHY_DIR = KOREN / 'knihy'
KONTROLY = GLOSAR_DIR / 'kontroly.yaml'


def knihy():
    """Složky knih (knihy/<kniha>/kniha.yaml); bez složky knihy/ prázdný seznam."""
    return sorted(d for d in KNIHY_DIR.iterdir() if (d / 'kniha.yaml').exists()) if KNIHY_DIR.is_dir() else []


def kolize_tvaru(hesla, norm):
    """Vrátí {normalizovaný tvar: [id hesel v pořadí]} pro tvary, které vedou na víc než jedno heslo.

    `hesla` je posloupnost dvojic (id, seznam tvarů) v pořadí, v jakém je čte build – první id vyhrává
    (build.py: de_map.setdefault).
    """
    mapa = {}
    for hid, tvary in hesla:
        for t in tvary or []:
            ids = mapa.setdefault(norm(t), [])
            if hid not in ids:
                ids.append(hid)
    return {k: ids for k, ids in mapa.items() if len(ids) > 1}


class TestSdilenaStrukturaGlosare(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not (GLOSAR_DIR / 'zaklad.yaml').exists():
            raise unittest.SkipTest('glosar/zaklad.yaml neexistuje – projekt nemá sdílený glosář')
        cls.zaklad = yaml.safe_load((GLOSAR_DIR / 'zaklad.yaml').read_text(encoding='utf-8')) or {}
        cls.zaklad_ids = {h['id']: h for h in cls.zaklad.get('hesla') or []}

    def test_zaklad_bez_duplicit_a_platne_kategorie(self):
        kategorie = self.zaklad.get('kategorie') or {}
        if self.zaklad.get('hesla'):
            self.assertGreater(len(kategorie), 0, 'glosar/zaklad.yaml má hesla, ale žádné kategorie')
        videne = set()
        videne_cs = {}
        for h in self.zaklad.get('hesla') or []:
            hid = h['id']
            self.assertTrue(hid.isascii(), f'Ne-ASCII id v glosar/zaklad.yaml: {hid}')
            self.assertNotIn(hid, videne, f'Duplicitní id v glosar/zaklad.yaml: {hid}')
            videne.add(hid)
            cs = str(h.get('cs') or '').strip()
            self.assertTrue(cs, f'Chybí cs u {hid}')
            cs_k = cs.lower()
            self.assertNotIn(cs_k, videne_cs, f'Duplicitní české heslo „{cs}“ pod dvěma id: {videne_cs.get(cs_k)} a {hid}')
            videne_cs[cs_k] = hid
            self.assertIn(h.get('kategorie'), kategorie, f'Neznámá kategorie u {hid}: {h.get("kategorie")}')
            self.assertNotIn('de', h, f'Jazykové pole de nepatří do zaklad.yaml ({hid})')
            self.assertNotIn('tvary', h, f'Jazykové pole tvary nepatří do zaklad.yaml ({hid})')

    def test_rozhodnuti_projektu(self):
        """Přijatá rozhodnutí glosáře (glosar/kontroly.yaml): očekávaná česká hesla, zrušená id, povinné vrstvy."""
        if not KONTROLY.exists():
            self.skipTest('glosar/kontroly.yaml neexistuje – projekt nemá zapsaná rozhodnutí ke kontrole')
        kontroly = yaml.safe_load(KONTROLY.read_text(encoding='utf-8')) or {}
        for hid, cs in (kontroly.get('hesla') or {}).items():
            with self.subTest(heslo=hid):
                self.assertIn(hid, self.zaklad_ids, f'Heslo {hid} z kontroly.yaml chybí v glosar/zaklad.yaml')
                self.assertEqual(self.zaklad_ids[hid]['cs'], cs)
        for hid in kontroly.get('nesmi_existovat') or []:
            self.assertNotIn(hid, self.zaklad_ids, f'Zrušené heslo {hid} je zpět v glosar/zaklad.yaml')
        for jazyk in kontroly.get('jazykove_vrstvy') or []:
            with self.subTest(jazyk=jazyk):
                sf = GLOSAR_DIR / 'jazyky' / f'{jazyk}.yaml'
                self.assertTrue(sf.exists(), f'Chybí jazyková vrstva {sf.name}')
                data = yaml.safe_load(sf.read_text(encoding='utf-8')) or {}
                self.assertGreater(len(data.get('tvary') or {}), 0, f'Prázdné tvary v {sf.name}')

    def test_jazykove_vrstvy_bez_osirelych_klicu(self):
        for sf in sorted((GLOSAR_DIR / 'jazyky').glob('*.yaml')):
            data = yaml.safe_load(sf.read_text(encoding='utf-8')) or {}
            tvary = data.get('tvary') or {}
            for hid, seznam in tvary.items():
                self.assertIn(hid, self.zaklad_ids, f'Osiřelé id „{hid}“ v {sf.name} (chybí v zaklad.yaml)')
                self.assertIsInstance(seznam, list)
                self.assertGreater(len(seznam), 0, f'Prázdný seznam tvarů pro {hid} v {sf.name}')

    def test_knizni_glosare_slouceni_a_bez_duplicit(self):
        for k in knihy():
            with self.subTest(kniha=k.name):
                lok_f = k / 'glosar.yaml'   # knižní glosář je nepovinný
                lok = (yaml.safe_load(lok_f.read_text(encoding='utf-8')) or {}) if lok_f.exists() else {}
                lok_ids = [h['id'] for h in lok.get('hesla') or []]
                self.assertEqual(len(lok_ids), len(set(lok_ids)), f'Duplicitní id v {k.name}/glosar.yaml')

                slouc = glosar_io.nacti_glosar(k)
                kats = slouc['kategorie']
                for h in slouc['hesla']:
                    self.assertTrue(h.get('cs'), f'{k.name}: chybí cs u {h["id"]}')
                    self.assertIn(h.get('kategorie'), kats, f'{k.name}: neznámá kategorie u {h["id"]}')

    def _deklarovane_kolize(self, data, norm, soubor):
        """Načte `homonyma` a `k_rozhodnuti` z jazykové vrstvy jako {norm. tvar: (seznam, množina id)}."""
        dekl = {}
        for seznam in ('homonyma', 'k_rozhodnuti'):
            for tvar, ids in (data.get(seznam) or {}).items():
                k = norm(tvar)
                self.assertNotIn(k, dekl, f'{soubor}: tvar „{tvar}“ je v `homonyma` i `k_rozhodnuti` (nebo dvakrát)')
                self.assertIsInstance(ids, list, f'{soubor}: {seznam}.{tvar} musí být seznam id')
                for hid in ids:
                    self.assertIn(hid, self.zaklad_ids, f'{soubor}: {seznam}.{tvar} – neznámé id „{hid}“')
                dekl[k] = (seznam, set(ids), tvar)
        return dekl

    def test_kolize_tvaru_jsou_rozhodnute(self):
        """Tvar originálu, který po normalizaci vede na dvě hesla, musí být vědomé rozhodnutí (GLOSAR.md § 5, bod 3).

        Každá kolize v glosar/jazyky/<jazyk>.yaml je uvedena v `homonyma` nebo `k_rozhodnuti` a žádný záznam tam
        není navíc. Knižní vrstvu netestujeme: glosar_io řadí knižní hesla vždy první, takže kolizi, kterou
        přidá kniha, vždy vědomě vyhraje knižní heslo.
        """
        for sf in sorted((GLOSAR_DIR / 'jazyky').glob('*.yaml')):
            jazyk = sf.stem
            norm = build.jazyk_info(jazyk)['norm']
            data = yaml.safe_load(sf.read_text(encoding='utf-8')) or {}
            dekl = self._deklarovane_kolize(data, norm, sf.name)
            skutecne = kolize_tvaru((data.get('tvary') or {}).items(), norm)

            nove = [f'{k}: {ids}' for k, ids in sorted(skutecne.items()) if k not in dekl]
            self.assertFalse(nove, f'{sf.name}: nové kolize tvarů (tvar → více hesel). Odeber tvar z jednoho hesla, '
                                   f'nebo kolizi zapiš do `homonyma`: ' + '; '.join(nove))
            zastarale = [f'{t} ({seznam}: {sorted(ids)})' for k, (seznam, ids, t) in sorted(dekl.items())
                         if set(skutecne.get(k, [])) != ids]
            self.assertFalse(zastarale, f'{sf.name}: záznamy kolizí, které už neplatí nebo nesedí id '
                                        f'(smaž je nebo oprav seznam id): ' + '; '.join(zastarale))


class TestGlosarMergeLogika(unittest.TestCase):
    def test_detekce_kolizi_tvaru(self):
        hesla = [('falkonet', ['Falckonet', 'Falkonet']), ('falkona', ['Falckona', 'Falckonet']),
                 ('lafeta', ['Laden']), ('pazba', ['Laden', 'Schafft'])]
        kol = kolize_tvaru(hesla, build.norm_de)
        self.assertEqual(kol, {'falckonet': ['falkonet', 'falkona'], 'laden': ['lafeta', 'pazba']})
        # pořadí id = pořadí v glosáři, první vyhrává stejně jako v build.py
        # kolize se hledá až po normalizaci (dt → t, v → f, ü → u)
        self.assertEqual(kolize_tvaru([('a', ['Feldtgeschütz']), ('b', ['Veltgeschütz'])], build.norm_de),
                         {'feltgeschutz': ['a', 'b']})
        self.assertEqual(kolize_tvaru([('most', ['ponte']), ('bod', ['punto'])], build.norm_it), {})


    def test_trivrstve_slouceni_a_priorita_knihy(self):
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td)
            gdir = root / 'glosar'
            (gdir / 'jazyky').mkdir(parents=True)
            kdir = root / 'knihy' / 'demo-1600'
            kdir.mkdir(parents=True)

            (gdir / 'zaklad.yaml').write_text(
                'kategorie:\n  zbrane: Zbraně\n  delostrelectvo: Dělostřelectvo\n'
                'hesla:\n'
                '  - id: lafeta\n    cs: lafeta\n    kategorie: delostrelectvo\n    nepouzivat: [pažba]\n'
                '  - id: pazba\n    cs: pažba\n    kategorie: zbrane\n'
                '  - id: vyradit-me\n    cs: staré\n    kategorie: zbrane\n',
                encoding='utf-8',
            )
            (gdir / 'jazyky' / 'de.yaml').write_text(
                'bez_odkazu: [Massen]\n'
                'tvary:\n  lafeta: [Laden, Laffete]\n  pazba: [Schafft]\n',
                encoding='utf-8',
            )
            (kdir / 'kniha.yaml').write_text('id: demo-1600\njazyk: de\n', encoding='utf-8')
            (kdir / 'glosar.yaml').write_text(
                'bez_odkazu: [Zug]\n'
                'hesla:\n'
                '  - id: pazba\n    tvary: [Laden]\n'
                '  - id: vyradit-me\n    vynechat: true\n'
                '  - id: mistni-pan\n    cs: Místní pán\n    kategorie: zbrane\n    tvary: [Herr]\n',
                encoding='utf-8',
            )

            g = glosar_io.nacti_glosar(kdir, glosar_dir=gdir)
            self.assertEqual(g['bez_odkazu'], ['Massen', 'Zug'])
            poradi = [h['id'] for h in g['hesla']]
            self.assertNotIn('vyradit-me', poradi)
            # Knižní prioritní heslo pazba musí být před sdíleným lafeta (homonymum Laden)
            self.assertLess(poradi.index('pazba'), poradi.index('lafeta'))
            mapa = {h['id']: h for h in g['hesla']}
            self.assertEqual(mapa['pazba']['de'], ['Laden', 'Schafft'])
            self.assertEqual(mapa['mistni-pan']['de'], ['Herr'])

            # Neexistující jazykový soubor (fr.yaml) nesmí vyvolat chybu
            g_fr = glosar_io.nacti_glosar(kdir, jazyk='fr', glosar_dir=gdir)
            self.assertIn('pazba', {h['id'] for h in g_fr['hesla']})


if __name__ == '__main__':
    unittest.main()
