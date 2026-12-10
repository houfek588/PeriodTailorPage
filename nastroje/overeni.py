"""Otisk obsahu strany ověřené člověkem – technická ochrana ověřených stran.

Při ověření (nastroje/overeno_clovekem.py) se do strany uloží `overeno_otisk` = otisk toho, co člověk četl:
bloky (originál, překlad, popisy obrázků), poznámky a náhled z jiného exempláře (`sken_jinde`). Pole stavu
(`stav`, `overeno_*`) ani umístění strany (`id`, `list`, `sken`) do otisku nepatří.

Otisk se počítá z načtených dat, ne z textu souboru: přeformátování YAML, jiné uvozovky, konce řádků nebo
mezery na konci řádků ho nezmění; změna jediného písmene v textu ano.
Používají ho over_strany.py (změna ověřené strany = CHYBA) a build.py (změněná strana se na webu
nezobrazí jako ověřená).
"""
import hashlib
import json

POLE_OBSAHU = ('bloky', 'poznamky', 'sken_jinde')


def _normalizuj(v):
    if isinstance(v, str):
        return '\n'.join(r.rstrip() for r in v.replace('\r\n', '\n').split('\n')).strip()
    if isinstance(v, list):
        return [_normalizuj(x) for x in v]
    if isinstance(v, dict):
        return {str(k): _normalizuj(x) for k, x in v.items() if x is not None}
    return v


def otisk_strany(d):
    """Otisk obsahu strany (16 hex znaků SHA-256) z načteného YAML slovníku."""
    obsah = {k: _normalizuj(d.get(k)) for k in POLE_OBSAHU if d.get(k) not in (None, [], {})}
    data = json.dumps(obsah, ensure_ascii=False, sort_keys=True, separators=(',', ':'), default=str)
    return hashlib.sha256(data.encode('utf-8')).hexdigest()[:16]


def stav_overeni(d):
    """Vrátí (overena_a_platna, chyba). chyba je None, nebo text pro validátor.

    Strana bez overeno_clovekem: true → (False, None).
    Ověřená strana s platným otiskem → (True, None).
    Ověřená strana bez otisku nebo se změněným obsahem → (False, popis problému).
    """
    if d.get('overeno_clovekem') is not True:
        return False, None
    ulozeny = d.get('overeno_otisk')
    kdy = ', '.join(str(x) for x in (d.get('overeno_datum'), d.get('overeno_kdo')) if x)
    if not ulozeny:
        return False, ('ověřená strana nemá overeno_otisk – ověř ji znovu: '
                       'python -I nastroje/overeno_clovekem.py knihy/<kniha> <id>')
    if str(ulozeny) != otisk_strany(d):
        return False, (f'obsah ověřené strany se od ověření ({kdy or "bez data"}) změnil – vrať změnu, '
                       'nebo ji nech člověka zkontrolovat a stranu ověř znovu (overeno_clovekem.py), '
                       'případně ověření zruš (--zrusit)')
    return True, None
