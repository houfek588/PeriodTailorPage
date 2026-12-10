"""Paritní a logické testy JavaScriptu (nastroje/web/app.js) proti Pythonu (nastroje/build.py) přes Node.js."""
import json
import os
import pathlib
import shutil
import subprocess
import sys
import unittest

KOREN = pathlib.Path(__file__).resolve().parent.parent
if str(KOREN) not in sys.path:
    sys.path.insert(0, str(KOREN))

from nastroje import build

APP_JS = KOREN / 'nastroje' / 'web' / 'app.js'
HLEDANI_JS = KOREN / 'nastroje' / 'web' / 'hledani.js'
JADRO_JS = KOREN / 'nastroje' / 'web' / 'jadro.js'


def _spust_node(skript, vstup, soubor=APP_JS):
    node = shutil.which('node')
    if not node:
        if os.environ.get('VYZADOVAT_NODE') == '1':
            raise AssertionError('Node.js není dostupný v PATH, ale VYZADOVAT_NODE=1 (CI)')
        raise unittest.SkipTest('Node.js není dostupný v PATH')
    res = subprocess.run(
        [node, '-e', skript, str(soubor)],
        input=json.dumps(vstup, ensure_ascii=False),
        text=True,
        encoding='utf-8',
        capture_output=True,
        check=True,
    )
    return json.loads(res.stdout)


