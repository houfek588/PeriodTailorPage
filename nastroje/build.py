"""Sestaví statický web edice do složky docs/ (GitHub Pages i offline otevření dvojklikem).

Použití:  python -I nastroje/build.py
Vstup:    projekt.yaml                    nastavení a texty webu (šablona s popisem klíčů: projekt.example.yaml)
          obsah/o-projektu.html           text stránky O projektu (projekt.yaml → o_projektu)
          knihy/<kniha>/{kniha.yaml, glosar.yaml, strany/*.yaml, obrazky/*}  (složka knihy/ může chybět)
          nastroje/web/{app.js, app.css, kniha.html, index.html, …}
Výstup:   docs/index.html                 rozcestník knih
          docs/assets/app.js, app.css     společná aplikace
          docs/<kniha>/index.html         čtečka knihy
          docs/<kniha>/data.js            data knihy (window.EDICE = {...}); <script src>, takže funguje i z file://
          docs/<kniha>/obrazky/*
"""
import hashlib, html as htmlmod, json, re, shutil, sys, unicodedata, urllib.parse, pathlib
from collections import defaultdict
import yaml

KOREN = pathlib.Path(__file__).resolve().parent.parent
if str(KOREN) not in sys.path:
    sys.path.insert(0, str(KOREN))
from nastroje import glosar_io
from nastroje.overeni import stav_overeni

WEB = KOREN / 'nastroje' / 'web'
DOCS = KOREN / 'docs'
# Velké knihy dělí bloky do dynamicky načítaných částí casti/cN.js (funguje i z file://): rozhoduje velikost
# dat bloků (CAST_PRAG_KB), ne jejich počet – kniha s dlouhými odstavci má málo bloků, ale megabajty textu.
# Části mají zhruba CAST_CIL_KB a vždy celé strany (strana se načte z jediné části).
CAST_PRAG = 1000
CAST_PRAG_KB = 350
CAST_CIL_KB = 200
# YAML: rychlý C parser (libyaml), je-li k dispozici – jinak čistý Python (stejný výsledek, jen pomaleji)
_LOADER = getattr(yaml, 'CSafeLoader', yaml.SafeLoader)


def nacti_yaml(text):
    return yaml.load(text, Loader=_LOADER)


def nacti_projekt(cesta=None):
    """Nastavení webu z projekt.yaml; chybějící soubor = prázdné nastavení (main() pak ohlásí chybějící `nazev`)."""
    cesta = pathlib.Path(cesta) if cesta is not None else KOREN / 'projekt.yaml'
    if not cesta.exists():
        return {}
    data = nacti_yaml(cesta.read_text(encoding='utf-8')) or {}
    if not isinstance(data, dict):
        raise ValueError(f'{cesta.name}: kořen musí být slovník klíč: hodnota')
    return data


PROJEKT = nacti_projekt()
# Jazyk originálu knihy, která v kniha.yaml nemá klíč `jazyk` (čtou ho i další nástroje přes build.VYCHOZI_JAZYK)
VYCHOZI_JAZYK = str(PROJEKT.get('vychozi_jazyk') or 'de').strip().lower()


def texty_projektu():
    """Texty čtečky knihy z projekt.yaml → texty (každý jde v kniha.yaml přepsat stejným klíčem)."""
    return {k: v for k, v in (PROJEKT.get('texty') or {}).items() if v is not None}


def dosad(sablona, **hodnoty):
    """Dosadí {klíč} do textu z projekt.yaml; neznámé {…} nechá beze změny (žádná výjimka kvůli závorkám v textu)."""
    return re.sub(r'\{(\w+)\}', lambda m: str(hodnoty[m.group(1)]) if m.group(1) in hodnoty else m.group(0), str(sablona or ''))


def otisk(data):
    """Krátký otisk obsahu souboru pro ?v= (prohlížeč stáhne soubor znovu jen tehdy, když se opravdu změnil)."""
    if isinstance(data, pathlib.Path):
        data = data.read_bytes()
    if isinstance(data, str):
        data = data.encode('utf-8')
    return hashlib.sha1(data).hexdigest()[:10]


def s_verzemi(html, soubory):
    """Doplní k odkazům na soubory ?v=<otisk obsahu>; soubory = {jméno v HTML: obsah nebo cesta}.

    Shoda jen s celým názvem souboru v atributu href/src (assets/app.js, ../assets/app.js, data.js) –
    myapp.js ani app.js.map otisk souboru app.js nedostanou."""
    for jmeno, obsah in soubory.items():
        vzor = re.compile(r'((?:href|src)="(?:[^"]*/)?' + re.escape(jmeno) + r')"')
        if vzor.search(html):
            v = otisk(obsah)
            html = vzor.sub(lambda m: f'{m.group(1)}?v={v}"', html)
    return html


def kopiruj_zmenene(zdroj, cil):
    """Zkopíruje soubor jen tehdy, když se liší velikost nebo čas změny (obrázky mají desítky MB)."""
    if cil.exists():
        a, b = zdroj.stat(), cil.stat()
        if a.st_size == b.st_size and int(a.st_mtime) == int(b.st_mtime):
            return
    shutil.copy2(zdroj, cil)
esc = lambda t: htmlmod.escape(str(t or ''), quote=True)


# Ikony sociálních sítí – vkládají se přímo do HTML (fungují i offline). Facebook, Instagram, YouTube a X jsou
# ze Simple Icons (CC0); GitHub (značky < >) a web (glóbus) jsou jednoduché vlastní tvary. Klíč, který tu není,
# se zobrazí jako textový odkaz s názvem klíče.
_P = lambda d: f'<path d="{d}"/>'
IKONY = {
    'facebook': ('Facebook', _P('M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z')),
    'instagram': ('Instagram', _P('M12 0C8.74 0 8.333.015 7.053.072 5.775.132 4.905.333 4.14.63c-.789.306-1.459.717-2.126 1.384S.935 3.35.63 4.14C.333 4.905.131 5.775.072 7.053.012 8.333 0 8.74 0 12s.015 3.667.072 4.947c.06 1.277.261 2.148.558 2.913a5.885 5.885 0 001.384 2.126A5.868 5.868 0 004.14 23.37c.766.296 1.636.499 2.913.558C8.333 23.988 8.74 24 12 24s3.667-.015 4.947-.072c1.277-.06 2.148-.262 2.913-.558a5.898 5.898 0 002.126-1.384 5.86 5.86 0 001.384-2.126c.296-.765.499-1.636.558-2.913.06-1.28.072-1.687.072-4.947s-.015-3.667-.072-4.947c-.06-1.277-.262-2.149-.558-2.913a5.89 5.89 0 00-1.384-2.126A5.847 5.847 0 0019.86.63c-.765-.297-1.636-.499-2.913-.558C15.667.012 15.26 0 12 0zm0 2.16c3.203 0 3.585.016 4.85.071 1.17.055 1.805.249 2.227.415.562.217.96.477 1.382.896.419.42.679.819.896 1.381.164.422.36 1.057.413 2.227.057 1.266.07 1.646.07 4.85s-.015 3.585-.074 4.85c-.061 1.17-.256 1.805-.421 2.227a3.81 3.81 0 01-.899 1.382 3.744 3.744 0 01-1.38.896c-.42.164-1.065.36-2.235.413-1.274.057-1.649.07-4.859.07-3.211 0-3.586-.015-4.859-.074-1.171-.061-1.816-.256-2.236-.421a3.716 3.716 0 01-1.379-.899 3.644 3.644 0 01-.9-1.38c-.165-.42-.359-1.065-.42-2.235-.045-1.26-.061-1.649-.061-4.844 0-3.196.016-3.586.061-4.861.061-1.17.255-1.814.42-2.234.21-.57.479-.96.9-1.381.419-.419.81-.689 1.379-.898.42-.166 1.051-.361 2.221-.421 1.275-.045 1.65-.06 4.859-.06l.045.03zm0 3.678a6.162 6.162 0 100 12.324 6.162 6.162 0 100-12.324zM12 16c-2.21 0-4-1.79-4-4s1.79-4 4-4 4 1.79 4 4-1.79 4-4 4zm7.846-10.405a1.441 1.441 0 01-2.88 0 1.44 1.44 0 012.88 0z')),
    'youtube': ('YouTube', _P('M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z')),
    'x': ('X', _P('M18.901 1.153h3.68l-8.04 9.19L24 22.846h-7.406l-5.8-7.584-6.638 7.584H.474l8.6-9.83L0 1.154h7.594l5.243 6.932ZM17.61 20.644h2.039L6.486 3.24H4.298Z')),
    'github': ('GitHub', _P('M8.5 6 2.5 12l6 6 1.4-1.4L5.3 12l4.6-4.6zm7 0-1.4 1.4 4.6 4.6-4.6 4.6 1.4 1.4 6-6z')),
    'web': ('Web', '<circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="2"/>'
                   '<ellipse cx="12" cy="12" rx="4.2" ry="10" fill="none" stroke="currentColor" stroke-width="2"/>'
                   '<path d="M2 12h20" fill="none" stroke="currentColor" stroke-width="2"/>'),
}
IKONY['twitter'] = IKONY['x']


