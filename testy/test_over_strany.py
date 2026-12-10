"""Jednotkové testy pro nastroje/over_strany.py."""
import pathlib
import sys
import tempfile
import unittest

KOREN = pathlib.Path(__file__).resolve().parent.parent
if str(KOREN) not in sys.path:
    sys.path.insert(0, str(KOREN))

from nastroje import over_glosar_odkazy, over_strany


class TestOverStrany(unittest.TestCase):
    def _zaklad(self, root):
        # struktura projektu <root>/knihy/kniha + prázdný <root>/glosar: sdílený glosář se nehledá mimo dočasnou složku
        (root / 'glosar').mkdir()
        k = root / 'knihy' / 'kniha'
        (k / 'strany').mkdir(parents=True)
        (k / 'obrazky').mkdir(parents=True)
        (k / 'kniha.yaml').write_text('id: kniha\njazyk: de\n', encoding='utf-8')
        (k / 'glosar.yaml').write_text('hesla: []\n', encoding='utf-8')
        return k

    def test_chybejici_drevorez_varuje_a_v_prisnem_selze(self):
        with tempfile.TemporaryDirectory() as td:
            k = self._zaklad(pathlib.Path(td))
            (k / 'strany' / '001r.yaml').write_text(
                'id: 001r\n'
                'sken: 1\n'
                'stav: prelozeno\n'
                'overeno_clovekem: false\n'
                'bloky:\n'
                '  - typ: obrazek\n'
                '    soubor: drevorez-1.jpg\n'
                '    popis: "Ukázka"\n',
                encoding='utf-8',
            )
            _, err_norm, warn_norm, _ = over_strany.zkontroluj_knihu(k, prisne=False)
            self.assertEqual(err_norm, 0)
            self.assertGreaterEqual(warn_norm, 1)

            _, err_prisne, _, zpravy = over_strany.zkontroluj_knihu(k, prisne=True)
            self.assertEqual(err_prisne, 1)
            self.assertTrue(any('drevorez-1.jpg' in z and 'CHYBA' in z for z in zpravy))

    def test_neplatny_odkaz_a_poznamka(self):
        with tempfile.TemporaryDirectory() as td:
            k = self._zaklad(pathlib.Path(td))
            (k / 'strany' / '001r.yaml').write_text(
                'id: 001r\n'
                'sken: 1\n'
                'stav: zkontrolovano\n'
                'overeno_clovekem: false\n'
                'bloky:\n'
                '  - typ: odstavec\n'
                '    de: "Text"\n'
                '    cs: "Viz [[neexistuje|zde]][^9]"\n',
                encoding='utf-8',
            )
            _, err, _, zpravy = over_strany.zkontroluj_knihu(k, prisne=True)
            self.assertEqual(err, 2)
            self.assertTrue(any('neexistující stranu' in z for z in zpravy))
            self.assertTrue(any('neexistující poznámku' in z for z in zpravy))

    def test_pole_orig_pro_dalsi_jazyky(self):
        with tempfile.TemporaryDirectory() as td:
            k = self._zaklad(pathlib.Path(td))
            (k / 'kniha.yaml').write_text('id: kniha\njazyk: fr\n', encoding='utf-8')
            (k / 'strany' / '001r.yaml').write_text(
                'id: 001r\nsken: 1\nstav: zkontrolovano\novereno_clovekem: false\n'
                'bloky:\n  - typ: odstavec\n    orig: "Le cœur du bastion."\n    cs: "Jádro bašty."\n',
                encoding='utf-8',
            )
            _, err, _, zpravy = over_strany.zkontroluj_knihu(k, prisne=True)
            self.assertEqual(err, 0, zpravy)

    def test_zakaz_plati_jen_pro_svuj_pojem_v_originalu(self):
        """„desátník“ je chyba jen tam, kde originál mluví o rotmistrovi (Rottmeister), ne u Corporal."""
        with tempfile.TemporaryDirectory() as td:
            k = self._zaklad(pathlib.Path(td))
            (k / 'glosar.yaml').write_text(
                'hesla:\n'
                '  - id: rotmistr\n    cs: rotmistr\n    de: [Rottmeister]\n    nepouzivat: [desátník]\n'
                '  - id: korporal\n    cs: desátník\n    de: [Corporal]\n'
                '  - id: nejvyssi\n    cs: nejvyšší polní hejtman\n    de: [Oberst Hauptman]\n'
                '    nepouzivat: [vrchní velitel]\n',
                encoding='utf-8',
            )
            (k / 'strany' / '001r.yaml').write_text(
                'id: 001r\nsken: 1\nstav: zkontrolovano\novereno_clovekem: false\n'
                'bloky:\n'
                '  - typ: odstavec\n    de: "Der Corporal soll wachen."\n    cs: "Desátník {Corporal} má bdít."\n'
                '  - typ: odstavec\n    de: "Die Rottmeistern sollen wachen."\n    cs: "Desátníci mají bdít; desátník bdí."\n'
                '  - typ: odstavec\n    de: "Der Oberst Hauptman gebeut."\n    cs: "Vrchní velitel přikazuje."\n'
                '  - typ: odstavec\n    de: "Der Oberst gebeut."\n    cs: "Vrchní velitel přikazuje."\n'
                '  - typ: odstavec\n    de: "Er gebeut."\n    cs: "Desátník {Rottmeister} přikazuje."\n',
                encoding='utf-8',
            )
            _, err, warn, zpravy = over_strany.zkontroluj_knihu(k, prisne=True)
            self.assertEqual(err, 0, zpravy)
            terminologie = [z for z in zpravy if 'podle glosáře' in z]
            self.assertEqual(len(terminologie), 3, terminologie)
            self.assertTrue(any('blok 2' in z and '„Rottmeistern“' in z for z in terminologie))   # tvar s koncovkou
            self.assertTrue(any('blok 3' in z and '„Oberst Hauptman“' in z for z in terminologie))  # víceslovný tvar
            self.assertTrue(any('blok 5' in z and '„Rottmeister“' in z for z in terminologie))   # jen {Termín}
            self.assertFalse(any('blok 1' in z or 'blok 4' in z for z in terminologie))

    def test_delsi_slovni_spojeni_ma_prednost(self):
        """„Oberste Feldhauptman“ = nejvyšší polní hejtman; samotné „Feldhauptman“ v něm se nepočítá jako polní hejtman."""
        with tempfile.TemporaryDirectory() as td:
            k = self._zaklad(pathlib.Path(td))
            (k / 'glosar.yaml').write_text(
                'hesla:\n'
                '  - id: polni-hejtman\n    cs: polní hejtman\n    de: [Feldhauptman]\n'
                '    nepouzivat: [nejvyšší polní hejtman]\n'
                '  - id: nejvyssi-polni-hejtman\n    cs: nejvyšší polní hejtman\n    de: [Oberste Feldhauptman]\n',
                encoding='utf-8',
            )
            (k / 'strany' / '001r.yaml').write_text(
                'id: 001r\nsken: 1\nstav: zkontrolovano\novereno_clovekem: false\n'
                'bloky:\n'
                '  - typ: odstavec\n    de: "Der Oberste Feldhauptman gebeut."\n    cs: "Nejvyšší polní hejtman přikazuje."\n'
                '  - typ: odstavec\n    de: "Der Feldhauptman gebeut."\n    cs: "Nejvyšší polní hejtman přikazuje."\n',
                encoding='utf-8',
            )
            _, _, _, zpravy = over_strany.zkontroluj_knihu(k, prisne=True)
            terminologie = [z for z in zpravy if 'podle glosáře' in z]
            self.assertEqual(len(terminologie), 1, terminologie)
            self.assertIn('blok 2', terminologie[0])

    def test_over_glosar_odkazy_najde_nefunkcni_a_uzna_platne(self):
        with tempfile.TemporaryDirectory() as td:
            k = self._zaklad(pathlib.Path(td))
            (k / 'glosar.yaml').write_text(
                'hesla:\n'
                '  - id: oberst\n'
                '    cs: plukovník\n'
                '    de: [Oberst]\n',
                encoding='utf-8',
            )
            (k / 'strany' / '001r.yaml').write_text(
                'id: 001r\nsken: 100\nlist: XLVI\nstrana: verso\nstav: zkontrolovano\novereno_clovekem: false\n'
                'bloky:\n'
                '  - typ: odstavec\n'
                '    de: "Der Obersten gespitzt."\n'
                '    cs: "Plukovník {Obersten} má šik zahrocený {gespitzt}[^1]."\n'
                'poznamky:\n'
                '  - n: 1\n'
                '    text: "Srov. {schalcks aug}."\n',
                encoding='utf-8',
            )
            vysl = over_glosar_odkazy.zkontroluj_knihu(k)
            self.assertEqual(vysl['celkem_odkazu'], 3)
            self.assertEqual([x['term'] for x in vysl['nefunkcni']], ['gespitzt', 'schalcks aug'])
            self.assertEqual(vysl['nefunkcni'][0]['sken'], 100)
            self.assertEqual(vysl['nefunkcni'][1]['misto'], 'poznámka 1')


if __name__ == '__main__':
    unittest.main()