class TestParitaPyJs(unittest.TestCase):
    def test_norm_de_it_a_plain_shoda(self):
        de_vzorky = [
            'Oberst', 'Kriegßlewt', 'Zeügmaister', 'Veldtleger', 'Büchsenmeister',
            'Hauptmann', 'Fähnrich', 'Straff', 'Stadt', 'Freyheit', 'ſchützen', 'Růhr', 'Måss',
        ]
        it_vzorky = [
            'Artiglieria', 'Artiglierie', 'huomini', 'uomini', 'pezzo', 'pezzi',
            'ſoldati', 'città', 'giustizia', 'vffizio', 'y', 're', 'colubrina',
        ]
        obecne_vzorky = [
            'Cœur', 'œuvres', 'Siège', 'garçon', 'Præsidium', 'Æquus', 'ſoldats',
            'artillería', 'cañón', 'Bataillon', 'Veldtleger', 'Kriegßleut', 'van',
        ]
        en_vzorky = [
            'Corslettes', 'harkabuzers', 'Harquebuzers', 'battayle', 'Battaile', 'ranckes', 'rancke',
            'VVinges', 'fleeue', 'ſleeues', 'footemen', 'Pikes', 'Iustice', 'manyple', 'be', 'ſquare',
        ]
        fr_vzorky = ['Machiauelle', 'liures', 'Cheuaux légers', 'bataille', 'Battaille', 'Gendarmerie', 'pietons', 'Iustice', 'cœur', 'ſoldats', 'Veldtleger']
        plain_vzorky = [
            'Viz [[002r|tabule I]] a **velitel** *čety* {Oberst}[^1].',
            ['první *položka*', 'druhá {Landsknecht}*'],
            '',
            None,
        ]
        skript = (
            "const fs=require('fs');"
            "const api=require(process.argv[1]);"
            "const inp=JSON.parse(fs.readFileSync(0,'utf8'));"
            "console.log(JSON.stringify({"
            "de: inp.de.map(api.normNem),"
            "it: inp.it.map(api.normIt),"
            "obec: inp.obec.map(api.normObecna),"
            "en: inp.en.map(api.vyberNorm('en')),"
            "fr: inp.fr.map(api.vyberNorm('fr')),"
            "frV: api.vyberNorm('fr')('Veldtleger'),"
            "esV: api.vyberNorm('es')('Cauallería'),"
            "laV: api.vyberNorm('la')('Præsidium'),"
            "lig: api.najdiPozici('Le cœur du régiment', 'coeur'),"
            "ss: api.najdiPozici('Die Kriegßleut ziehen', 'kriegssleut'),"
            "plain: inp.plain.map(api.plain)"
            "}));"
        )
        out = _spust_node(skript, {'de': de_vzorky, 'it': it_vzorky, 'obec': obecne_vzorky, 'en': en_vzorky, 'fr': fr_vzorky, 'plain': plain_vzorky})
        self.assertEqual(out['de'], [build.norm_de(s) for s in de_vzorky])
        self.assertEqual(out['it'], [build.norm_it(s) for s in it_vzorky])
        self.assertEqual(out['obec'], [build.norm_obecna(s) for s in obecne_vzorky])
        self.assertEqual(out['en'], [build.norm_en(s) for s in en_vzorky])
        self.assertEqual(build.norm_en('battayle'), build.norm_en('Battaile'))
        self.assertEqual(build.norm_en('ranckes'), build.norm_en('rancke') + 'es')
        self.assertEqual(out['fr'], [build.norm_fr(s) for s in fr_vzorky])
        self.assertEqual(build.norm_fr('Battaille'), build.norm_fr('bataille'))
        self.assertEqual(build.norm_fr('liures'), 'liures')
        # FR nesmí použít německé v→f / dt→t (jen u/v)!
        self.assertEqual(out['frV'], 'ueldtleger')
        # ES: stejná normalizace jako FR (u/v, bez diakritiky, zdvojená písmena)
        self.assertEqual(out['esV'], build.jazyk_info('es')['norm']('Cauallería'))
        self.assertEqual(out['esV'], 'caualeria')
        self.assertEqual(out['laV'], 'praesidium')
        self.assertEqual(out['lig'], {'od': 3, 'do': 7})
        self.assertEqual(out['ss'], {'od': 4, 'do': 14})
        self.assertEqual(out['plain'], [build.plain(s) for s in plain_vzorky])

    def test_najdi_heslo_shoda_s_odvod_tvar(self):
        presne_vse = {'oberst': 'oberst', 'mas': 'maz', 'reuter': 'jezdec'}
        de_map = {
            'oberst': 'oberst', 'obersten': 'oberst', 'oberste': 'oberst',
            'reuter': 'jezdec', 'reutern': 'jezdec',
            'mas': 'maz',  # 'masen' zakázáno (bez_odkazu)
        }
        presne, vyjimky = build.komprimuj_demap(presne_vse, de_map)
        poradi = {k: i for i, k in enumerate(presne)}
        dotazy = ['oberst', 'obersten', 'oberste', 'reuter', 'reutern', 'mas', 'masen', 'neznamy', '']
        skript = (
            "const fs=require('fs');"
            "const api=require(process.argv[1]);"
            "const inp=JSON.parse(fs.readFileSync(0,'utf8'));"
            "const najdi=api.vytvorNajdiHeslo(inp.demap, inp.demapx, inp.koncovky);"
            "console.log(JSON.stringify(inp.dotazy.map(najdi)));"
        )
        out = _spust_node(skript, {
            'demap': presne,
            'demapx': vyjimky,
            'koncovky': list(build.KONCOVKY),
            'dotazy': dotazy,
        })
        ocek = [vyjimky[k] or None if k in vyjimky else build.odvod_tvar(k, presne, poradi) for k in dotazy]
        self.assertEqual(out, ocek)

    def test_tisk_vyber_rozsahu_a_hledani_shod(self):
        # Regresní testy pro Fázi 1:
        # 1) Výběr rodiče v tisku musí zahrnout i jeho podkapitoly.
        # 2) Vyhledávání najde shodu v cs i de v témže bloku a správně namapuje pozici i s diakritikou.
        skript = (
            "const fs=require('fs');"
            "const api=require(process.argv[1]);"
            "const k1a={id:'k1a', u:2, od:2, do:4, rodic:'k1', deti:[]};"
            "const k1b={id:'k1b', u:2, od:4, do:6, rodic:'k1', deti:[]};"
            "const k1={id:'k1', u:1, od:0, do:6, rodic:null, deti:[k1a, k1b]};"
            "const k2={id:'k2', u:1, od:6, do:8, rodic:null, deti:[]};"
            "const oddily=[k1, k1a, k1b, k2];"
            "const pot = api.potomciOddilu(oddily, k1);"
            "const rozCely = api.slucTiskoveRozsahy(pot, 8);"
            "const rozNespoj = api.slucTiskoveRozsahy([k1a, k2], 8);"
            "const shoda = api.najdiPozici('Příliš žluťoučký kůň úpěl ďábelské ódy', 'zlutoucky');"
            "const shodaNfd = api.najdiPozici('P\\u0072\\u030ci\\u0301lis\\u030c z\\u030clut\\u030couc\\u030cky\\u0301', 'zlutoucky');"
            "console.log(JSON.stringify({pot: pot.map(x=>x.id), rozCely, rozNespoj, shoda, shodaNfd}));"
        )
        out = _spust_node(skript, {})
        self.assertEqual(out['pot'], ['k1', 'k1a', 'k1b'])
        self.assertEqual(out['rozCely'], [[0, 6]])
        self.assertEqual(out['rozNespoj'], [[2, 4], [6, 8]])
        self.assertEqual(out['shoda'], {'od': 7, 'do': 16})
        self.assertIsNotNone(out['shodaNfd'])
        self.assertEqual(out['shodaNfd']['od'], 10)

    def test_pozice_bubliny_preklapeni_a_okraje(self):
        skript = (
            "const api=require(process.argv[1]);"
            "const dole = api.vypoctiPoziciBubliny({left:100,top:100,bottom:120}, {w:300,h:120}, {w:800,h:600}, {x:0,y:50});"
            "const nahore = api.vypoctiPoziciBubliny({left:700,top:540,bottom:560}, {w:300,h:120}, {w:800,h:600}, {x:0,y:200});"
            "console.log(JSON.stringify({dole, nahore}));"
        )
        out = _spust_node(skript, {})
        self.assertFalse(out['dole']['nahore'])
        self.assertEqual(out['dole']['top'], 178)   # 50 + 120 + 8
        self.assertTrue(out['nahore']['nahore'])
        self.assertEqual(out['nahore']['top'], 612)  # 200 + 540 - 120 - 8
        self.assertEqual(out['nahore']['left'], 492)  # 800 - 300 - 8 (ořez pravého okraje)

    def test_casti_pro_rozsah(self):
        skript = (
            "const api=require(process.argv[1]);"
            "const casti=[{i:0,od:0,do:250},{i:1,od:250,do:500},{i:2,od:500,do:620}];"
            "console.log(JSON.stringify({"
            "jedna: api.castiProRozsah(casti, 260, 400).map(x=>x.i),"
            "pres: api.castiProRozsah(casti, 240, 260).map(x=>x.i),"
            "vse: api.castiProRozsah(casti, null, null).map(x=>x.i)"
            "}));"
        )
        out = _spust_node(skript, {})
        self.assertEqual(out['jedna'], [1])
        self.assertEqual(out['pres'], [0, 1])
        self.assertEqual(out['vse'], [0, 1, 2])


    def test_rozbor_hashe_ctecky(self):
        """Dotaz s & ? + a neplatné % v hashi: dekóduje se jen cesta, dotaz zůstane pro URLSearchParams."""
        skript = (
            "const api=require(process.argv[1]);"
            "const r=h=>{const x=api.rozeberHash(h);return {c:x.c,q:new URLSearchParams(x.dotaz).get('q'),j:new URLSearchParams(x.dotaz).get('j')};};"
            "console.log(JSON.stringify(["
            "r('#/hledat?q='+encodeURIComponent('a&b ?c+d 100%')+'&j=de'),"
            "r('#/kap/o-uradu/12'), r('#/heslo/50%'), r('#/heslo/'+encodeURIComponent('máz')), r(''), r('#/')]));"
        )
        out = _spust_node(skript, {})
        self.assertEqual(out[0], {'c': ['hledat'], 'q': 'a&b ?c+d 100%', 'j': 'de'})
        self.assertEqual(out[1]['c'], ['kap', 'o-uradu', '12'])
        self.assertEqual(out[2]['c'], ['heslo', '50%'])          # neplatné % nevyhodí výjimku
        self.assertEqual(out[3]['c'], ['heslo', 'máz'])
        self.assertEqual(out[4]['c'], [''])
        self.assertEqual(out[5]['c'], [''])


