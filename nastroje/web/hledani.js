/* Edice Dobové krejčovství – Hledání napříč knihovnou a společný glosář (docs/hledani.html).
   Katalog (kapitoly, hesla, glosář) je ve window.HLEDANI_KATALOG; plné texty knih se načítají až při dotazu
   z docs/hledani/<kniha>.cs.js (překlad) a <kniha>.or.js (originál) – jen jazyk, ve kterém se hledá, nejvýš
   SOUBEZNE souborů najednou (window.HLEDANI_TEXT) – funguje i z file://. */
(() => {
'use strict';
const J = typeof window !== 'undefined' && window.JADRO ? window.JADRO : require('./jadro.js');
const {bezDiakritiky, najdiPozici, stoleti, esc} = J;
const LIMIT_UKAZEK = 20;          // úryvků na knihu; další v hledání uvnitř knihy
const LIMIT_KAPITOL = 10;
const JAZYK_TEXTU = {cs: 'Překlad', de: 'Originál', vse: 'Obojí'};
const VYCHOZI_J = 'cs';            // výchozí hledání v překladu (tam jsou i původní termíny v [závorkách]) – poloviční přenos dat
const SOUBEZNE = 4;                // kolik souborů s textem knih se stahuje současně

// ---------- čisté funkce (testy v Node.js)

// stav stránky z hashe (#q=…&jazyk=de&stoleti=16&j=cs nebo #heslo/<id>); ?q= z formuláře v hlavičce jiných stránek
function nactiStav(hash, search) {
  const st = {q: '', jazyk: 'vse', stoleti: 'vse', j: VYCHOZI_J, heslo: null};
  const h = String(hash || '').replace(/^#\/?/, '');
  if (h.startsWith('heslo/')) { st.heslo = decodeURIComponent(h.slice(6)); return st; }
  const par = new URLSearchParams(String(search || '').replace(/^\?/, ''));
  new URLSearchParams(h).forEach((v, k) => par.set(k, v));
  st.q = (par.get('q') || '').trim();
  for (const k of ['jazyk', 'stoleti']) if (par.get(k)) st[k] = par.get(k);
  if (JAZYK_TEXTU[par.get('j')]) st.j = par.get('j');
  return st;
}

function stavNaHash(st) {
  const p = new URLSearchParams();
  if (st.q) p.set('q', st.q);
  if (st.jazyk !== 'vse') p.set('jazyk', st.jazyk);
  if (st.stoleti !== 'vse') p.set('stoleti', st.stoleti);
  if (st.j !== VYCHOZI_J) p.set('j', st.j);
  const s = p.toString();
  return s ? '#' + s : '';
}

const filtrujKnihy = (knihy, st) => knihy.filter(k =>
  (st.jazyk === 'vse' || k.jazyk === st.jazyk) && (st.stoleti === 'vse' || String(stoleti(k.rok)) === String(st.stoleti)));

// plný text jedné knihy: {pocet, vys: [{i, jaz: 0|1, od, do}]} – jaz 0 = překlad, 1 = originál
function hledejVKnize(text, nq, j, limit = LIMIT_UKAZEK) {
  if (!text._n) text._n = text.b.map(b => [bezDiakritiky(b[0]), bezDiakritiky(b[1])]);
  const jazyky = j === 'cs' ? [0] : j === 'de' ? [1] : [0, 1];
  let pocet = 0;
  const vys = [];
  text.b.forEach((b, i) => {
    for (const jaz of jazyky) {
      if (!text._n[i][jaz].includes(nq)) continue;
      pocet++;
      if (vys.length < limit) {
        const poz = najdiPozici(b[jaz], nq);
        if (poz) vys.push({i, jaz, od: poz.od, do: poz.do});
      }
    }
  });
  return {pocet, vys};
}

// hesla společného glosáře podle českého termínu i tvarů originálu; jen ta, která mají výskyt v povolených knihách
function hledejGlosar(glosar, nq, povolene) {
  return glosar.filter(h => {
    if (povolene && !h.knihy.some(([ki]) => povolene.has(ki))) return false;
    if (!nq) return true;
    if (h._f === undefined) h._f = bezDiakritiky(h.cs + ' ' + Object.values(h.tvary || {}).flat().join(' '));
    return h._f.includes(nq);
  });
}

const hledejKapitoly = (kniha, nq) => kniha.oddily.filter(o => bezDiakritiky(o[1]).includes(nq));
const hledejHeslaKnihy = (kniha, nq) => kniha.hesla.filter(h => bezDiakritiky(h[1] + ' ' + h[2].join(' ')).includes(nq));

if (typeof module !== 'undefined' && module.exports && typeof document === 'undefined') {
  module.exports = {nactiStav, stavNaHash, filtrujKnihy, hledejVKnize, hledejGlosar, hledejKapitoly, hledejHeslaKnihy};
  return;
}

// ---------- prohlížeč
const K = window.HLEDANI_KATALOG || {knihy: [], glosar: [], kategorie: {}, jazyky: {}};
const KNIHY = K.knihy;
const HESLO = Object.fromEntries(K.glosar.map(h => [h.id, h]));
const $ = s => document.querySelector(s);
const VYSL = $('#hledani-vysledky'), FILTRY = $('#hledani-filtry'), POLE = $('#hq');
let st = nactiStav(location.hash, location.search);
const TITULEK = document.title;                        // „Hledání a glosář – <název webu>“ ze šablony hledani.html
let poradiVykresleni = 0;

// plné texty knih: dynamický <script> na knihu a jazyk (0 = překlad, 1 = originál), nejvýš SOUBEZNE najednou
const TEXTY = {}, CEKA = {}, FRONTA = [];
let bezi = 0;
const castiJazyka = j => j === 'cs' ? [0] : j === 'de' ? [1] : [0, 1];
window.HLEDANI_TEXT = (id, cast, data) => {
  const t = TEXTY[id] || (TEXTY[id] = {p: data.p, b: data.b.map(r => ['', '', r[1], r[2]]), _m: new Set()});
  data.b.forEach((r, i) => { t.b[i][cast] = r[0]; });
  t._m.add(cast);
  delete t._n;                                         // normalizovaný text se při dalším hledání přepočítá
  const klic = id + ':' + cast;
  (CEKA[klic] || []).forEach(c => c.ok());
  delete CEKA[klic];
};
function dalsiZFronty() {
  while (bezi < SOUBEZNE && FRONTA.length) {
    const {src, klic} = FRONTA.shift();
    bezi++;
    const s = document.createElement('script');
    s.src = src;
    const hotovo = () => { bezi--; s.remove(); dalsiZFronty(); };
    s.onload = hotovo;
    s.onerror = () => { (CEKA[klic] || []).forEach(c => c.chyba()); delete CEKA[klic]; hotovo(); };
    document.head.appendChild(s);
  }
}
function nactiCast(k, cast) {
  if (TEXTY[k.id] && TEXTY[k.id]._m.has(cast)) return Promise.resolve();
  const klic = k.id + ':' + cast;
  return new Promise((ok, chyba) => {
    if (!CEKA[klic]) {
      CEKA[klic] = [];
      FRONTA.push({src: k.f[cast], klic});
      dalsiZFronty();
    }
    CEKA[klic].push({ok, chyba});
  });
}
const maText = (k, j) => TEXTY[k.id] && castiJazyka(j).every(c => TEXTY[k.id]._m.has(c));
const nactiText = (k, j) => Promise.all(castiJazyka(j).map(c => nactiCast(k, c)));
const CHYBA = {};                                      // knihy, jejichž text se nepodařilo načíst

const odkazKniha = (k, cesta) => `${encodeURIComponent(k.id)}/index.html${cesta || ''}`;
const nazevKnihy = k => `${esc(k.nazev)} <span class="m">${esc(k.autor)}, ${esc(k.rok)}</span>`;
const zkrat = (s, n) => s.length > n ? s.slice(0, n - 1) + '…' : s;
const plural = (n, a, b, c) => `${n} ${n === 1 ? a : n >= 2 && n <= 4 ? b : c}`;

function vykresliFiltry() {
  const tl = (klic, hodnota, popis) => {
    const novy = {...st, [klic]: hodnota, heslo: null};
    return `<a class="tl" href="${stavNaHash(novy) || '#'}"${String(st[klic]) === String(hodnota) ? ' aria-current="true"' : ''}>${esc(popis)}</a>`;
  };
  const jazyky = [...new Set(KNIHY.map(k => k.jazyk))];
  const stoleti_ = [...new Set(KNIHY.map(k => stoleti(k.rok)).filter(Boolean))].sort((a, b) => a - b);
  const skupina = (popis, obsah) => `<div class="hledat-filtr" role="group" aria-label="${esc(popis)}"><span class="m">${esc(popis)}:</span>${obsah}</div>`;
  FILTRY.innerHTML = st.heslo ? '' :
    (jazyky.length > 1 ? skupina('Jazyk originálu', tl('jazyk', 'vse', 'Vše') + jazyky.map(j => tl('jazyk', j, K.jazyky[j] || j)).join('')) : '') +
    (stoleti_.length > 1 ? skupina('Století', tl('stoleti', 'vse', 'Vše') + stoleti_.map(s => tl('stoleti', String(s), `${s}. stol.`)).join('')) : '') +
    (st.q.length >= 2 ? skupina('Hledat v', Object.entries(JAZYK_TEXTU).map(([k, p]) => tl('j', k, p)).join('')) : '');
}

const polozkaGlosare = (h, povolene, nq) => {
  const n = h.knihy.filter(([ki]) => !povolene || povolene.has(ki)).reduce((s, [, x]) => s + x, 0);
  const tvary = Object.values(h.tvary || {}).flat();
  const prvni = (nq && tvary.find(t => bezDiakritiky(t).includes(nq))) || tvary[0] || '';   // ukázat tvar, který odpovídá dotazu
  return `<a href="#heslo/${encodeURIComponent(h.id)}">${esc(h.cs)} <span class="de">${esc(prvni)}</span> <span class="n" title="výskytů v knihách">${n}</span></a>`;
};

function vykresliGlosar(povolene) {
  const hesla = hledejGlosar(K.glosar, '', povolene);
  const skupiny = Object.entries(K.kategorie).map(([kat, nazev]) => {
    const hs = hesla.filter(h => h.kat === kat).sort((a, b) => a.cs.localeCompare(b.cs, 'cs'));
    return hs.length ? `<div class="kat"><h3 class="sekce">${esc(nazev)}</h3><div class="hesla">${hs.map(h => polozkaGlosare(h, povolene)).join('')}</div></div>` : '';
  }).join('');
  return `<h2 class="sekce">Společný glosář <span class="m">${plural(hesla.length, 'heslo', 'hesla', 'hesel')}</span></h2>
    <p class="m">Pojmy sdílené všemi knihami edice s tvary originálu a počtem výskytů. Detail hesla ukáže výskyty po knihách;
    knižní specifika (osoby, místa jedné knihy) jsou v rejstříku příslušné knihy.</p>${skupiny || '<p class="prazdne">Žádné heslo.</p>'}`;
}

function vykresliHeslo(id) {
  const h = HESLO[id];
  if (!h) return `<p class="prazdne">Heslo „${esc(id)}“ ve společném glosáři není.</p><p><a href="hledani.html">← Společný glosář</a></p>`;
  const tvary = Object.entries(h.tvary || {}).map(([j, t]) => `<dt>${esc(K.jazyky[j] || j)}</dt><dd class="de">${esc(t.join(', '))}</dd>`).join('');
  const knihy = h.knihy.map(([ki, n]) => [KNIHY[ki], n]).filter(([k]) => k).map(([k, n]) =>
    `<li><a href="${odkazKniha(k, '#/heslo/' + encodeURIComponent(h.id))}">${nazevKnihy(k)}</a> – ${plural(n, 'výskyt', 'výskyty', 'výskytů')}</li>`).join('');
  return `<p class="m"><a href="hledani.html">← Společný glosář</a></p>
    <h2 class="sekce">${esc(h.cs)} <span class="m">${esc(K.kategorie[h.kat] || '')}</span></h2>
    ${h.pozn ? `<p>${esc(h.pozn)}</p>` : ''}
    ${tvary ? `<h3>Tvary v originálech</h3><dl class="tvary">${tvary}</dl>` : ''}
    <h3>Výskyty v knihách</h3><ul>${knihy}</ul>
    <p><a class="chip" href="${stavNaHash({...st, q: h.cs, heslo: null}) || '#'}">Hledat „${esc(h.cs)}“ ve všech textech</a></p>`;
}

function ukazka(k, text, v, q) {
  const t = text.b[v.i][v.jaz], o = k.oddily[text.b[v.i][2]];
  const a = Math.max(0, v.od - 80), z = Math.min(t.length, v.do + 80);
  const cesta = o ? `#/kap/${encodeURIComponent(o[0])}/${v.i}` : `#/hledat?q=${encodeURIComponent(q)}`;
  return `<a class="vysledek" href="${odkazKniha(k, cesta)}"><div${v.jaz ? ` class="de" lang="${esc(k.jazyk)}"` : ''}>${a ? '…' : ''}${esc(t.slice(a, v.od))}<mark>${esc(t.slice(v.od, v.do))}</mark>${esc(t.slice(v.do, z))}${z < t.length ? '…' : ''}</div>
    <div class="m">${o ? esc(zkrat(o[1], 70)) + ' · ' : ''}${esc(text.p[text.b[v.i][3]] || '')}${v.jaz ? ' · v originálu' : ''}</div></a>`;
}

function vykresliVysledky(knihy, povolene, nq) {
  const q = st.q;
  const glos = hledejGlosar(K.glosar, nq, povolene);
  let nacteno = 0, celkem = 0;
  const bezVysledku = [];
  const sekce = knihy.map(k => {
    const ki = KNIHY.indexOf(k);
    const hesla = hledejHeslaKnihy(k, nq), kap = hledejKapitoly(k, nq);
    const text = maText(k, st.j) ? TEXTY[k.id] : CHYBA[k.id] ? null : undefined;
    let txt = '<p class="prazdne">Načítám text knihy…</p>', pocet = 0;
    if (text === null) txt = '<p class="prazdne">Text knihy se nepodařilo načíst.</p>';
    else if (text) {
      nacteno++;
      const r = hledejVKnize(text, nq, st.j);
      pocet = r.pocet; celkem += pocet;
      const dalsi = `#/hledat?q=${encodeURIComponent(q)}${st.j !== 'vse' ? '&j=' + st.j : ''}`;
      txt = r.vys.map(v => ukazka(k, text, v, q)).join('') +
        (r.pocet > r.vys.length ? `<p><a class="chip" href="${odkazKniha(k, dalsi)}">Všech ${r.pocet} výsledků v knize →</a></p>` : '');
      if (!pocet && !hesla.length && !kap.length) { bezVysledku.push(k); return ''; }
    }
    return `<section class="kniha-vysl" data-kniha="${ki}"><h2 class="sekce"><a href="${odkazKniha(k)}">${nazevKnihy(k)}</a>
      ${text ? `<span class="m">${plural(pocet, 'výsledek', 'výsledky', 'výsledků')}</span>` : ''}</h2>
      ${hesla.length ? `<p>Rejstřík knihy: ${hesla.map(h => `<a class="chip" href="${odkazKniha(k, '#/heslo/' + encodeURIComponent(h[0]))}">${esc(h[1])} <span class="m">${h[3]}</span></a>`).join('')}</p>` : ''}
      ${kap.length ? `<p class="m">Kapitoly: ${kap.slice(0, LIMIT_KAPITOL).map(o => `<a href="${odkazKniha(k, '#/kap/' + encodeURIComponent(o[0]))}">${esc(zkrat(o[1], 90))}</a>`).join(' · ')}${kap.length > LIMIT_KAPITOL ? ' …' : ''}</p>` : ''}
      ${txt}</section>`;
  }).join('');
  const souhrn = nacteno < knihy.length
    ? `Prohledáno ${nacteno} z ${plural(knihy.length, 'knihy', 'knih', 'knih')}…`
    : `${plural(celkem, 'výsledek', 'výsledky', 'výsledků')} v textech ${plural(knihy.length, 'knihy', 'knih', 'knih')} (bez ohledu na diakritiku).`;
  return `${glos.length ? `<h2 class="sekce">Společný glosář</h2><div class="hesla">${glos.slice(0, 60).map(h => polozkaGlosare(h, povolene, nq)).join('')}</div>${glos.length > 60 ? '<p class="m">…a další hesla – upřesněte dotaz.</p>' : ''}` : ''}
    <p class="m souhrn">${souhrn}</p>${sekce}
    ${bezVysledku.length ? `<p class="m">Bez výsledků: ${bezVysledku.map(k => esc(k.nazev)).join(', ')}.</p>` : ''}`;
}

function vykresli() {
  const rid = ++poradiVykresleni;
  if (POLE.value.trim() !== st.q && document.activeElement !== POLE) POLE.value = st.q;
  vykresliFiltry();
  document.title = (st.heslo && HESLO[st.heslo] ? `${HESLO[st.heslo].cs} – ` : st.q ? `„${st.q}“ – ` : '') + TITULEK;
  if (st.heslo) { VYSL.innerHTML = vykresliHeslo(st.heslo); return; }
  const knihy = filtrujKnihy(KNIHY, st);
  const povolene = knihy.length === KNIHY.length ? null : new Set(knihy.map(k => KNIHY.indexOf(k)));
  if (st.q.length < 2) {
    VYSL.innerHTML = (st.q ? '<p class="prazdne">Zadejte alespoň dva znaky.</p>' : '') + vykresliGlosar(povolene);
    return;
  }
  const nq = bezDiakritiky(st.q);
  VYSL.innerHTML = vykresliVysledky(knihy, povolene, nq);
  knihy.filter(k => !maText(k, st.j) && !CHYBA[k.id]).forEach(k => nactiText(k, st.j).catch(() => { CHYBA[k.id] = true; }).then(() => {
    if (rid !== poradiVykresleni) return;               // mezitím jiný dotaz – vykreslí ho jeho vlastní běh
    requestAnimationFrame(() => { if (rid === poradiVykresleni) VYSL.innerHTML = vykresliVysledky(knihy, povolene, nq); });
  }));
}

function zmenStav(novy, pridatDoHistorie) {
  st = novy;
  const url = location.pathname + (stavNaHash(st) || '');
  if (pridatDoHistorie) history.pushState(null, '', url); else history.replaceState(null, '', url);
  vykresli();
}

let casovac = null;
POLE.addEventListener('input', () => {
  clearTimeout(casovac);
  casovac = setTimeout(() => zmenStav({...st, q: POLE.value.trim(), heslo: null}, false), 250);
});
$('#hledani-form').addEventListener('submit', e => {
  e.preventDefault();
  clearTimeout(casovac);
  zmenStav({...st, q: POLE.value.trim(), heslo: null}, false);
});
window.addEventListener('hashchange', () => { st = nactiStav(location.hash, ''); POLE.value = st.q; vykresli(); window.scrollTo(0, 0); });

if (location.search) history.replaceState(null, '', location.pathname + (stavNaHash(st) || ''));   // ?q= z hlavičky → #q=
POLE.value = st.q;
vykresli();
if (!st.heslo) POLE.focus();
})();