def _odkaz_site(klic, url, titulek, s_textem=False):
    """Odkaz na sociální síť: ikona (známý klíč), jinak text s názvem klíče."""
    nazev, svg = IKONY.get(klic, (str(klic).capitalize(), ''))
    if not svg:
        return f'<a href="{esc(url)}" target="_blank" rel="noopener" title="{esc(titulek(nazev))}">{esc(nazev)}</a>'
    ikona = f'<svg viewBox="0 0 24 24" aria-hidden="true">{svg}</svg>'
    if s_textem:
        ucet = str(url).rstrip('/').rsplit('/', 1)[-1]
        return f'<a href="{esc(url)}" target="_blank" rel="noopener" title="{esc(titulek(nazev))}">{ikona}{nazev} @{esc(ucet)}</a>'
    return f'<a href="{esc(url)}" target="_blank" rel="noopener" title="{esc(titulek(nazev))}" aria-label="{nazev}">{ikona}</a>'


def socialni_html():
    """Ikony sociálních sítí v hlavičce (projekt.yaml → socialni); titulek doplní název skupiny, je-li zadaná."""
    skupina = (PROJEKT.get('skupina') or {}).get('nazev')
    titulek = lambda nazev: f'{nazev} – {skupina}' if skupina else nazev
    return ''.join(_odkaz_site(k, url, titulek) for k, url in (PROJEKT.get('socialni') or {}).items() if url)


def autor_socialni_html():
    """Odkazy na osobní sítě autora (projekt.yaml → autor_socialni) pro podpis na stránce O projektu."""
    autor = PROJEKT.get('autor')
    titulek = lambda nazev: f'{nazev} – {autor}' if autor else nazev
    return ''.join('<br>' + _odkaz_site(k, url, titulek, s_textem=True)
                   for k, url in (PROJEKT.get('autor_socialni') or {}).items() if url)


def varovani(html, zdroj):
    """Vloží do vygenerovaného HTML upozornění, že se needituje (přepíše ho další build)."""
    pozn = (f'<!-- VYGENEROVÁNO nástrojem nastroje/build.py – NEEDITUJ, změny se při dalším sestavení přepíšou.\n'
            f'     Text uprav v {zdroj}, nastavení (autor, kontakt, skupina, dar) v projekt.yaml. -->\n')
    return html.replace('<!doctype html>\n', '<!doctype html>\n' + pozn, 1)


def seo_hlava(titulek, popis, rel_cesta='', og_obrazek='assets/logo.png'):
    """Vygeneruje <meta name="description">, Open Graph, Twitter card a canonical tagy."""
    pop = ' '.join(str(popis or '').split())
    if len(pop) > 220:
        pop = pop[:219].rsplit(' ', 1)[0] + '…'
    base = str(PROJEKT.get('url') or '').rstrip('/')
    locale = PROJEKT.get('locale', 'cs_CZ')
    radky = [
        f'<meta name="description" content="{esc(pop)}">',
        '<meta property="og:type" content="website">',
        *([f'<meta property="og:locale" content="{esc(locale)}">'] if locale else []),
        f'<meta property="og:site_name" content="{esc(PROJEKT.get("nazev"))}">',
        f'<meta property="og:title" content="{esc(titulek)}">',
        f'<meta property="og:description" content="{esc(pop)}">',
        '<meta name="twitter:card" content="summary">',
    ]
    if base:
        url = f'{base}/{rel_cesta.lstrip("/")}' if rel_cesta else f'{base}/'
        radky.append(f'<link rel="canonical" href="{esc(url)}">')
        radky.append(f'<meta property="og:url" content="{esc(url)}">')
        if og_obrazek:
            radky.append(f'<meta property="og:image" content="{esc(base)}/{esc(og_obrazek.lstrip("/"))}">')
    return '\n'.join(radky)


def seo_popis(klic, **hodnoty):
    """Popis stránky pro vyhledávače z projekt.yaml → seo.<klic> se zástupnými značkami {nazev}, {podtitul}, {pocet}…"""
    P = PROJEKT
    zaklad = dict(nazev=P.get('nazev') or '', podtitul=P.get('podtitul') or P.get('nazev') or '')
    return dosad((P.get('seo') or {}).get(klic) or '', **{**zaklad, **hodnoty})


def skeny_zdroje_html(zdroje):
    """Formátovaný seznam unikátních institucí/portálů ze všech knih pro o-projektu.html."""
    videne, polozky = set(), []
    for inst, portal in zdroje or []:
        if not inst:
            continue
        zaklad = re.sub(r'\s*\([^)]*\)\s*$', '', inst).strip() or inst
        klic = (zaklad, portal or '')
        if klic in videne:
            continue
        videne.add(klic)
        polozky.append(f'{esc(zaklad)} ({esc(portal)})' if portal else esc(zaklad))
    return ', '.join(polozky)


def mailto(predmet):
    """Odkaz mailto: na e-mail projektu s předmětem (správně URL-enkódovaným); bez e-mailu ''."""
    email = PROJEKT.get('email')
    if not email:
        return ''
    return f'mailto:{esc(email)}?subject={urllib.parse.quote(predmet)}' if predmet else f'mailto:{esc(email)}'


def dar_html():
    """Výzva k podpoře projektu (projekt.yaml → dar); bez údajů o daru výzva k ozvání se e-mailem, bez e-mailu ''."""
    P = PROJEKT
    dar = P.get('dar') or {}
    casti = []
    if dar.get('odkaz'):
        casti.append(f'<p><a class="tl velke" href="{esc(dar["odkaz"])}" target="_blank" rel="noopener">{esc(dar.get("odkaz_text") or "Podpořit projekt")}</a></p>')
    if dar.get('ucet') or dar.get('qr'):
        zprava = f' se zprávou pro příjemce <b>{esc(dar["zprava"])}</b>' if dar.get('zprava') else ''
        ucet = f'<p>Převodem na účet <b>{esc(dar["ucet"])}</b>{zprava}.</p>' if dar.get('ucet') else ''
        qr = (f'<figure><img src="assets/{esc(dar["qr"])}" alt="QR kód pro platbu{" na účet " + esc(dar["ucet"]) if dar.get("ucet") else ""}" width="200" height="206">'
              '<figcaption>Naskenujte v mobilní aplikaci své banky (QR platba).</figcaption></figure>') if dar.get('qr') else ''
        casti.append(f'<div class="dar-qr">{qr}<div>{ucet}</div></div>')
    if not casti and P.get('email'):
        casti.append(f'<p>Chcete-li projekt podpořit, napište mi prosím na <a href="{mailto("Podpora projektu")}">{esc(P["email"])}</a> – rád pošlu podrobnosti.</p>')
    vyzva = f'<p>{dar["vyzva"]}</p>' if dar.get('vyzva') else ''      # HTML z projekt.yaml (důvěryhodný zdroj)
    return f'<div class="dar">{vyzva}{"".join(casti)}</div>' if vyzva or casti else ''