class TestHledaniJs(unittest.TestCase):
    """Čisté funkce stránky Hledání (nastroje/web/hledani.js) a sdíleného jádra (jadro.js)."""

    def test_stavy_stran_jeden_zdroj(self):
        skript = "const J=require(process.argv[1]);console.log(JSON.stringify([J.STAVY, J.STAVY_KRATCE]));"
        stavy, kratce = _spust_node(skript, {}, JADRO_JS)
        self.assertEqual(set(stavy), {'zkontrolovano', 'prelozeno', 'castecne', 'chybi_preklad', 'chybi_original'})
        self.assertEqual(set(kratce), set(stavy))
        self.assertEqual(kratce['prelozeno'], 'přeloženo')

    def test_stoleti(self):
        skript = ("const J=require(process.argv[1]);"
                  "console.log(JSON.stringify(['1528','1601','1600','kolem 1588','asi 1530?','',null,'1700'].map(J.stoleti)));")
        self.assertEqual(_spust_node(skript, {}, JADRO_JS), [16, 17, 16, 16, 16, None, None, 17])

    def test_alt_text_obrazku(self):
        skript = (
            "const J=require(process.argv[1]);"
            "console.log(JSON.stringify(["
            "J.altText('Dělo s mířidly C a D. Zorná čára {linea uisuale}[^2] vede přes [[030r|stranu 30]].'),"
            "J.altText('**Erb** {Wappen} města'),"
            "J.altText(''),"
            "J.altText('slovo '.repeat(60))]));"
        )
        out = _spust_node(skript, {}, JADRO_JS)
        self.assertEqual(out[0], 'Dělo s mířidly C a D.')       # jen první věta, bez značek
        self.assertEqual(out[1], 'Erb města')                   # bez [termínů] a **
        self.assertEqual(out[2], 'vyobrazení')
        self.assertLessEqual(len(out[3]), 141)
        self.assertTrue(out[3].endswith('…'))

    def test_stav_hash_tam_a_zpet(self):
        skript = (
            "const H=require(process.argv[1]);"
            "const a=H.nactiStav('#q=%C5%A1turm&jazyk=de&stoleti=16&j=cs','');"
            "const b=H.nactiStav('','?q=Feldhauptman');"
            "const c=H.nactiStav('#heslo/polni-hejtman','');"
            "const d=H.nactiStav('#q=x&j=nesmysl','');"
            "console.log(JSON.stringify({a, b, c, d, ha: H.stavNaHash(a), hb: H.stavNaHash(b), prazdny: H.stavNaHash(H.nactiStav('',''))}));"
        )
        out = _spust_node(skript, {}, HLEDANI_JS)
        self.assertEqual(out['a'], {'q': 'šturm', 'jazyk': 'de', 'stoleti': '16', 'j': 'cs', 'heslo': None})
        self.assertEqual(out['b']['q'], 'Feldhauptman')
        self.assertEqual(out['c']['heslo'], 'polni-hejtman')
        self.assertEqual(out['d']['j'], 'cs')   # výchozí: hledání v překladu
        self.assertEqual(out['ha'], '#q=%C5%A1turm&jazyk=de&stoleti=16')   # j=cs je výchozí
        self.assertEqual(out['hb'], '#q=Feldhauptman')
        self.assertEqual(out['prazdny'], '')

    def test_filtry_a_hledani_v_textu_a_glosari(self):
        skript = (
            "const H=require(process.argv[1]);"
            "const knihy=[{id:'a',jazyk:'de',rok:1564},{id:'b',jazyk:'it',rok:'1528'},{id:'c',jazyk:'de',rok:1615}];"
            "const f=st=>H.filtrujKnihy(knihy,Object.assign({jazyk:'vse',stoleti:'vse'},st)).map(k=>k.id);"
            "const text={b:[['Šturmhaubu nosí hejtman.','Sturmhaub tregt der Hauptman.',0,0],['Nic.','Nichts.',0,1],['Polní hejtman','Feldhauptman',1,1]]};"
            "const vse=H.hledejVKnize(text,'hejtman','vse');"
            "const orig=H.hledejVKnize(text,'hauptman','de');"
            "const cs=H.hledejVKnize(text,'hauptman','cs');"
            "const lim=H.hledejVKnize(text,'hejtman','cs',1);"
            "const glosar=[{id:'h',cs:'polní hejtman',tvary:{de:['Feldhauptman']},knihy:[[0,3]]},{id:'s',cs:'šturmhaub',tvary:{},knihy:[[1,2]]}];"
            "console.log(JSON.stringify({"
            "de:f({jazyk:'de'}), st16:f({stoleti:'16'}), it17:f({jazyk:'it',stoleti:'17'}),"
            "vse, orig, cs, lim,"
            "g1:H.hledejGlosar(glosar,'feldhaupt',null).map(h=>h.id),"
            "g2:H.hledejGlosar(glosar,'sturm',new Set([0])).map(h=>h.id),"
            "g3:H.hledejGlosar(glosar,'',new Set([1])).map(h=>h.id)"
            "}));"
        )
        out = _spust_node(skript, {}, HLEDANI_JS)
        self.assertEqual(out['de'], ['a', 'c'])
        self.assertEqual(out['st16'], ['a', 'b'])
        self.assertEqual(out['it17'], [])
        self.assertEqual(out['vse']['pocet'], 2)
        self.assertEqual(out['vse']['vys'][0], {'i': 0, 'jaz': 0, 'od': 16, 'do': 23})
        self.assertEqual(out['orig']['pocet'], 2)
        self.assertTrue(all(v['jaz'] == 1 for v in out['orig']['vys']))
        self.assertEqual(out['cs']['pocet'], 0)
        self.assertEqual((out['lim']['pocet'], len(out['lim']['vys'])), (2, 1))
        self.assertEqual(out['g1'], ['h'])
        self.assertEqual(out['g2'], [])
        self.assertEqual(out['g3'], ['s'])


if __name__ == '__main__':
    unittest.main()
