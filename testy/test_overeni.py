"""Testy ochrany ověřených stran (overeno_otisk): nastroje/overeni.py, overeno_clovekem.py, over_strany.py, build.py."""
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

import yaml

KOREN = pathlib.Path(__file__).resolve().parent.parent
if str(KOREN) not in sys.path:
    sys.path.insert(0, str(KOREN))

from nastroje import build, over_strany
from nastroje.overeni import otisk_strany, stav_overeni

STRANA = (
    'id: 001r\n'
    'sken: 1\n'
    'list: I\n'
    'strana: recto\n'
    'stav: zkontrolovano\n'
    'overeno_clovekem: false\n'
    'bloky:\n'
    '- typ: odstavec\n'
    '  de: |-\n'
    '    Der Oberst regiert das Regiment.\n'
    '  cs: |-\n'
    '    Plukovník {Oberst} velí pluku.[^1]\n'
    'poznamky:\n'
    '- n: 1\n'
    '  text: Poznámka.\n'
)


def _kniha(root):
    # struktura projektu <root>/knihy/kniha + prázdný <root>/glosar: sdílený glosář se nehledá mimo dočasnou složku
    (root / 'glosar').mkdir()
    k = root / 'knihy' / 'kniha'
    (k / 'strany').mkdir(parents=True)
    (k / 'obrazky').mkdir()
    (k / 'kniha.yaml').write_text(
        'id: kniha\nnazev: Test\nnazev_orig: Test\nautor: Autor\nrok: 1555\njazyk: de\nvydani: Praha\n'
        'sken:\n  instituce: Test\n  id: t\n  url_dilo: https://example.org/\n'
        '  url_strana: https://example.org/{sken}\n  url_obrazek: https://example.org/{sken}/{sirka}.jpg\n',
        encoding='utf-8')
    (k / 'glosar.yaml').write_text('hesla: []\n', encoding='utf-8')
    (k / 'strany' / '001r.yaml').write_text(STRANA, encoding='utf-8')
    return k


def _over(k, *args):
    return subprocess.run([sys.executable, '-I', str(KOREN / 'nastroje' / 'overeno_clovekem.py'), str(k), *args],
                          capture_output=True, text=True, encoding='utf-8', cwd=KOREN)


class TestOtisk(unittest.TestCase):
    def test_formatovani_otisk_nemeni(self):
        d = yaml.safe_load(STRANA)
        jinak = STRANA.replace('Der Oberst regiert das Regiment.', 'Der Oberst regiert das Regiment.   ')
        jinak = jinak.replace("  text: Poznámka.\n", "  text: 'Poznámka.'\n").replace('\n', '\r\n')
        self.assertEqual(otisk_strany(d), otisk_strany(yaml.safe_load(jinak)))

    def test_zmena_textu_meni_otisk(self):
        d = yaml.safe_load(STRANA)
        zmena = yaml.safe_load(STRANA.replace('velí pluku', 'velí regimentu'))
        self.assertNotEqual(otisk_strany(d), otisk_strany(zmena))
        poznamka = yaml.safe_load(STRANA.replace('Poznámka.', 'Poznámka!'))
        self.assertNotEqual(otisk_strany(d), otisk_strany(poznamka))

    def test_stav_ani_overeni_do_otisku_nepatri(self):
        d = yaml.safe_load(STRANA)
        jine = dict(d, stav='prelozeno', overeno_clovekem=True, overeno_datum='2026-01-01', list='II')
        self.assertEqual(otisk_strany(d), otisk_strany(jine))

    def test_stav_overeni(self):
        d = yaml.safe_load(STRANA)
        self.assertEqual(stav_overeni(d), (False, None))
        d.update(overeno_clovekem=True)
        self.assertFalse(stav_overeni(d)[0])
        self.assertIn('nemá overeno_otisk', stav_overeni(d)[1])
        d['overeno_otisk'] = otisk_strany(d)
        self.assertEqual(stav_overeni(d), (True, None))
        d['bloky'][0]['cs'] = 'Plukovník velí.'
        self.assertFalse(stav_overeni(d)[0])
        self.assertIn('změnil', stav_overeni(d)[1])


class TestOchranaVNastrojich(unittest.TestCase):
    def test_overeni_zmena_a_zruseni(self):
        with tempfile.TemporaryDirectory() as td:
            k = _kniha(pathlib.Path(td))
            f = k / 'strany' / '001r.yaml'
            r = _over(k, '001r', '--kdo', 'Tester')
            self.assertEqual(r.returncode, 0, r.stderr)
            d = yaml.safe_load(f.read_text(encoding='utf-8'))
            self.assertTrue(d['overeno_clovekem'])
            self.assertEqual(d['overeno_otisk'], otisk_strany(d))
            self.assertEqual(over_strany.zkontroluj_knihu(k)[1], 0)

            # agent změní ověřenou stranu → CHYBA ve validátoru, na webu není ověřená
            f.write_text(f.read_text(encoding='utf-8').replace('velí pluku', 'velí regimentu'), encoding='utf-8')
            _, chyb, _, zpravy = over_strany.zkontroluj_knihu(k)
            self.assertEqual(chyb, 1)
            self.assertTrue(any('změnil' in z for z in zpravy))
            r = _over(k, '--prehled')
            self.assertIn('obsah se od ověření změnil', r.stdout)
            out = pathlib.Path(td) / 'docs'
            build.build_kniha(k, out_root=out)
            data = json.loads((out / 'kniha' / 'data.js').read_text(encoding='utf-8')
                              .removeprefix('window.EDICE = ').rstrip().rstrip(';'))
            self.assertEqual(data['overeno'], 0)

            # člověk změnu schválí → nové ověření přepočítá otisk
            _over(k, '001r')
            self.assertEqual(over_strany.zkontroluj_knihu(k)[1], 0)
            build.build_kniha(k, out_root=out)
            data = json.loads((out / 'kniha' / 'data.js').read_text(encoding='utf-8')
                              .removeprefix('window.EDICE = ').rstrip().rstrip(';'))
            self.assertEqual(data['overeno'], 1)

            # zrušení odstraní i otisk
            _over(k, '001r', '--zrusit')
            d = yaml.safe_load(f.read_text(encoding='utf-8'))
            self.assertFalse(d['overeno_clovekem'])
            self.assertNotIn('overeno_otisk', d)
            self.assertEqual(over_strany.zkontroluj_knihu(k)[1:3], (0, 0))

    def test_overena_strana_bez_otisku_je_chyba(self):
        with tempfile.TemporaryDirectory() as td:
            k = _kniha(pathlib.Path(td))
            f = k / 'strany' / '001r.yaml'
            f.write_text(STRANA.replace('overeno_clovekem: false', "overeno_clovekem: true\novereno_datum: '2026-01-01'"),
                         encoding='utf-8')
            _, chyb, _, zpravy = over_strany.zkontroluj_knihu(k)
            self.assertEqual(chyb, 1)
            self.assertTrue(any('nemá overeno_otisk' in z for z in zpravy))


if __name__ == '__main__':
    unittest.main()