def hlaseni_html():
    """Věta „Najdete-li chybu…“ (formulář a/nebo e-mail z projekt.yaml); bez obojího ''."""
    P = PROJEKT
    mail_oprava = f'<a href="{mailto(P.get("nazev", "") + " – oprava")}">{esc(P["email"])}</a>' if P.get('email') else ''
    formular = (P.get('formular') or {}).get('odeslat')
    if formular:
        return (f'Najdete-li chybu, nahlaste ji prosím přes <a href="{esc(formular.replace("/formResponse", "/viewform"))}" '
                f'target="_blank" rel="noopener">formulář</a> (v knize je u každé strany odkaz „nahlásit chybu“, který stranu '
                f'předvyplní sám)' + (f', nebo napište na {mail_oprava}.' if mail_oprava else '.'))
    return f'Najdete-li chybu, dejte prosím vědět na {mail_oprava}.' if mail_oprava else ''


def paticka_html():
    """Patička statických stránek; autor, e-mail, skupina a verze se vypíšou jen tehdy, jsou-li v projekt.yaml."""
    P = PROJEKT
    sk = P.get('skupina') or {}
    casti = ['<a href="index.html">Knihovna</a>', '<a href="hledani.html">Hledání</a>', '<a href="o-projektu.html">O projektu</a>']
    kontakt = ', '.join(x for x in (esc(P.get('autor')), f'<a href="mailto:{esc(P["email"])}">{esc(P["email"])}</a>' if P.get('email') else '') if x)
    if kontakt:
        casti.append(kontakt)
    if sk.get('nazev'):
        casti.append(f'pro skupinu <a href="{esc(sk.get("url"))}" target="_blank" rel="noopener">{esc(sk["nazev"])}</a>'
                     if sk.get('url') else f'pro skupinu {esc(sk["nazev"])}')
    if P.get('verze'):
        casti.append(f'<span class="verze">verze {esc(P["verze"])}</span>')
    return ' · '.join(casti)


def obsah_o_projektu():
    """Text stránky O projektu: soubor z projekt.yaml → o_projektu (výchozí obsah/o-projektu.html), jinak základní
    obsah (podpora, autor, zdroje skenů) z údajů v projekt.yaml. Soubor smí obsahovat zástupné značky {{…}}."""
    soubor = KOREN / str(PROJEKT.get('o_projektu') or 'obsah/o-projektu.html')
    if soubor.is_file():   # úvodní komentář souboru (návod k zástupným značkám) do webu nepatří
        return re.sub(r'\A\s*<!--.*?-->[ \t]*\n?', '', soubor.read_text(encoding='utf-8'), count=1, flags=re.S)
    casti = []
    if dar_html():
        casti.append('  <h2 class="sekce">Podpora projektu</h2>\n  {{DAR}}\n')
    if PROJEKT.get('autor') or PROJEKT.get('email'):
        mail = '<br><a href="mailto:{{EMAIL}}">{{EMAIL}}</a>' if PROJEKT.get('email') else ''
        casti.append(f'  <h2 class="sekce">Autor</h2>\n  <p class="podpis">{{{{AUTOR}}}}{mail}{{{{AUTOR_SOCIALNI}}}}</p>\n')
    casti.append('{{SKENY_ODSTAVEC}}')
    return '\n'.join(casti)


def staticka_stranka(sablona, knihy=None, zdroje_skenu=None, seo='', katalog_js=''):
    """Rozcestník, Hledání a O projektu: doplní texty a údaje z projekt.yaml."""
    P = PROJEKT
    sk = P.get('skupina') or {}
    repo = (f' Nebo založte issue na <a href="{esc(P["repozitar"])}/issues" target="_blank" rel="noopener">GitHubu</a>.'
            if P.get('repozitar') else '')
    skeny = skeny_zdroje_html(zdroje_skenu)
    t = (WEB / sablona).read_text(encoding='utf-8')
    # 1) texty z projekt.yaml (HTML, mohou obsahovat zástupné značky), 2) údaje (escapované)
    uvod, ai = P.get('uvod'), P.get('ai_upozorneni')
    for k, v in {'{{OBSAH}}': obsah_o_projektu() if '{{OBSAH}}' in t else '',
                 '{{UVOD}}': f'<p class="uvod">{uvod}</p>' if uvod else '',
                 '{{AI_UPOZORNENI}}': f'<p class="upozorneni">{ai}</p>' if ai else ''}.items():
        t = t.replace(k, v)
    for k, v in {'{{WEB}}': esc(P.get('nazev')), '{{NAZEV_URL}}': urllib.parse.quote(str(P.get('nazev') or '')),
                 '{{PODTITUL}}': esc(P.get('podtitul')), '{{AUTOR}}': esc(P.get('autor')),
                 '{{EMAIL}}': esc(P.get('email')), '{{SKUPINA}}': esc(sk.get('nazev')), '{{SKUPINA_URL}}': esc(sk.get('url')),
                 '{{DAR}}': dar_html(), '{{REPO}}': repo, '{{PATICKA}}': paticka_html(), '{{SOCIALNI}}': socialni_html(),
                 '{{AUTOR_SOCIALNI}}': autor_socialni_html(), '{{HLASENI}}': hlaseni_html(),
                 '{{SKENY_ODSTAVEC}}': f'  <p class="m">Skeny tisků: {skeny}.</p>\n' if skeny else '',
                 '{{SKENY_ZDROJE}}': skeny, '{{SEO}}': seo}.items():
        t = t.replace(k, v)
    if knihy is not None:
        t = t.replace('/*KNIHY*/[]', json.dumps(knihy, ensure_ascii=False))
    return s_verzemi(t, {'app.css': WEB / 'app.css', 'tema.js': WEB / 'tema.js', 'jadro.js': WEB / 'jadro.js',
                         'hledani.js': WEB / 'hledani.js', 'katalog.js': katalog_js})


def slug(s, maxlen=48):
    s = re.sub(r'\{[^}]*\}|\[[^\]]*\]|\[\^\d+\]', '', s or '')
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    s = re.sub(r'[^a-z0-9]+', '-', s).strip('-')
    return (s[:maxlen].rstrip('-') or 'oddil')


def plain(v):
    if v is None:
        return ''
    if isinstance(v, list):
        return ' '.join(plain(x) for x in v)
    s = re.sub(r'\[\[[^|\]]+\|([^\]]+)\]\]', r'\1', str(v))   # [[id strany|text]] → text
    s = re.sub(r'\[\^\d+\]', '', s)
    s = re.sub(r'\{([^}]*)\}\*?', r'[\1]', s)
    return re.sub(r'[*_]', '', s)


KONCOVKY = ('n', 'en', 'e', 's', 'es', 'er', 'ern', 'em')   # pádové a množné koncovky němčiny


def norm_de(s):
    s = str(s or '').lower().replace('ſ', 's').replace('å', 'a').replace('ä', 'a').replace('ö', 'o').replace('ü', 'u').replace('ů', 'u')
    s = s.replace('ß', 'ss').replace('th', 't').replace('ey', 'ei').replace('ff', 'f').replace('dt', 't')
    # švábský a starší pravopis (Ott: Zeügmaister, Zewg, Kriegßlewt, Veldtleger) – stejně jako normNem v app.js
    s = s.replace('ai', 'ei').replace('ay', 'ei').replace('ew', 'eu').replace('v', 'f')
    return re.sub(r'[^a-z]', '', s)


