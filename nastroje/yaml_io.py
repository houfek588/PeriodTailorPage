"""Jednotné načítání a ukládání YAML (strany, glosáře, kniha.yaml).

Načítání: rychlý C parser (libyaml), je-li k dispozici – jinak čistý Python (stejný výsledek, jen pomaleji);
stejný loader používá build.py (`build.nacti_yaml`).
Ukládání stran: dlouhé odstavce jako literal bloky `|-`, UTF-8 bez zalomení řádků; konce řádků existujícího
souboru (LF / CRLF) zůstávají zachované, nový soubor dostane LF (v gitu se ukládá LF, viz .gitattributes).
"""
import yaml

LOADER = getattr(yaml, 'CSafeLoader', yaml.SafeLoader)


def nacti_text(text):
    """Načte YAML z řetězce (prázdný dokument → None)."""
    return yaml.load(text, Loader=LOADER)


def nacti(cesta, vychozi=None):
    """Načte YAML soubor v UTF-8; prázdný soubor → `vychozi`."""
    d = nacti_text(cesta.read_text(encoding='utf-8'))
    return vychozi if d is None else d


class Dumper(yaml.SafeDumper):
    pass


def _str(dumper, s):
    if '\n' in s or len(s) > 70:
        return dumper.represent_scalar('tag:yaml.org,2002:str', s, style='|')
    return dumper.represent_scalar('tag:yaml.org,2002:str', s)


Dumper.add_representer(str, _str)


def konec_radku(path):
    """Konec řádku existujícího souboru ('\\r\\n' nebo '\\n'); neexistující soubor → '\\n'."""
    try:
        with open(path, 'rb') as f:
            return '\r\n' if b'\r\n' in f.read(65536) else '\n'
    except FileNotFoundError:
        return '\n'


def dump(obj, path):
    """Zapíše slovník strany do YAML souboru s ořezem koncových mezer (kvůli literal stylu)."""
    def fix(o):
        if isinstance(o, dict):
            return {k: fix(v) for k, v in o.items()}
        if isinstance(o, list):
            return [fix(v) for v in o]
        if isinstance(o, str):
            return '\n'.join(x.rstrip() for x in o.split('\n')).strip()
        return o

    path.write_text(
        yaml.dump(fix(obj), Dumper=Dumper, allow_unicode=True, sort_keys=False, width=10_000),
        encoding='utf-8',
        newline=konec_radku(path),
    )