def norm_it(s):
    """Italský tvar z tisku → klíč glosáře; stejné pravidlo jako normIt v app.js."""
    s = unicodedata.normalize('NFD', str(s or '').lower().replace('ſ', 's'))
    s = ''.join(ch for ch in s if not unicodedata.combining(ch))
    s = re.sub(r'[^a-z]', '', s.replace('v', 'u').replace('j', 'i').replace('y', 'i').replace('h', ''))
    return re.sub(r'[aeiou]$', '', s) if len(s) > 3 else s


def norm_en(s):
    """Raně novověká angličtina → klíč glosáře (vv/w, u/v, i/j/y, ck/k, z/s, zdvojená písmena, koncové e);
    stejné pravidlo jako normEn v app.js. Množné -s/-es doplní KONCOVKY_EN."""
    s = str(s or '').lower().replace('ſ', 's').replace('vv', 'w')
    s = re.sub(r'[^a-z]', '', s)
    s = s.replace('v', 'u').replace('j', 'i').replace('y', 'i').replace('ck', 'k').replace('z', 's')
    s = re.sub(r'(.)\1+', r'\1', s)
    return s[:-1] if len(s) > 3 and s.endswith('e') else s


KONCOVKY_EN = ('s', 'es')   # množné číslo a přivlastňovací tvar (ranckes, Pikes, harkabuzers)


def norm_fr(s):
    """Francouzština 16. století → klíč glosáře (bez diakritiky, u/v, i/j/y, zdvojená písmena jednoduše);
    stejné pravidlo jako normFr v app.js. Množné -s/-x doplní KONCOVKY_FR."""
    s = str(s or '').lower().replace('ſ', 's').replace('ß', 'ss').replace('œ', 'oe').replace('æ', 'ae')
    s = unicodedata.normalize('NFD', s)
    s = ''.join(ch for ch in s if not unicodedata.combining(ch))
    s = re.sub(r'[^a-z]', '', s).replace('v', 'u').replace('j', 'i').replace('y', 'i')
    return re.sub(r'(.)\1+', r'\1', s)


KONCOVKY_FR = ('s', 'x')   # množné číslo (soldats, cheuaux → vypsat zvlášť)
KONCOVKY_ES = ('s', 'es')   # španělské množné číslo (capitanes, soldados)


def norm_obecna(s):
    """Obecná normalizace pro další jazyky (FR, LA, ES, NL, EN…); stejná jako normObecna v app.js."""
    s = str(s or '').lower().replace('ſ', 's').replace('ß', 'ss').replace('œ', 'oe').replace('æ', 'ae')
    s = unicodedata.normalize('NFD', s)
    s = ''.join(ch for ch in s if not unicodedata.combining(ch))
    return re.sub(r'[^a-z]', '', s)


# Centrální registr jazyků originálu (kniha.yaml → jazyk). Nový jazyk funguje ihned i bez vlastních koncovek.
JAZYKY = {
    'de': dict(nazev='Němčina', orig='Německý originál', titul='Titelblatt', norm=norm_de, koncovky=KONCOVKY),
    'it': dict(nazev='Italština', orig='Italský originál', titul='Frontespizio', norm=norm_it, koncovky=()),
    'fr': dict(nazev='Francouzština', orig='Francouzský originál', titul='Page de titre', norm=norm_fr, koncovky=KONCOVKY_FR),
    'la': dict(nazev='Latina', orig='Latinský originál', titul='Titulus', norm=norm_obecna, koncovky=()),
    'es': dict(nazev='Španělština', orig='Španělský originál', titul='Portada', norm=norm_fr, koncovky=KONCOVKY_ES),   # španělština 16. stol.: stejná normalizace jako FR (u/v, i/j/y, bez diakritiky, zdvojená písmena)
    'nl': dict(nazev='Nizozemština', orig='Nizozemský originál', titul='Titelblad', norm=norm_obecna, koncovky=()),
    'en': dict(nazev='Angličtina', orig='Anglický originál', titul='Title page', norm=norm_en, koncovky=KONCOVKY_EN),
    'pl': dict(nazev='Polština', orig='Polský originál', titul='Karta tytułowa', norm=norm_obecna, koncovky=()),
    'cs': dict(nazev='Čeština', orig='Český originál', titul='Titulní list', norm=norm_obecna, koncovky=()),
}


def jazyk_info(kod):
    """Vrátí konfiguraci jazyka; neznámý ISO kód bezpečně spadne na norm_obecna bez KeyError.
    Bez kódu platí výchozí jazyk projektu (projekt.yaml → vychozi_jazyk)."""
    kod = str(kod or VYCHOZI_JAZYK).strip().lower()
    if kod in JAZYKY:
        return JAZYKY[kod]
    return dict(nazev=kod.upper(), orig='Originál', titul='Titulní list', norm=norm_obecna, koncovky=())


def folio_text(p, strankovani=None):
    """Krátké označení strany jako folio() v app.js: „fol. XII v“, „str. 12“, jinak id strany."""
    lst = p.get('list')
    if not lst:
        return str(p.get('id'))
    lst = str(lst)
    if re.fullmatch(r'[IVXLC]+|\d+', lst) and strankovani != 'strany':
        return f"fol. {lst} {'v' if p.get('strana') == 'verso' else 'r'}"
    return f'str. {lst}' if lst.isdigit() else lst


def titul_oddilu(s):
    """Název oddílu bez značek edice ({Termín}, poznámky, zvýraznění) pro výpisy mimo knihu."""
    t = re.sub(r'\{[^}]*\}\*?', '', str(s.get('cs') or s.get('de') or ''))
    return ' '.join(plain(t).split())


def hledaci_data(meta, jazyk, ji, pages, blocks, sections, hesla, out_root=None):
    """Data pro stránku Hledání: plný text knihy ve dvou souborech – docs/hledani/<kniha>.cs.js (překlad)
    a <kniha>.or.js (originál); stránka načte jen jazyk, ve kterém se hledá. Souhrn knihy (kapitoly, hesla
    rejstříku) jde do společného katalogu."""
    idx_oddilu = {s['id']: i for i, s in enumerate(sections)}
    folia = [folio_text(p, meta.get('strankovani')) for p in pages]
    cil = (pathlib.Path(out_root) if out_root is not None else DOCS) / 'hledani'
    cil.mkdir(parents=True, exist_ok=True)
    soubory = []
    for cast, (pripona, klic) in enumerate((('cs', 'cs'), ('or', 'de'))):
        text = dict(p=folia, b=[[plain(b.get(klic)), idx_oddilu.get(b.get('s'), -1), b['p']] for b in blocks])
        js = (f"window.HLEDANI_TEXT({json.dumps(meta['id'])},{cast},"
              + json.dumps(text, ensure_ascii=False, separators=(',', ':')) + ');\n')
        jmeno = f"{meta['id']}.{pripona}.js"
        (cil / jmeno).write_text(js, encoding='utf-8')
        soubory.append(f"hledani/{jmeno}?v={otisk(js)}")
    return dict(id=meta['id'], nazev=meta['nazev'], autor=meta.get('autor') or '', rok=meta.get('rok') or '', jazyk=jazyk, jazyk_nazev=ji['nazev'],
                bloku=len(blocks), f=soubory,
                oddily=[[s['id'], titul_oddilu(s), folia[s['p']] if s.get('p') is not None and s['p'] < len(folia) else ''] for s in sections],
                hesla=[[h['id'], h['cs'], (h['de'] or [])[:4], len(h['v'])] for h in hesla])


def katalog_hledani(knihy_hledani, glosar_dir=None):
    """Společný katalog stránky Hledání: knihy (kapitoly, hesla) a společný glosář ze základní vrstvy
    glosar/zaklad.yaml – jen hesla, která se vyskytují aspoň v jedné knize, s tvary z jazykových vrstev."""
    gdir = pathlib.Path(glosar_dir) if glosar_dir is not None else KOREN / 'glosar'
    zaklad = nacti_yaml((gdir / 'zaklad.yaml').read_text(encoding='utf-8')) if (gdir / 'zaklad.yaml').exists() else {}
    jazyky = sorted({k['jazyk'] for k in knihy_hledani})
    tvary = {}
    for j in jazyky:
        f = gdir / 'jazyky' / f'{j}.yaml'
        tvary[j] = (nacti_yaml(f.read_text(encoding='utf-8')) or {}).get('tvary') or {} if f.exists() else {}
    pocty = defaultdict(list)                 # id hesla → [[index knihy, počet výskytů], …]
    for ki, k in enumerate(knihy_hledani):
        for hid, _, _, n in k['hesla']:
            pocty[hid].append([ki, n])
    glosar = []
    for h in zaklad.get('hesla') or []:
        vyskyty = pocty.get(h['id'])
        if not vyskyty:
            continue
        glosar.append(dict(id=h['id'], cs=h.get('cs', ''), kat=h.get('kategorie'), pozn=h.get('pozn') or '',
                           tvary={j: list(tvary[j].get(h['id']) or []) for j in jazyky if tvary[j].get(h['id'])},
                           knihy=vyskyty))
    return dict(knihy=knihy_hledani, glosar=glosar, kategorie=zaklad.get('kategorie') or {},
                jazyky={j: jazyk_info(j)['nazev'] for j in jazyky})


def orig_bloku(b):
    """Text originálu v bloku: podporuje `orig` (doporučené pro nové jazyky) i původní `de`."""
    return b.get('orig') if b.get('orig') is not None else b.get('de')


def povinny_zacatek(vzor):
    """Pevný úvod regulárního výrazu (např. 'plukovní' z 'plukovní[kc]'), který musí být v textu, aby výraz mohl
    zabrat; slouží jen k rychlému předfiltrování bloků. Při jakékoli nejistotě vrací '' (= nefiltrovat)."""
    if '|' in vzor.replace('\\|', ''):   # alternativa: úvod nemusí být povinný
        hloubka, i = 0, 0
        for ch in vzor:
            hloubka += ch == '('
            hloubka -= ch == ')'
            if ch == '|' and hloubka == 0:
                return ''
    s = vzor[2:] if vzor.startswith('\\b') else vzor
    m = re.match(r"[^\\\[\]\(\)\.\*\+\?\{\}\|\^\$]+", s)
    if not m:
        return ''
    lit = m.group(0)
    if m.end() < len(s) and s[m.end()] in '?*{':
        lit = lit[:-1]                    # poslední znak je volitelný
    return lit.lower() if len(lit) >= 3 else ''


def odvod_tvar(klic, presne, poradi_klicu, koncovky=KONCOVKY):
    """Stejné pravidlo jako v app.js (najdiHeslo): přesný tvar, jinak základ + koncovka s nejdřívějším pořadím v glosáři."""
    if klic in presne:
        return presne[klic]
    nej = None
    for suf in koncovky:
        zaklad = klic[:-len(suf)]
        if klic.endswith(suf) and zaklad in presne and (nej is None or poradi_klicu[zaklad] < nej[0]):
            nej = (poradi_klicu[zaklad], presne[zaklad])
    return nej[1] if nej else None


def komprimuj_demap(presne_vse, de_map, koncovky=KONCOVKY):
    """Z úplné mapy tvar → heslo nechá jen přesné tvary z glosáře a výjimky, které pravidlo s koncovkami neodvodí."""
    presne = {k: v for k, v in presne_vse.items() if de_map.get(k) == v}
    poradi_klicu = {k: i for i, k in enumerate(presne)}
    vyjimky = {}
    kandidati = set(de_map) | {k + s for k in presne for s in koncovky}
    for klic in kandidati:
        cil = de_map.get(klic)
        if klic in presne:
            continue
        if odvod_tvar(klic, presne, poradi_klicu, koncovky) != cil:
            vyjimky[klic] = cil or ''      # '' = tvar se nepropojuje (bez_odkazu)
    return presne, dict(sorted(vyjimky.items()))


def mapa_tvaru(glos, norm, koncovky=KONCOVKY):
    """Mapa normalizovaný tvar originálu → id hesla; jediné pravidlo pro build (rejstřík, odkazy) i validátor.

    Vrací (de_map, presne): `presne` = tvary přímo z glosáře (při shodě vyhrává první heslo v pořadí glosáře),
    `de_map` = navíc tvary s pádovými koncovkami (Oberst → Obersten) a bez chybně odvozených tvarů z `bez_odkazu`.
    """
    de_map = {}
    for h in glos['hesla']:
        for v in h.get('tvary') or h.get('de') or []:
            de_map.setdefault(norm(v), h['id'])
    # německé termíny stojí v textu v různých pádech (Oberst → Obersten, Reutter → Reuttern):
    # k tvarům z glosáře doplň běžné koncovky; přesný tvar z glosáře má vždy přednost
    presne = dict(de_map)
    for k, hid in presne.items():
        for suf in koncovky:
            de_map.setdefault(k + suf, hid)
    # tvary, které se odvodily chybně (Massen = měrky na prach, ne máz) – v glosáři klíč bez_odkazu
    for v in glos.get('bez_odkazu') or []:
        de_map.pop(norm(v), None)
    return de_map, presne


def hesla_v_originalu(text, de_map, norm, max_slov=4):
    """Pojmy glosáře, které se vyskytují v textu originálu: {id hesla: tvar, jak stojí v textu}.

    Najde i víceslovné tvary (Oberst Hauptman, Key: May:). Přednost má nejdelší slovní spojení: slova, která
    tvoří „Oberste Feldhauptman“ (nejvyšší polní hejtman), se už nepočítají jako samostatné „Feldhauptman“
    (polní hejtman). Text se prochází zleva a na každém místě se zkouší nejdřív nejdelší úsek (max_slov slov).
    """
    slova = re.findall(r'[^\W\d_]+', text or '')   # jen slova z písmen – čísla (Artickel 54) nejsou součástí tvaru
    nalez = {}
    i = 0
    while i < len(slova):
        for n in range(min(max_slov, len(slova) - i), 0, -1):
            hid = de_map.get(norm(' '.join(slova[i:i + n])))   # s mezerou jako tvar v glosáři (norm_de: „st h“ ≠ „th“)
            if hid:
                nalez.setdefault(hid, ' '.join(slova[i:i + n]))
                i += n
                break
        else:
            i += 1
    return nalez


def vyskyty_hesel(hesla, texty, zavorky, klice_hesla):
    """Výskyty hesel v českých textech bloků: {id: [(blok, začátek, konec)]}, nejvýše jeden na blok.

    Výskyt je {Termín} hesla (zavorky = [(match, norm)] z plain textu), jinak první shoda výrazu `hledat`,
    kterou nepřekrývá delší shoda jiného hesla – „polní hejtman“ uvnitř „nejvyšší polní hejtman“ se tedy
    nepočítá polnímu hejtmanovi, „pluk“ uvnitř „plukovník“ pluku atd. (obdoba nejdelší shody tvarů originálu)."""
    rx = [(h['id'], [(re.compile(x, re.I), povinny_zacatek(x)) for x in h.get('hledat') or []]) for h in hesla]
    vysledek = {h['id']: [] for h in hesla}
    for bi, cs in enumerate(texty):
        if not cs:
            continue
        mala = cs.lower()
        znacky, shody = {}, []
        for hid, vzory in rx:
            dn = klice_hesla.get(hid, set())
            m = next((m for m, n in zavorky[bi] if n in dn), None)
            if m:
                znacky[hid] = (m.start(), m.end())
            for r, lit in vzory:      # shody i u hesel se značkou – jejich delší spojení zastíní kratší hesla
                if lit and lit not in mala:
                    continue                      # pevný začátek výrazu v bloku není → výraz nemůže zabrat
                shody.extend((m.start(), m.end(), hid) for m in r.finditer(cs) if m.end() > m.start())
        prvni = {}
        for s, e, hid in sorted(shody):
            if hid in prvni:
                continue
            if any(s2 <= s and e <= e2 and e2 - s2 > e - s for s2, e2, h2 in shody if h2 != hid):
                continue                          # leží uvnitř delšího spojení jiného hesla
            prvni[hid] = (s, e)
        for hid, (s, e) in {**prvni, **znacky}.items():
            vysledek[hid].append((bi, s, e))
    return vysledek


def poradi(kniha_dir, meta=None):
    """Pořadí stran edice = pořadí skenů (pole `sken`); funguje pro foliaci i stránkování.
    Parametr `meta` se nepoužívá – zůstává jen kvůli kompatibilitě volání poradi(kniha_dir, meta)."""
    klice = []
    for f in (pathlib.Path(kniha_dir) / 'strany').glob('*.yaml'):
        m = re.search(r'^sken:\s*(\d+)', f.read_text(encoding='utf-8'), flags=re.M)
        klice.append((int(m.group(1)) if m else 10 ** 6, f.stem))
    return [i for _, i in sorted(klice)]


def nacti_metadata(kniha_dir):
    """kniha.yaml s kontrolou povinných klíčů (čitelná chyba místo KeyError uprostřed buildu).

    Povinné: `nazev` a `sken` s `url_strana` a `url_obrazek` (čtečka z nich skládá odkazy na skeny stran).
    `id` je výchozí název složky; ostatní klíče (autor, rok, nazev_orig, predsadka…) jsou volitelné."""
    kniha_dir = pathlib.Path(kniha_dir)
    meta = nacti_yaml((kniha_dir / 'kniha.yaml').read_text(encoding='utf-8')) or {}
    if not isinstance(meta, dict):
        raise ValueError(f'kniha {kniha_dir.name}: kniha.yaml musí být slovník klíč: hodnota')
    meta.setdefault('id', kniha_dir.name)
    chybi = [k for k in ('nazev', 'sken') if not meta.get(k)]
    if not chybi:
        if not isinstance(meta['sken'], dict):
            raise ValueError(f"kniha {meta['id']}: klíč 'sken' musí být slovník (instituce, url_strana, url_obrazek…)")
        chybi = [f'sken.{k}' for k in ('url_strana', 'url_obrazek') if not meta['sken'].get(k)]
    if chybi:
        raise ValueError(f"kniha {meta['id']}: chybí povinný klíč " + ', '.join(f"'{k}'" for k in chybi) + ' v kniha.yaml')
    return meta


def autor_rok(meta, oddelovac):
    """„autor<oddělovač>rok“ z vyplněných údajů (bez prázdných částí)."""
    return oddelovac.join(str(x) for x in (meta.get('autor'), meta.get('rok')) if x)


def vychozi_stav(strana):
    """Stav strany bez pole `stav`: bez bloků chybi_original, všechny bloky s překladem prelozeno, jinak chybi_preklad."""
    bloky = [b for b in strana.get('bloky') or [] if b.get('typ') != 'obrazek']
    if not bloky:
        return 'chybi_original'
    return 'prelozeno' if all(b.get('cs') not in (None, '') for b in bloky) else 'chybi_preklad'


def build_kniha(kniha_dir, prisne=False, out_root=None):
    kniha_dir = pathlib.Path(kniha_dir)
    meta = nacti_metadata(kniha_dir)
    jazyk = meta.get('jazyk') or VYCHOZI_JAZYK
    glos = glosar_io.nacti_glosar(kniha_dir, jazyk=jazyk)
    ji = jazyk_info(jazyk)
    norm, koncovky = ji['norm'], ji['koncovky']
    pages, blocks, sections = [], [], []
    stack = []  # otevřené oddíly (indexy do sections)
    used_slugs = set()

    pending_frontispis = None

    def new_section(uroven, cs, de, pidx, bidx):
        nonlocal pending_frontispis
        base = slug(cs or de)
        s, k = base, 2
        while s in used_slugs:
            s, k = f'{base}-{k}', k + 1
        used_slugs.add(s)
        while stack and sections[stack[-1]]['u'] >= uroven:
            sections[stack.pop()]['do'] = bidx
        sec_p, sec_od = pidx, bidx
        if pending_frontispis and uroven == 1:
            sec_p = pending_frontispis['p']
            sec_od = pending_frontispis['od']
            for bi in pending_frontispis['blocks']:
                blocks[bi]['s'] = s
            pending_frontispis = None
        sec = dict(id=s, u=uroven, cs=cs or '', de=de or '', od=sec_od, do=None, p=sec_p,
                   rodic=sections[stack[-1]]['id'] if stack else None)
        sections.append(sec)
        stack.append(len(sections) - 1)
        return sec

    predsadka = meta.get('predsadka')            # chybí = titulní list „titul“; prázdný seznam = bez předsádky
    prvni_predsadky = (['titul'] if predsadka is None else list(predsadka) or [None])[0]
    for pidx, pid in enumerate(poradi(kniha_dir)):
        try:
            d = nacti_yaml((kniha_dir / 'strany' / f'{pid}.yaml').read_text(encoding='utf-8'))
            if not isinstance(d, dict):
                raise ValueError('prázdný nebo neplatný kořenový objekt YAML')
        except Exception as e:  # v režimu --prisne musí build spadnout; jinak rozpracovaný soubor jen přeskočí
            if prisne:
                raise RuntimeError(f"{meta['id']}/{pid}.yaml: chyba YAML: {str(e).splitlines()[0]}") from e
            print(f'  ! {pid}: chyba YAML, strana vynechána ({str(e).splitlines()[0]})')
            d = dict(id=pid, stav='chybi_original', bloky=[])
        od = len(blocks)
        if d.get('frontispis') and stack:
            while stack:
                sections[stack.pop()]['do'] = od
            pending_frontispis = dict(p=pidx, od=od, blocks=[])
        prvni = (d.get('bloky') or [{}])[0]
        if pid == prvni_predsadky and not sections and prvni.get('typ') != 'nadpis':
            new_section(1, 'Titulní list', ji['titul'], pidx, od)
        for b in d.get('bloky') or []:
            t = b.get('typ')
            orig_val = orig_bloku(b)
            if t == 'nadpis':
                new_section(int(b.get('uroven') or 2), plain(b.get('cs')), plain(orig_val), pidx, len(blocks))
            if not sections:
                new_section(1, 'Úvod', '', pidx, len(blocks))
            sid = sections[stack[-1]]['id'] if stack else None
            rec = dict(t=t, p=pidx, s=sid)
            if sid is None and pending_frontispis is not None:
                pending_frontispis['blocks'].append(len(blocks))
            if orig_val is not None:
                rec['de'] = orig_val
            for k_src, k_dst in (('cs', 'cs'), ('uroven', 'u'), ('soubor', 'img'), ('popis', 'popis')):
                if b.get(k_src) is not None:
                    rec[k_dst] = b[k_src]
            if b.get('pokracovani'):
                rec['c'] = 1
            if b.get('zarovnat'):
                rec['z'] = 1
            blocks.append(rec)
        pages.append(dict(id=pid, list=d.get('list'), strana=d.get('strana'), sken=d.get('sken'),
                          stav=d.get('stav') or vychozi_stav(d), od=od, do=len(blocks),
                          pozn={str(n['n']): n['text'] for n in d.get('poznamky') or []}))
        if d.get('sken_jinde'):  # strana chybí v hlavním skenu – náhled z jiného exempláře / vydání
            sj = d['sken_jinde']
            pages[-1]['sj'] = dict(obrazek=sj.get('obrazek'), strana=sj.get('strana'), popis=sj.get('popis'))
        if d.get('overeno_clovekem'):  # ruční kontrola člověkem – platí jen s neporušeným otiskem obsahu
            platne, chyba_overeni = stav_overeni(d)
            if platne:
                pages[-1]['ov'] = dict(datum=str(d.get('overeno_datum') or ''), kdo=d.get('overeno_kdo') or '')
            else:
                print(f'  ! {pid}: na webu není jako ověřená – {chyba_overeni}')
    for i in stack:
        sections[i]['do'] = len(blocks)

    # ---- glosář / rejstřík: výskyty
    de_map, presne = mapa_tvaru(glos, norm, koncovky)
    texty = [plain(b.get('cs')) for b in blocks]        # čistý český text bloků – jednou, ne pro každé heslo zvlášť
    zavorky = [[(m, norm(m.group(1).split('/')[0])) for m in re.finditer(r'\[([^\]]+)\]', cs)] if cs else [] for cs in texty]
    klice_hesla = defaultdict(set)
    for k, hid in de_map.items():
        klice_hesla[hid].add(k)

    def u16(s, i):  # pozice znaku v UTF-16 (tak počítá JavaScript)
        return len(s[:i].encode('utf-16-le')) // 2

    # Do rejstříku knihy patří jen hesla, která mají cizojazyčný ekvivalent a jsou v textu knihy označena {Termín}
    pouzite_termy = set()
    for b in blocks:
        for pole in (b.get('cs'), b.get('popis')):
            if pole is None:
                continue
            for m in re.finditer(r'\{([^}]*)\}', json.dumps(pole, ensure_ascii=False)):
                hid = de_map.get(norm(m.group(1).split('/')[0])) or de_map.get(norm(m.group(1)))
                if hid:
                    pouzite_termy.add(hid)
    for p in pages:
        for txt in (p.get('pozn') or {}).values():
            for m in re.finditer(r'\{([^}]*)\}', str(txt or '')):
                hid = de_map.get(norm(m.group(1).split('/')[0])) or de_map.get(norm(m.group(1)))
                if hid:
                    pouzite_termy.add(hid)

    vybrana = [h for h in glos['hesla'] if (h.get('tvary') or h.get('de')) and h['id'] in pouzite_termy]
    vyskyty = vyskyty_hesel(vybrana, texty, zavorky, klice_hesla)
    hesla = []
    for h in vybrana:
        vys = [[bi, u16(texty[bi], s), u16(texty[bi], e)] for bi, s, e in vyskyty[h['id']]]
        hesla.append(dict(id=h['id'], cs=h['cs'], de=h.get('tvary') or h.get('de'), kat=h.get('kategorie'),
                          pozn=h.get('pozn', ''), v=vys))
    zustava = {h['id'] for h in hesla}
    de_map = {k: v for k, v in de_map.items() if v in zustava}
    demap_presne, demap_vyjimky = komprimuj_demap(presne, de_map, koncovky)

    # ---- obrázky
    out = (pathlib.Path(out_root) if out_root is not None else DOCS) / meta['id']
    (out / 'obrazky').mkdir(parents=True, exist_ok=True)
    obr_dir = kniha_dir / 'obrazky'
    if obr_dir.exists():
        for f in obr_dir.glob('*'):
            kopiruj_zmenene(f, out / 'obrazky' / f.name)
    titul_zaloha = 'drevorez-1.jpg' if (obr_dir / 'drevorez-1.jpg').exists() else None

    # ---- rozdělení bloků velkých knih na části (casti/cN.js) pro rychlé první načtení i z file://
    casti_dir = out / 'casti'
    casti_meta = None
    bloky_inline = blocks
    velikosti = [len(json.dumps(b, ensure_ascii=False, separators=(',', ':')).encode('utf-8')) for b in blocks]
    if len(blocks) >= CAST_PRAG or sum(velikosti) > CAST_PRAG_KB * 1024:
        casti_dir.mkdir(parents=True, exist_ok=True)
        casti_meta = []
        aktivni_soubory = set()
        hranice, soucet = [0], 0   # hranice částí jen na začátcích stran
        for p in pages:
            blok_strany = sum(velikosti[p['od']:p['do']])
            if soucet and soucet + blok_strany > CAST_CIL_KB * 1024:
                hranice.append(p['od'])
                soucet = 0
            soucet += blok_strany
        hranice.append(len(blocks))
        hranice = sorted(set(hranice))
        for ci, (od_c, do_c) in enumerate(zip(hranice, hranice[1:])):
            cast_js = f'window.EDICE_CAST({ci},' + json.dumps(blocks[od_c:do_c], ensure_ascii=False, separators=(',', ':')) + ');\n'
            jmeno = f'c{ci}.js'
            aktivni_soubory.add(jmeno)
            (casti_dir / jmeno).write_text(cast_js, encoding='utf-8')
            casti_meta.append(dict(i=ci, od=od_c, do=do_c, f=f'casti/{jmeno}?v={otisk(cast_js)}'))
        for stary in casti_dir.glob('c*.js'):
            if stary.name not in aktivni_soubory:
                stary.unlink()
        bloky_inline = []
    elif casti_dir.exists():
        shutil.rmtree(casti_dir)

    stats = {}
    for p in pages:
        stats[p['stav']] = stats.get(p['stav'], 0) + 1
    data = dict(meta={k: meta[k] for k in meta if k not in ('poznamky_k_prekladu',)},
                projekt=dict(nazev=PROJEKT.get('nazev'), email=PROJEKT.get('email'), autor=PROJEKT.get('autor'), verze=PROJEKT.get('verze'),
                             formular=PROJEKT.get('formular') if (PROJEKT.get('formular') or {}).get('odeslat') else None,
                             texty=texty_projektu()),
                kategorie=glos.get('kategorie', {}), stranky=pages, bloky=bloky_inline, bloky_pocet=len(blocks),
                casti=casti_meta, oddily=sections, hesla=hesla, demap=demap_presne, demapx=demap_vyjimky,
                koncovky=koncovky, orig_nazev=ji['orig'], jazyk=jazyk, stav=stats, overeno=sum(1 for p in pages if p.get('ov')), titul_zaloha=titul_zaloha)
    js = 'window.EDICE = ' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n'
    (out / 'data.js').write_text(js, encoding='utf-8')
    hledani = hledaci_data(meta, jazyk, ji, pages, blocks, sections, hesla, out_root=out_root)
    html = (WEB / 'kniha.html').read_text(encoding='utf-8')
    html = s_verzemi(html, {'data.js': js, 'jadro.js': WEB / 'jadro.js', 'app.js': WEB / 'app.js', 'app.css': WEB / 'app.css', 'tema.js': WEB / 'tema.js'})
    sken = meta['sken']
    texty = {**texty_projektu(), **{k: meta[k] for k in ('preklad_paticka',) if k in meta}}
    kniha_popis = meta.get('popis') or re.sub(r'\s*\(\s*\)', '', seo_popis('kniha', nazev=meta['nazev'], autor=meta.get('autor') or '',
                                                                    rok=meta.get('rok') or '', autor_rok=autor_rok(meta, ', ')))
    kniha_og_img = f"{meta['id']}/obrazky/{titul_zaloha}" if titul_zaloha else 'assets/logo.png'
    seo_titulek = meta['nazev'] + (f" – {meta['autor']}" if meta.get('autor') else '') + (f" ({meta['rok']})" if meta.get('rok') else '')
    html = html.replace('{{SEO}}', seo_hlava(seo_titulek, kniha_popis, f"{meta['id']}/", kniha_og_img))
    titulek = meta['nazev'] + (' – ' + autor_rok(meta, ' ') if autor_rok(meta, ' ') else '')
    html = html.replace('{{TITULEK}}', esc(titulek)).replace('{{AUTOR_ROK}}', esc(autor_rok(meta, ' · ')))
    html = html.replace('{{NAZEV}}', esc(meta['nazev'])).replace('{{AUTOR}}', esc(meta.get('autor'))).replace('{{ROK}}', esc(meta.get('rok')))
    html = html.replace('{{WEB}}', esc(PROJEKT.get('nazev'))).replace('{{EMAIL}}', esc(PROJEKT.get('email')))
    html = html.replace('{{PODTITUL}}', esc(PROJEKT.get('podtitul')))
    html = html.replace('{{SOCIALNI}}', socialni_html())
    html = html.replace('{{VERZE_WEBU}}', esc(PROJEKT.get('verze')))
    # patička knihy: zdroj skenu · překlad – nahlásit chybu (odkaz jen s e-mailem nebo formulářem z projekt.yaml)
    pata = [esc(sken.get('paticka') or (f"Sken: {sken['instituce']}" if sken.get('instituce') else ''))]
    hlasit = ''
    if PROJEKT.get('email') or (PROJEKT.get('formular') or {}).get('odeslat'):
        href = mailto(f"{meta['nazev']} – oprava") or '#'
        hlasit = f'<a href="{href}" data-hlasit="">nahlaste chybu</a>'
    preklad = esc(texty.get('preklad_paticka'))
    if preklad or hlasit:
        pata.append(f'{preklad} –\n  {hlasit}' if preklad and hlasit else preklad or hlasit)
    if PROJEKT.get('verze'):
        pata.append(f'<span class="verze">verze {esc(PROJEKT["verze"])}</span>')
    pata = [x for x in pata if x]
    html = html.replace('{{PATICKA_KNIHY}}', ' ·\n  ' + ' · '.join(pata) if pata else '')
    html = html.replace('{{PREDMET}}', urllib.parse.quote(f"{meta['nazev']} – oprava"))
    (out / 'index.html').write_text(varovani(html, 'nastroje/web/kniha.html (texty knihy v knihy/<kniha>/)'), encoding='utf-8')
    print(f"web {PROJEKT.get('verze') or '–'} · {meta['id']}: {len(pages)} stran (ověřeno člověkem {data['overeno']}), {len(blocks)} bloků, {len(sections)} oddílů, {len(hesla)} hesel, data.js {len(js) // 1024} kB, {stats}")
    return dict(id=meta['id'], nazev=meta['nazev'], nazev_orig=meta.get('nazev_orig') or '', autor=meta.get('autor') or '',
                autor_razeni=meta.get('autor_razeni') or meta.get('autor') or '', rok=meta.get('rok') or '',
                jazyk=jazyk, jazyk_nazev=ji['nazev'], popis=meta.get('popis', ''), stav=stats, stran=len(pages), overeno=data['overeno'],
                _sken=(sken.get('instituce'), sken.get('portal')), _hledani=hledani)


def postav_web(docs=None, knihy_dir=None, prisne=False):
    """Sestaví celý web do složky docs (výchozí DOCS) z knih v knihy_dir (výchozí KOREN/knihy).
    Bez složky knih nebo bez knih vznikne web s prázdnou knihovnou."""
    docs = pathlib.Path(docs) if docs is not None else DOCS
    knihy_dir = pathlib.Path(knihy_dir) if knihy_dir is not None else KOREN / 'knihy'
    if not PROJEKT.get('nazev'):
        raise ValueError("projekt.yaml: chybí povinný klíč 'nazev' (název webu)")
    docs.mkdir(exist_ok=True)
    (docs / 'assets').mkdir(exist_ok=True)
    for f in ('jadro.js', 'app.js', 'hledani.js', 'app.css', 'tema.js', 'logo.png', 'favicon.png', 'fonts.css'):
        shutil.copy2(WEB / f, docs / 'assets' / f)
    shutil.copytree(WEB / 'fonts', docs / 'assets' / 'fonts', dirs_exist_ok=True)
    for stary in (docs / 'assets' / 'fonts').iterdir():   # fonty, které už v nastroje/web/fonts nejsou
        if stary.is_file() and not (WEB / 'fonts' / stary.name).exists():
            stary.unlink()
    qr = (PROJEKT.get('dar') or {}).get('qr')
    if qr:
        if (WEB / qr).is_file():
            shutil.copy2(WEB / qr, docs / 'assets' / qr)
        else:
            print(f'  ! projekt.yaml → dar.qr: soubor nastroje/web/{qr} neexistuje, QR kód se nezobrazí')
    slozky = sorted(d for d in knihy_dir.iterdir() if (d / 'kniha.yaml').exists()) if knihy_dir.is_dir() else []
    if not slozky:
        print(f'  ! žádná kniha ({knihy_dir.name}/<kniha>/kniha.yaml) – web bude mít prázdnou knihovnu')
    knihy = [build_kniha(d, prisne=prisne, out_root=docs) for d in slozky]
    zdroje_skenu = [k.pop('_sken') for k in knihy]
    # rozcestník: knihy chronologicky podle roku vydání (rok z kniha.yaml; bez roku na konec)
    knihy.sort(key=lambda k: (int(m.group()) if (m := re.search(r'\d{3,4}', str(k.get('rok') or ''))) else 9999, k['id']))
    katalog = katalog_hledani([k.pop('_hledani') for k in knihy])
    katalog_js = 'window.HLEDANI_KATALOG = ' + json.dumps(katalog, ensure_ascii=False, separators=(',', ':')) + ';\n'
    (docs / 'hledani').mkdir(exist_ok=True)
    (docs / 'hledani' / 'katalog.js').write_text(katalog_js, encoding='utf-8')
    platne = {'katalog.js'} | {f'{k["id"]}.{p}.js' for k in knihy for p in ('cs', 'or')}
    for stary in (docs / 'hledani').glob('*.js'):     # texty knih, které už v knihovně nejsou, a starý formát <kniha>.js
        if stary.name not in platne:
            stary.unlink()
    nazev = PROJEKT['nazev']
    seo_idx = seo_hlava(nazev, seo_popis('index', pocet=len(knihy)), '')
    seo_o = seo_hlava(f"O projektu – {nazev}", seo_popis('o_projektu', pocet=len(knihy)), 'o-projektu.html')
    (docs / 'index.html').write_text(varovani(staticka_stranka('index.html', knihy, seo=seo_idx), 'nastroje/web/index.html'), encoding='utf-8')
    (docs / 'o-projektu.html').write_text(varovani(staticka_stranka('o-projektu.html', zdroje_skenu=zdroje_skenu, seo=seo_o),
                                                   'nastroje/web/o-projektu.html a ' + str(PROJEKT.get('o_projektu') or 'obsah/o-projektu.html')), encoding='utf-8')
    seo_h = seo_hlava(f"Hledání a glosář – {nazev}", seo_popis('hledani', pocet=len(knihy)), 'hledani.html')
    (docs / 'hledani.html').write_text(varovani(staticka_stranka('hledani.html', seo=seo_h, katalog_js=katalog_js), 'nastroje/web/hledani.html'), encoding='utf-8')
    base = str(PROJEKT.get('url') or '').rstrip('/')
    if base:
        cesty = [f'{base}/', f'{base}/hledani.html', f'{base}/o-projektu.html'] + [f'{base}/{k["id"]}/' for k in knihy]
        sitemap = ('<?xml version="1.0" encoding="UTF-8"?>\n'
                   '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                   + ''.join(f'  <url><loc>{esc(u)}</loc></url>\n' for u in cesty)
                   + '</urlset>\n')
        (docs / 'sitemap.xml').write_text(sitemap, encoding='utf-8')
        (docs / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n', encoding='utf-8')
    (docs / '.nojekyll').write_text('', encoding='utf-8')
    return knihy


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    if {'-h', '--help'} & set(sys.argv[1:]):
        print(__doc__)
        return
    try:
        postav_web(prisne='--prisne' in sys.argv)
    except ValueError as e:          # chybějící povinný údaj v projekt.yaml / kniha.yaml
        sys.exit(f'CHYBA: {e}')


if __name__ == '__main__':
    main()
