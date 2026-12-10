/* Edice Dobové krejčovství – čtečka (statická, bez backendu; data v window.EDICE) */
(() => {
'use strict';

// ---------- čisté pomocné funkce (sdílené s testy v Node.js bez DOM)
const normNem = s => String(s || '').toLowerCase().replace(/ſ/g,'s').replace(/[åä]/g,'a').replace(/ö/g,'o').replace(/[üů]/g,'u').replace(/ß/g,'ss').replace(/th/g,'t').replace(/ey/g,'ei').replace(/ff/g,'f').replace(/dt/g,'t').replace(/ai/g,'ei').replace(/ay/g,'ei').replace(/ew/g,'eu').replace(/v/g,'f').replace(/[^a-z]/g,'');
// italský originál (kniha.yaml → jazyk: it): bez diakritiky, u/v, i/j/y, bez h, bez koncové samohlásky – jako norm_it v build.py
const normIt = s => { const x = String(s || '').toLowerCase().replace(/ſ/g,'s').normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/v/g,'u').replace(/[jy]/g,'i').replace(/h/g,'').replace(/[^a-z]/g,''); return x.length > 3 ? x.replace(/[aeiou]$/, '') : x; };
// obecná normalizace pro další jazyky (FR, LA, ES, NL, EN…) – jako norm_obecna v build.py
const normObecna = s => String(s || '').toLowerCase().replace(/ſ/g,'s').replace(/ß/g,'ss').replace(/œ/g,'oe').replace(/æ/g,'ae').normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z]/g,'');
// raně novověká angličtina (jazyk: en): vv/w, u/v, i/j/y, ck/k, z/s, zdvojená písmena, koncové e – jako norm_en v build.py
const normEn = s => { const x = String(s || '').toLowerCase().replace(/ſ/g,'s').replace(/vv/g,'w').replace(/[^a-z]/g,'').replace(/v/g,'u').replace(/j/g,'i').replace(/y/g,'i').replace(/ck/g,'k').replace(/z/g,'s').replace(/(.)\1+/g,'$1'); return x.length > 3 && x.endsWith('e') ? x.slice(0, -1) : x; };
const normFr = s => String(s || '').toLowerCase().replace(/ſ/g,'s').replace(/ß/g,'ss').replace(/œ/g,'oe').replace(/æ/g,'ae').normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z]/g,'').replace(/v/g,'u').replace(/[jy]/g,'i').replace(/(.)\1+/g,'$1');
const vyberNorm = jaz => jaz === 'de' ? normNem : jaz === 'it' ? normIt : jaz === 'en' ? normEn : jaz === 'fr' || jaz === 'es' ? normFr : normObecna;
// bezDiakritiky, plain a najdiPozici jsou ve společném jádru (jadro.js) – sdílí je čtečka, Knihovna i Hledání
const {bezDiakritiky, plain, najdiPozici, altText, STAVY} = typeof window !== 'undefined' && window.JADRO ? window.JADRO : require('./jadro.js');

function vytvorNajdiHeslo(demap, demapx, koncovky) {
  const poradi = {};
  Object.keys(demap || {}).forEach((k, i) => { poradi[k] = i; });
  return function najdiHeslo(n) {
    if (!n) return null;
    if (demapx && n in demapx) return demapx[n] || null;
    if (demap && n in demap) return demap[n];
    let nej = null;
    for (const suf of koncovky || []) {
      const zaklad = n.slice(0, -suf.length);
      if (n.endsWith(suf) && demap && zaklad in demap && (nej === null || poradi[zaklad] < nej[0])) nej = [poradi[zaklad], demap[zaklad]];
    }
    return nej ? nej[1] : null;
  };
}

function potomciOddilu(oddily, s) {
  if (!s) return [];
  return [s, ...oddily.filter(k => k.od >= s.od && k.do <= s.do && k !== s)];
}

function slucTiskoveRozsahy(vybraneOddily, pocetBloku) {
  const pokryto = new Uint8Array(pocetBloku);
  vybraneOddily.forEach(s => {
    const konec = s.deti && s.deti.length ? s.deti[0].od : s.do;
    for (let i = s.od; i < konec; i++) pokryto[i] = 1;
  });
  const rozsahy = [];
  let z = -1;
  for (let i = 0; i <= pocetBloku; i++) {
    if (i < pocetBloku && pokryto[i]) { if (z < 0) z = i; }
    else if (z >= 0) { rozsahy.push([z, i]); z = -1; }
  }
  return rozsahy;
}

function vypoctiPoziciBubliny(rect, bub, vp, scroll) {
  const okraj = 8, mezera = 8;
  const x = Math.max(okraj, Math.min(rect.left - 16, vp.w - bub.w - okraj));
  const doleVe = rect.bottom + mezera + bub.h <= vp.h - okraj;
  const nahoreVic = rect.top > vp.h - rect.bottom;
  let yView;
  if (doleVe || !nahoreVic) {
    yView = Math.min(rect.bottom + mezera, Math.max(okraj, vp.h - bub.h - okraj));
  } else {
    yView = Math.max(okraj, rect.top - bub.h - mezera);
  }
  return {left: Math.round(scroll.x + x), top: Math.round(scroll.y + yView), nahore: !doleVe && nahoreVic};
}

// hash čtečky (#/kap/<id>/<blok>, #/hledat?q=…&j=de) → {c: části cesty, dotaz}; dekóduje se jen cesta (každá část
// zvlášť, neplatné % zůstane, jak je), dotaz zůstává zakódovaný pro URLSearchParams – & ? + v hledaném textu přežijí
function rozeberHash(hash) {
  const h = String(hash || '').replace(/^#\/?/, '');
  const i = h.indexOf('?');
  const dek = s => { try { return decodeURIComponent(s); } catch (e) { return s; } };
  return {c: (i < 0 ? h : h.slice(0, i)).split('/').map(dek), dotaz: i < 0 ? '' : h.slice(i + 1)};
}

function castiProRozsah(casti, od, doo) {
  if (!casti || !casti.length) return [];
  if (od == null || doo == null) return casti;
  return casti.filter(c => c.od < doo && c.do > od);
}

if (typeof module !== 'undefined' && module.exports && typeof document === 'undefined') {
  module.exports = {normNem, normIt, normEn, normFr, normObecna, vyberNorm, bezDiakritiky, plain, vytvorNajdiHeslo, potomciOddilu, slucTiskoveRozsahy, najdiPozici, vypoctiPoziciBubliny, castiProRozsah, rozeberHash};
  return;
}

const E = window.EDICE, M = E.meta;
const $ = s => document.querySelector(s);
const OBSAH = $('#obsah');
// texty z projekt.yaml → texty (build je předá v E.projekt.texty); kniha.yaml je může přepsat stejným klíčem
const P = E.projekt || {}, TEXTY = P.texty || {};
const text = k => String(M[k] ?? TEXTY[k] ?? '');
const LZE_HLASIT = Boolean(P.email || P.formular);      // odkaz „nahlásit chybu“ jen s e-mailem nebo formulářem
const STAV_PORADI = ['zkontrolovano','prelozeno','castecne','chybi_preklad','chybi_original'];

// ---------- úložiště (nemusí být k dispozici)
const uloz = (k, v) => { try { localStorage.setItem('edice.' + k, JSON.stringify(v)); } catch (e) {} };
const nacti = (k, d) => { try { const v = localStorage.getItem('edice.' + k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } };

// ---------- indexy a dynamické načítání částí velkých knih (kompatibilní s file://)
const ODD = E.oddily, STR = E.stranky;
const BL = E.casti ? new Array(E.bloky_pocet || 0) : E.bloky;
const castiHotove = new Set(), castiSluby = {};
window.EDICE_CAST = (ci, arr) => {
  const c = E.casti && E.casti[ci];
  if (!c) return;
  for (let k = 0; k < arr.length; k++) BL[c.od + k] = arr[k];
  castiHotove.add(ci);
};
function nactiCastObj(c) {
  if (castiHotove.has(c.i)) return Promise.resolve();
  if (!castiSluby[c.i]) {
    castiSluby[c.i] = new Promise((ok, err) => {
      const sc = document.createElement('script');
      sc.src = c.f;
      sc.onload = () => ok();
      sc.onerror = () => { delete castiSluby[c.i]; err(new Error('Nepodařilo se načíst ' + c.f)); };
      document.head.appendChild(sc);
    });
  }
  return castiSluby[c.i];
}
function chybiCasti(seznam) { return seznam.filter(c => !castiHotove.has(c.i)); }
function nactiCasti(od, doo) {
  if (!E.casti) return Promise.resolve();
  const chybi = chybiCasti(castiProRozsah(E.casti, od, doo));
  return chybi.length ? Promise.all(chybi.map(nactiCastObj)) : Promise.resolve();
}
function castiProBloky(indexy) {
  if (!E.casti || !indexy.length) return [];
  const mnoz = new Set();
  for (const bi of indexy) {
    const c = E.casti.find(x => bi >= x.od && bi < x.do);
    if (c) mnoz.add(c);
  }
  return [...mnoz];
}
function nactiCastiProBloky(indexy) {
  const chybi = chybiCasti(castiProBloky(indexy));
  return chybi.length ? Promise.all(chybi.map(nactiCastObj)) : Promise.resolve();
}
const oddil = {}; ODD.forEach((s, i) => { s.i = i; oddil[s.id] = s; s.deti = []; });
ODD.forEach(s => { if (s.rodic) oddil[s.rodic].deti.push(s); });
const strana = {}; STR.forEach((p, i) => { p.i = i; strana[p.id] = p; });
const heslo = {}; E.hesla.forEach(h => heslo[h.id] = h);
const JAZYK = M.jazyk || E.jazyk || 'de';
const normDe = vyberNorm(JAZYK);
const NAZEV_ORIG = E.orig_nazev || {de: 'Německý originál', it: 'Italský originál', fr: 'Francouzský originál', la: 'Latinský originál', es: 'Španělský originál', nl: 'Nizozemský originál', en: 'Anglický originál', pl: 'Polský originál', cs: 'Český originál'}[JAZYK] || 'Originál';

// ---------- pomocné
const esc = s => String(s ?? '').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
const strop = (s, n) => s.length > n ? s.slice(0, n - 1) + '…' : s;
// označení strany: foliace (fol. XII r) nebo stránkování (str. 12) podle kniha.yaml → strankovani
const folio = p => !p.list ? p.id : (/^([IVXLC]+|\d+)$/.test(p.list) && M.strankovani !== 'strany') ? `fol. ${p.list} ${p.strana === 'verso' ? 'v' : 'r'}` : /^\d+$/.test(p.list) ? `str. ${p.list}` : p.list;
const folioDlouze = p => !p.list ? p.id : (/^([IVXLC]+|\d+)$/.test(p.list) && M.strankovani !== 'strany') ? `list ${p.list}, ${p.strana === 'verso' ? 'rub (verso)' : 'líc (recto)'}` : /^\d+$/.test(p.list) ? `strana ${p.list}` : p.list;
// id strany e-rara = základ + číslo skenu; `sken.id_skoky` ({sken: nový základ}) pro digitalizace, kde id stran nejsou souvislá;
// `sken.stran_na_snimek` (výchozí 1) pro portály, které snímají dvojstrany: id = ⌊(základ + sken) / stran_na_snimek⌋
const eraraId = p => {
  let z = M.sken.zaklad_id || 0;
  for (const [k, v] of Object.entries(M.sken.id_skoky || {}).sort((a, b) => a[0] - b[0])) if (Number(p.sken) >= Number(k)) z = v;
  return Math.floor((z + Number(p.sken)) / (M.sken.stran_na_snimek || 1));
};
// strana s polem sken_jinde (chybí v hlavním skenu) ukazuje sken jiného exempláře nebo vydání
const skenPopis = p => p.sj ? esc(p.sj.popis) : `sken č. ${p.sken}`;
const skenUrl = p => p.sj ? p.sj.strana : M.sken.url_strana.replace('{sken}', p.sken).replace('{sken5}', String(p.sken).padStart(5, '0')).replace('{sken4}', String(p.sken).padStart(4, '0')).replace('{erara_id}', eraraId(p));
const skenObr = (p, w) => p.sj ? p.sj.obrazek.replaceAll('{sirka}', w) : M.sken.url_obrazek.replace('{sken}', p.sken).replace('{sken5}', String(p.sken).padStart(5, '0')).replace('{sken4}', String(p.sken).padStart(4, '0')).replace('{erara_id}', eraraId(p)).replaceAll('{sirka}', w);
const hlavniOddil = s => { while (s && s.rodic) s = oddil[s.rodic]; return s; };
const cestaOddilu = s => { const c = []; while (s) { c.unshift(s); s = s.rodic ? oddil[s.rodic] : null; } return c; };

// tvar originálu → heslo glosáře: přesný tvar z glosáře (E.demap), výjimky (E.demapx; '' = nepropojovat),
// jinak základ + běžná koncovka (E.koncovky) – stejné pravidlo jako v build.py (odvod_tvar)
const najdiHeslo = vytvorNajdiHeslo(E.demap, E.demapx, E.koncovky);

// inline formátování: **tučně**, *kurzíva*, [^n] poznámka, {Termín} odkaz do glosáře, [[id strany|text]] odkaz na stranu
function inline(s, ctx) {
  let h = esc(s);
  h = h.replace(/\[\[([^|\]]+)\|([^\]]+)\]\]/g, (m, id, t) => strana[id] ? `<a class="odkaz-str" href="#/strana/${id}" data-str="${id}">${t}</a>` : t);
  h = h.replace(/\*\*(.+?)\*\*/g, '<b>$1</b>').replace(/(^|[^*])\*([^*\s][^*]*?)\*(?!\*)/g, '$1<i>$2</i>');
  h = h.replace(/\[\^(\d+)\]/g, (m, n) => ctx && ctx.p ? `<sup class="fn"><a href="#" data-fn="${ctx.p.id}:${n}">${n}</a></sup>` : '');
  h = h.replace(/\{([^}]*)\}\*?/g, (m, t) => {
    const id = najdiHeslo(normDe(t.split('/')[0])) || najdiHeslo(normDe(t));
    return id ? `<a class="term" href="#/heslo/${id}" data-h="${id}">[${t}]</a>` : `<span class="term">[${t}]</span>`;
  });
  return h;
}
function hodnota(v, typ, ctx) {
  if (v == null || v === '') return '';
  if (typ === 'seznam' && Array.isArray(v)) return '<ul>' + v.map(x => `<li>${inline(x, ctx)}</li>`).join('') + '</ul>';
  if (typ === 'verse' && Array.isArray(v)) return '<p class="verse">' + v.map(x => inline(x, ctx)).join('<br>') + '</p>';
  if (typ === 'tabulka' && Array.isArray(v)) return '<div class="tab-wrap"><table>' + v.map(r => '<tr>' + (Array.isArray(r) ? r : [r]).map(c => `<td>${inline(c, ctx)}</td>`).join('') + '</tr>').join('') + '</table></div>';
  if (Array.isArray(v)) return '<ul>' + v.map(x => `<li>${inline(x, ctx)}</li>`).join('') + '</ul>';
  return String(v).split(/\n\s*\n/).map(x => `<p>${inline(x, ctx).replace(/\n/g, '<br>')}</p>`).join('');
}

// ---------- vykreslení rozsahu bloků se značkami stran a poznámkami
// nahlášení chyby: e-mail (záloha) – v = {sporny, navrh, vysvetleni} z formuláře, pokud už je uživatel vyplnil
const odkazStrany = p => location.href.split('#')[0] + (p ? '#/strana/' + p.id : '');
const hlasit = (p, v = {}) => {
  const predmet = `${M.nazev}${p ? ' – ' + folio(p) : ''} – oprava`;
  const telo = `Kniha: ${M.nazev} (${[M.nazev_orig, M.rok].filter(Boolean).join(', ')})
Strana: ${p ? `${folio(p)} (soubor ${p.id}.yaml, sken ${p.sken})` : v.strana || ''}
Odkaz: ${odkazStrany(p)}

Sporný termín / citace: ${v.sporny || ''}

Navrhovaný termín / oprava: ${v.navrh || ''}

Vysvětlení / zdroj: ${v.vysvetleni || ''}
`;
  return `mailto:${P.email || ''}?subject=${encodeURIComponent(predmet)}&body=${encodeURIComponent(telo)}`;
};
const ovZnacka = p => p.ov
  ? ` · <span class="ov" title="Stranu prošel a schválil člověk${p.ov.datum ? ' ' + esc(p.ov.datum) : ''}${p.ov.kdo ? ' (' + esc(p.ov.kdo) + ')' : ''}">✓ ověřeno člověkem</span>`
  : ' · <span class="neov" title="Stranu zatím neověřil člověk">neověřeno člověkem</span>';
function predel(p, prvni, extraTrida = '') {
  const strn = p.strana === 'verso' ? 'levá strana' : 'pravá strana';
  return `<div class="predel${extraTrida ? ' ' + extraTrida : ''}" id="p-${p.id}"><span class="ik">📄</span><span>${prvni ? 'Strana' : 'Začátek strany'} <b>${M.strankovani === 'strany' && /^\d+$/.test(p.list) ? p.list : folio(p)}</b> (${skenPopis(p)}, ${strn})</span>
    <a href="#/strana/${p.id}">samostatná strana</a><a href="${skenUrl(p)}" target="_blank" rel="noopener">sken ↗</a>${LZE_HLASIT ? `<a href="${hlasit(p)}" data-hlasit="${p.id}" title="Poslat opravu nebo připomínku k této straně">nahlásit chybu</a>` : ''}
    <span class="stav"><span class="tecka" style="background:var(--st-${p.stav})"></span>${STAVY[p.stav] || p.stav}${ovZnacka(p)}</span></div>`;
}
function poznamkyStrany(p, pouzite) {
  const ns = Object.keys(p.pozn || {}).filter(n => pouzite.has(n)).sort((a, b) => a - b);
  if (!ns.length) return '';
  return `<div class="poznamky"><span class="nadp">Poznámky překladatele · ${folio(p)}</span><ol>` +
    ns.map(n => `<li value="${n}" id="fn-${p.id}-${n}">${inline(p.pozn[n], null)}</li>`).join('') + '</ol></div>';
}
function vykresli(od, doo, moznosti = {}) {
  const sOrig = moznosti.orig !== false;
  const sPredel = moznosti.predel !== false;
  let h = '', akt = null, pouzite = new Set();
  const zavri = () => { if (akt) h += poznamkyStrany(akt, pouzite); };
  for (let i = od; i < doo; i++) {
    const b = BL[i], p = STR[b.p];
    const jeU1 = Boolean(moznosti.tisk && b.t === 'nadpis' && (b.u || 2) === 1);
    let u1NaPredelu = false;
    if (p !== akt) {
      zavri(); akt = p; pouzite = new Set();
      if (sPredel) {
        u1NaPredelu = jeU1;
        h += predel(p, i === od && p.od === i, u1NaPredelu ? 'u1-zacatek' : '');
      }
    }
    const ctx = {p};
    const cs = b.cs == null ? '' : JSON.stringify(b.cs);
    (cs.match(/\[\^(\d+)\]/g) || []).forEach(m => pouzite.add(m.slice(2, -1)));
    const tridy = ['radek', b.t, b.c ? 'c' : '', b.z ? 'z' : '', jeU1 && !u1NaPredelu ? 'u1-zacatek' : ''].filter(Boolean).join(' ');
    if (b.t === 'obrazek') {
      h += `<div class="${tridy}" id="b${i}"><figure><a class="obr-plne" href="obrazky/${esc(b.img)}" target="_blank" rel="noopener" title="Otevřít obrázek v plné velikosti"><img loading="lazy" src="obrazky/${esc(b.img)}" alt="${esc(altText(b.popis))}"></a>${b.popis ? `<figcaption>${inline(b.popis, ctx)}</figcaption>` : ''}</figure></div>`;
      continue;
    }
    let de, cz;
    if (b.t === 'nadpis') {
      const tag = 'h' + Math.min(4, (b.u || 2) + 1);
      const s = ODD.find(x => x.od === i);
      de = b.de ? `<${tag}>${inline(b.de, ctx)}</${tag}>` : '';
      cz = b.cs ? `<${tag}>${s ? `<a href="#/kap/${s.id}" style="color:inherit;text-decoration:none">` : ''}${inline(b.cs, ctx)}${s ? '</a>' : ''}</${tag}>` : '<span class="chybi">[překlad chybí]</span>';
    } else {
      de = hodnota(b.de, b.t, ctx);
      cz = b.cs == null ? '<span class="chybi">[překlad zatím chybí]</span>' : hodnota(b.cs, b.t, ctx);
    }
    h += `<div class="${tridy}" id="b${i}">` + (sOrig ? `<div class="de" lang="${JAZYK}">${de}</div>` : '') + `<div class="cs">${cz}</div></div>`;
  }
  zavri();
  return h;
}
const zahlaviSloupcu = `<div class="zahlavi-sloupcu"><span class="de">${NAZEV_ORIG} (${esc(M.rok)})</span><span>Český překlad</span></div>`;

// ---------- navigace mezi oddíly
function dalsiOddil(s) {
  return ODD.find(k => k.od >= s.do && k.u === s.u) || ODD.find(k => k.od >= s.do) || null;
}
function predchoziOddil(s) {
  let r = null;
  for (const k of ODD) { if (k.do <= s.od && k.u <= s.u) r = k; }
  if (!r) for (const k of ODD) { if (k.do <= s.od) r = k; }
  return r;
}
const navOdkaz = (s, smer) => s ? `<a class="${smer}" href="#/kap/${s.id}" data-klav="${smer}"><small>${smer === 'dalsi' ? 'Další →' : '← Předchozí'}</small>${esc(strop(plain(s.cs || s.de), 70))}</a>` : '<span></span>';

// ---------- pohledy
function vykresliStromObsahu(aktivniId) {
  const otevrit = new Set();
  if (aktivniId && oddil[aktivniId]) cestaOddilu(oddil[aktivniId]).forEach(x => otevrit.add(x.id));
  const strom = s => {
    const p = STR[s.p];
    const jeAkt = s.id === aktivniId;
    const pol = `<a class="pol${jeAkt ? ' aktivni' : ''}" href="#/kap/${s.id}"${jeAkt ? ' aria-current="location"' : ''}><span class="fol">${folio(p)}</span>${inline(s.cs || s.de, null)}</a>`;
    if (!s.deti.length) return `<li class="u${s.u}">${pol}</li>`;
    return `<li class="u${s.u}"><details${otevrit.has(s.id) ? ' open' : ''}><summary>${pol}</summary><ul>${s.deti.map(strom).join('')}</ul></details></li>`;
  };
  return `<ul class="toc">${ODD.filter(s => !s.rodic).map(strom).join('')}</ul>`;
}
function napojRozbalVse(tlacitko, kontejner) {
  if (!tlacitko || !kontejner) return;
  const aktualizuj = () => {
    const det = [...kontejner.querySelectorAll('details')];
    const vseOtevreno = det.length > 0 && det.every(d => d.open);
    tlacitko.textContent = vseOtevreno ? 'Sbalit vše' : 'Rozbalit vše';
    tlacitko.setAttribute('aria-pressed', String(vseOtevreno));
  };
  tlacitko.onclick = () => {
    const det = [...kontejner.querySelectorAll('details')];
    const otevrit = !det.every(d => d.open);
    det.forEach(d => { d.open = otevrit; });
    aktualizuj();
  };
  kontejner.addEventListener('toggle', aktualizuj, true);
  aktualizuj();
}

const V = {};
V.obsah = () => {
  const celk = STR.length;
  const postup = STAV_PORADI.filter(s => E.stav[s]).map(s => `<span style="width:${100 * E.stav[s] / celk}%;background:var(--st-${s})" title="${STAVY[s]}: ${E.stav[s]}"></span>`).join('');
  const leg = STAV_PORADI.filter(s => E.stav[s]).map(s => `<span><span class="tecka" style="background:var(--st-${s})"></span>${STAVY[s]} ${E.stav[s]}</span>`).join('');
  const tit = STR[0];
  const zalohaOnErr = E.titul_zaloha
    ? `if(!this.dataset.z){this.dataset.z=1;this.src='obrazky/${esc(E.titul_zaloha)}'}else{this.closest('figure').hidden=true}`
    : `this.closest('figure').hidden=true`;
  const maVetve = ODD.some(s => s.deti.length);
  return `<div class="titul"><div>
    <h1>${esc(M.nazev)}<span class="de">${esc(M.nazev_orig)} – ${esc(M.podtitul || '')}</span></h1>
    <p class="uvod">${[M.autor + (M.autor_zivot ? ` (${M.autor_zivot})` : ''), M.vydani, M.rozsah, M.vd16 || M.katalog]
      .filter(Boolean).map(esc).join('. ')}.</p>
    <p>${esc(M.popis || '')}</p>
    <p class="m">Překlad: ${esc(M.prekladatel || '')}. Sken: ${esc(M.sken.instituce)}, ${esc(M.sken.signatura)}${M.sken.url_dilo ? ` (<a href="${M.sken.url_dilo}" target="_blank" rel="noopener">${esc(M.sken.portal || 'digitalizace')} ↗</a>)` : ''}.</p>
    <div class="postup">${postup}</div><div class="legenda">${leg}</div>
    <p class="m"><span class="ov">✓</span> Ověřeno člověkem: <b>${E.overeno || 0}</b> z ${celk} stran (ostatní prošly jen strojovou kontrolou).</p>
    <p>${ODD.length ? `<a class="chip" href="#/kap/${ODD[0].id}">Začít číst</a>` : ''}<a class="chip" href="#/strany">Listovat po stranách</a><a class="chip" href="#/rejstrik">Věcný rejstřík</a><a class="chip" href="#/tisk">Stáhnout PDF</a></p>
  </div>${tit ? `<figure><a href="${skenUrl(tit)}" target="_blank" rel="noopener"><img src="${skenObr(tit, 520)}" alt="${esc(M.titul_popisek || (M.rok ? `Titulní list tisku z roku ${M.rok}` : 'Titulní list tisku'))}" loading="lazy" onerror="${zalohaOnErr}"></a><figcaption>${esc(M.titul_popisek || 'Titulní list')} (${esc(M.sken.kratce || M.sken.instituce)})</figcaption></figure>` : ''}</div>
  <div class="sekce-radek"><h2 class="sekce">Obsah</h2>${maVetve ? '<button type="button" class="tl" id="toc-vse" aria-pressed="false">Rozbalit vše</button>' : ''}</div>
  <div id="toc-hlavni">${vykresliStromObsahu(null)}</div>`;
};

V.kap = (id, blok) => {
  const s = oddil[id];
  if (!s) return V.nenalezeno();
  const cesta = cestaOddilu(s).slice(0, -1).map(x => `<a href="#/kap/${x.id}">${esc(strop(plain(x.cs || x.de), 50))}</a>`).join(' › ');
  const p1 = STR[BL[s.od] ? BL[s.od].p : s.p], p2 = STR[BL[Math.max(s.od, s.do - 1)] ? BL[Math.max(s.od, s.do - 1)].p : s.p];
  const rozsah = p1 === p2 ? folio(p1) : `${folio(p1)} – ${folio(p2)}`;
  const nav = `<div class="nav-ctecka">${navOdkaz(predchoziOddil(s), 'predchozi')}${navOdkaz(dalsiOddil(s), 'dalsi')}</div>`;
  const pod = s.deti.length ? `<p class="m">Obsahuje: ${s.deti.map(d => `<a href="#/kap/${d.id}">${esc(strop(plain(d.cs || d.de), 60))}</a>`).join(' · ')}</p>` : '';
  setTimeout(() => blok != null && cil('b' + blok), 0);
  return `<p class="drobky"><a href="#/">Obsah</a>${cesta ? ' › ' + cesta : ''}</p>
    <h1>${inline(s.cs || s.de, null)}<span class="de" lang="${JAZYK}">${inline(s.de, null)}</span></h1>
    <p class="m">${rozsah} · <a href="#/tisk/${s.id}">PDF této části</a></p>${pod}${nav}
    <div class="ctecka">${zahlaviSloupcu}${vykresli(s.od, s.do)}</div>${nav}`;
};

V.vse = () => `<h1>${esc(M.nazev)} – celá kniha</h1>${zahlaviSloupcu}<div class="ctecka">${vykresli(0, BL.length)}</div>`;

V.strana = id => {
  const p = strana[id];
  if (!p) return V.nenalezeno();
  const pred = STR[p.i - 1], dal = STR[p.i + 1];
  const s = ODD.filter(x => x.od <= Math.max(p.od, 0) && x.do > p.od).pop() || ODD.filter(x => x.od <= p.od).pop();
  const nav = `<div class="nav-ctecka">${pred ? `<a class="predchozi" href="#/strana/${pred.id}" data-klav="predchozi"><small>← Předchozí strana</small>${folio(pred)}</a>` : '<span></span>'}${dal ? `<a class="dalsi" href="#/strana/${dal.id}" data-klav="dalsi"><small>Další strana →</small>${folio(dal)}</a>` : ''}</div>`;
  const obsah = p.do > p.od ? vykresli(p.od, p.do) : `${predel(p, true)}<p class="prazdne">Tato strana zatím nemá přepsaný text. Podívejte se na sken.</p>`;
  const sekce = s ? `<p class="m">Kapitola: ${cestaOddilu(s).map(x => `<a href="#/kap/${x.id}">${esc(strop(plain(x.cs || x.de), 60))}</a>`).join(' › ')}</p>` : '';
  const skenZap = !document.body.classList.contains('bez-sken');
  return `<p class="drobky"><a href="#/">Obsah</a> › <a href="#/strany">Strany</a></p>
    <div class="strana-hlava"><h1>${folio(p)}<span class="de">${folioDlouze(p)} · ${skenPopis(p)}</span></h1>
    <button type="button" class="tl" id="prepinac-sken" aria-pressed="${skenZap}">${skenZap ? 'Skrýt sken' : 'Zobrazit sken'}</button></div>${sekce}${nav}
    <div class="strana-layout"><div class="ctecka">${zahlaviSloupcu}${obsah}</div>
    <aside class="sken-panel"><a href="${skenUrl(p)}" target="_blank" rel="noopener"><img src="${skenObr(p, 700)}" alt="Sken ${folio(p)}" loading="lazy" onerror="this.alt='Náhled skenu není dostupný (offline?)'"></a>
    <p class="m">${p.sj ? `Strana v hlavním skenu chybí – náhled: ${esc(p.sj.popis)}.` : `Náhled skenu (${esc(M.sken.kratce || M.sken.instituce)}, ${esc(M.sken.id)}, sken ${p.sken}).`} <a href="${skenUrl(p)}" target="_blank" rel="noopener">Otevřít na ${esc(M.sken.portal || 'webu knihovny')} ↗</a></p></aside></div>${nav}`;
};

V.strany = () => {
  const skup = {};
  STR.forEach(p => { const s = hlavniOddil(ODD.filter(x => x.od <= p.od).pop() || ODD[0]); (skup[s.id] = skup[s.id] || {s, p: []}).p.push(p); });
  const leg = STAV_PORADI.filter(s => E.stav[s]).map(s => `<span><span class="tecka" style="background:var(--st-${s})"></span>${STAVY[s]} ${E.stav[s]}</span>`).join('');
  return `<h1>Strany tisku<span class="de">${M.strankovani === 'strany' ? 'Listování podle původního stránkování tisku' : 'Listování podle původní foliace (líc r / rub v)'}</span></h1>
    <p class="uvod">${esc(M.strany_poznamka || '')}</p><div class="legenda">${leg}</div>` +
    Object.values(skup).map(g => `<h2 class="sekce">${inline(g.s.cs || g.s.de, null)}</h2><div class="mrizka">` +
      g.p.map(p => `<a href="#/strana/${p.id}" style="--c:var(--st-${p.stav})" title="${STAVY[p.stav]}${p.ov ? ' · ověřeno člověkem' : ''}">${folio(p)}${p.ov ? ' <span class="ov">✓</span>' : ''}<small>sken ${p.sken}</small></a>`).join('') + '</div>').join('');
};

V.rejstrik = () => {
  const kat = Object.entries(E.kategorie);
  const podnadpis = text('rejstrik_podnadpis');
  return `<h1>Věcný rejstřík${podnadpis ? `<span class="de">${esc(podnadpis)}</span>` : ''}</h1>
    <input class="filtr" id="filtr" type="search" placeholder="Filtrovat hesla (česky i v originále)…" aria-label="Filtrovat hesla">
    ${kat.map(([k, nazev]) => {
      const hs = E.hesla.filter(h => h.kat === k).sort((a, b) => a.cs.localeCompare(b.cs, 'cs'));
      if (!hs.length) return '';
      return `<div class="kat"><h2 class="sekce">${esc(nazev)}</h2><div class="hesla">${hs.map(h =>
        `<a href="#/heslo/${h.id}" data-f="${esc(bezDiakritiky(h.cs + ' ' + h.de.join(' ')))}">${esc(h.cs)} <span class="de">${esc(h.de[0] || '')}</span> <span class="n">${h.v.length}</span></a>`).join('')}</div></div>`;
    }).join('')}`;
};

V.heslo = id => {
  const h = heslo[id];
  if (!h) return V.nenalezeno();
  const vys = h.v.map(([bi, od, do_]) => {   // výskyt = [blok, začátek, konec] v čistém textu bloku
    const b = BL[bi], p = STR[b.p], s = oddil[b.s], cs = plain(b.cs);
    const a = Math.max(0, od - 70), z = Math.min(cs.length, do_ + 70);
    return `<div class="vyskyt"><div class="kontext">${a ? '…' : ''}${esc(cs.slice(a, od))}<mark>${esc(cs.slice(od, do_))}</mark>${esc(cs.slice(do_, z))}${z < cs.length ? '…' : ''}</div>
      <div class="m"><a href="#/kap/${s.id}/${bi}">${esc(strop(plain(s.cs || s.de), 70))}</a> · <a href="#/strana/${p.id}">${folio(p)}</a></div></div>`;
  }).join('');
  return `<p class="drobky"><a href="#/rejstrik">Rejstřík</a> › ${esc(E.kategorie[h.kat] || '')}</p>
    <h1>${esc(h.cs)}<span class="de">${esc(h.de.join(', '))}</span></h1>
    ${h.pozn ? `<p>${esc(h.pozn)}</p>` : ''}
    <h2 class="sekce">Výskyty v překladu (${h.v.length})</h2>${vys || '<p class="prazdne">V přeloženém textu zatím bez výskytu.</p>'}`;
};

V.hledat = (q, jazFiltr = 'vse') => {
  q = (q || '').trim();
  if (!['vse', 'cs', 'de'].includes(jazFiltr)) jazFiltr = 'vse';
  const box = $('#q'); if (box && box.value !== q) box.value = q;
  if (q.length < 2) return '<h1>Hledání</h1><p class="prazdne">Zadejte alespoň dva znaky.</p>';
  const nq = bezDiakritiky(q);
  const hesla = E.hesla.filter(h => bezDiakritiky(h.cs + ' ' + h.de.join(' ')).includes(nq));
  const jazyky = jazFiltr === 'vse' ? ['cs', 'de'] : [jazFiltr];
  const vys = [];
  for (let i = 0; i < BL.length && vys.length < 300; i++) {
    const b = BL[i];
    for (const jaz of jazyky) {
      if (vys.length >= 300) break;
      const t = plain(b[jaz]); if (!t) continue;
      const sh = najdiPozici(t, nq);
      if (sh) vys.push({i, jaz, t, od: sh.od, do: sh.do});
    }
  }
  const filtry = [
    ['vse', 'Vše'],
    ['cs', 'Jen překlad'],
    ['de', 'Jen originál'],
  ].map(([k, pop]) => `<a class="tl" href="#/hledat?q=${encodeURIComponent(q)}${k === 'vse' ? '' : '&j=' + k}"${jazFiltr === k ? ' aria-current="true"' : ''}>${pop}</a>`).join('');
  const radky = vys.map(v => {
    const b = BL[v.i], p = STR[b.p], s = oddil[b.s];
    const a = Math.max(0, v.od - 80), z = Math.min(v.t.length, v.do + 80);
    return `<a class="vysledek" href="#/kap/${s.id}/${v.i}"><div${v.jaz === 'de' ? ` class="de" lang="${JAZYK}"` : ''}>${a ? '…' : ''}${esc(v.t.slice(a, v.od))}<mark>${esc(v.t.slice(v.od, v.do))}</mark>${esc(v.t.slice(v.do, z))}${z < v.t.length ? '…' : ''}</div>
      <div class="m">${esc(strop(plain(s.cs || s.de), 70))} · ${folio(p)}${v.jaz === 'de' ? ' · v originálu' : ''}</div></a>`;
  }).join('');
  return `<h1>Hledání: „${esc(q)}“</h1>
    <div class="hledat-filtr" role="group" aria-label="Filtr jazyka">${filtry}</div>
    ${hesla.length ? `<p>Hesla rejstříku: ${hesla.map(h => `<a class="chip" href="#/heslo/${h.id}">${esc(h.cs)}</a>`).join('')}</p>` : ''}
    <p class="m">${vys.length >= 300 ? 'Prvních 300' : vys.length} výsledků (bez ohledu na diakritiku).</p>${radky}`;
};

V.tisk = vybrany => {
  const predvybrane = new Set(vybrany && oddil[vybrany] ? potomciOddilu(ODD, oddil[vybrany]).map(x => x.id) : []);
  const strom = ODD.map(s => `<label class="u${s.u}"><input type="checkbox" value="${s.id}"${predvybrane.has(s.id) ? ' checked' : ''}> ${esc(strop(plain(s.cs || s.de), 90))} <span class="m">${folio(STR[s.p])}</span></label>`).join('');
  setTimeout(() => {
    const strom = $('#tisk-strom');
    strom.addEventListener('change', e => {
      const s = oddil[e.target.value]; if (!s) return;
      potomciOddilu(ODD, s).slice(1).forEach(k => { strom.querySelector(`input[value="${k.id}"]`).checked = e.target.checked; });
    });
    $('#tisk-cela').onclick = () => strom.querySelectorAll('input').forEach(x => x.checked = true);
    $('#tisk-nic').onclick = () => strom.querySelectorAll('input').forEach(x => x.checked = false);
    $('#tisk-go').onclick = () => tiskni();
  }, 0);
  return `<h1>Stáhnout PDF<span class="de">Výběr se vytiskne přes dialog prohlížeče – zvolte „Uložit jako PDF“.</span></h1>
  <div class="tisk-volby">
    <fieldset><legend>Co vytisknout</legend>
      <p><label><input type="radio" name="rozsah" value="kap" checked> vybrané kapitoly</label><br>
      <label><input type="radio" name="rozsah" value="str"> rozsah stran od <select id="tisk-od">${STR.map(p => `<option value="${p.i}">${folio(p)}</option>`).join('')}</select>
       do <select id="tisk-do">${STR.map((p, i) => `<option value="${p.i}"${i === STR.length - 1 ? ' selected' : ''}>${folio(p)}</option>`).join('')}</select></label></p>
      <p><button class="tl" id="tisk-cela" type="button">Vybrat vše</button> <button class="tl" id="tisk-nic" type="button">Zrušit výběr</button></p>
      <div class="tisk-strom" id="tisk-strom">${strom}</div>
    </fieldset>
    <fieldset><legend>Podoba</legend>
      <p><label><input type="radio" name="jazyk" value="cs" checked> jen český překlad</label><br>
      <label><input type="radio" name="jazyk" value="oba"> originál + překlad (dva sloupce)</label></p>
      <p><label><input type="checkbox" id="tisk-poz" checked> poznámky překladatele</label><br>
      <label><input type="checkbox" id="tisk-pre" checked> předěly stran tisku</label></p>
      <button class="tl velke" id="tisk-go" type="button" aria-pressed="true">Vytvořit PDF</button>
      <p class="m">Tip: v dialogu tisku vypněte „Záhlaví a zápatí“ a zapněte „Grafika na pozadí“.</p>
    </fieldset>
  </div>`;
};
async function tiskni() {
  const oba = document.querySelector('input[name="jazyk"]:checked').value === 'oba';
  const rozsahy = [];
  if (document.querySelector('input[name="rozsah"]:checked').value === 'str') {
    const a = +$('#tisk-od').value, b = +$('#tisk-do').value;
    rozsahy.push([STR[Math.min(a, b)].od, STR[Math.max(a, b)].do]);
  } else {
    const vyb = [...document.querySelectorAll('#tisk-strom input:checked')].map(x => oddil[x.value]);
    rozsahy.push(...slucTiskoveRozsahy(vyb, BL.length));
  }
  if (!rozsahy.length) { alert('Vyberte alespoň jednu kapitolu nebo rozsah stran.'); return; }
  const btn = $('#tisk-go');
  if (E.casti) {
    if (btn) { btn.disabled = true; btn.textContent = 'Načítám text…'; }
    try {
      await Promise.all(rozsahy.map(([a, b]) => nactiCasti(a, b)));
    } catch (e) {
      alert('Nepodařilo se načíst část textu pro tisk.');
      return;
    } finally {
      if (btn) { btn.disabled = false; btn.textContent = 'Vytvořit PDF'; }
    }
  }
  const sPredely = $('#tisk-pre').checked;
  const out = $('#tisk-vystup');
  out.innerHTML = `<div class="tisk-titul"><h1>${esc(M.nazev)}</h1><p class="de">${esc(M.nazev_orig)}</p><p>${esc(M.autor)}, ${esc(M.vydani)}</p><p class="m">Český překlad · ${new Date().toLocaleDateString('cs-CZ')}</p></div>` +
    rozsahy.map(([a, b]) => `<div class="ctecka">${oba ? zahlaviSloupcu : ''}${vykresli(a, b, {orig: oba, tisk: true, predel: sPredely})}</div>`).join('');
  if (!$('#tisk-poz').checked) out.querySelectorAll('.poznamky,sup.fn').forEach(x => x.remove());
  out.classList.toggle('bez-orig-tisk', !oba);
  document.body.classList.add('tiskne');
  const bylo = document.body.classList.contains('bez-orig');
  document.body.classList.toggle('bez-orig', !oba);
  const konec = () => { document.body.classList.remove('tiskne'); document.body.classList.toggle('bez-orig', bylo); out.innerHTML = ''; window.removeEventListener('afterprint', konec); };
  window.addEventListener('afterprint', konec);
  setTimeout(() => window.print(), 50);
}

V.oEdici = () => `<h1>O edici</h1>
  <p>${esc(M.autor)}: <i>${esc(M.nazev_orig)}</i>, ${esc(M.vydani)} (${esc(M.katalog || M.vd16 || '')}).</p>
  <p>${esc(M.zdroj_textu || '')} ${esc(text('pravopis_poznamka'))}
  Český překlad se drží odstavců tisku, aby bylo možné oba texty číst vedle sebe. Odborné termíny se při prvním výskytu na stránce uvádějí v závorce v podobě z tisku <span class="term">[takto]</span> a vedou do věcného rejstříku;
  doplňky překladatele jsou v [hranatých závorkách].</p>
  <p>${M.strankovani === 'strany' ? `Strany jsou označeny podle stránkování tisku (str. 1, 2, …)${M.strankovani_poznamka ? '; ' + esc(M.strankovani_poznamka) : ''}.` : 'Strany jsou označeny podle foliace tisku: <b>r</b> (recto) = líc listu, pravá strana dvojstrany; <b>v</b> (verso) = rub, levá strana.'} „Sken č.“ odkazuje na pořadí snímku v digitalizaci ${esc(M.sken.kratce || M.sken.instituce)}.</p>
  <p class="m">Licence skenů: ${esc(M.sken.licence || '')}.</p>
  <p>${text('preklad_o_edici') ? esc(text('preklad_o_edici')) + ' ' : ''}${LZE_HLASIT ? 'Opravy a připomínky posílejte přes odkaz „nahlásit chybu“ u příslušné strany. ' : ''}Více na stránce <a href="../o-projektu.html">O projektu</a>.</p>
  <p class="m">Ovládání: ← → předchozí/další kapitola nebo strana · T obsah knihy · O skrýt/zobrazit originál · / hledat.</p>`;
V.nenalezeno = () => '<h1>Nenalezeno</h1><p><a href="#/">Zpět na obsah</a></p>';

// ---------- směrování
let aktOddilId = null, routeSeq = 0;
function chybejiciCastiProCestu(c, dotaz) {
  if (!E.casti) return [];
  switch (c[0]) {
    case 'kap': { const s = oddil[c[1]]; return s ? chybiCasti(castiProRozsah(E.casti, s.od, s.do)) : []; }
    case 'strana': { const p = strana[c[1]]; return p && p.do > p.od ? chybiCasti(castiProRozsah(E.casti, p.od, p.do)) : []; }
    case 'heslo': { const h = heslo[c[1]]; return h ? chybiCasti(castiProBloky(h.v.map(x => x[0]))) : []; }
    case 'hledat': { const q = (new URLSearchParams(dotaz || '').get('q') || '').trim(); return q.length >= 2 ? chybiCasti(E.casti) : []; }
    case 'vse': return chybiCasti(E.casti);
    default: return [];
  }
}
function vykresliPohled(c, dotaz) {
  let html, menu = '';
  aktOddilId = null;
  switch (c[0]) {
    case '': html = V.obsah(); menu = 'obsah'; break;
    case 'kap': html = V.kap(c[1], c[2]); if (oddil[c[1]]) aktOddilId = c[1]; break;
    case 'vse': html = V.vse(); break;
    case 'strana': {
      html = V.strana(c[1]); menu = 'strany';
      const p = strana[c[1]];
      if (p) {
        const s = ODD.filter(x => x.od <= Math.max(p.od, 0) && x.do > p.od).pop() || ODD.filter(x => x.od <= p.od).pop();
        if (s) aktOddilId = s.id;
      }
      break;
    }
    case 'strany': html = V.strany(); menu = 'strany'; break;
    case 'rejstrik': html = V.rejstrik(); menu = 'rejstrik'; break;
    case 'heslo': html = V.heslo(c[1]); menu = 'rejstrik'; break;
    case 'hledat': {
      const sp = new URLSearchParams(dotaz || '');
      html = V.hledat(sp.get('q'), sp.get('j') || 'vse');
      break;
    }
    case 'tisk': html = V.tisk(c[1]); menu = 'tisk'; break;
    case 'o-edici': html = V.oEdici(); break;
    default: html = V.nenalezeno();
  }
  OBSAH.innerHTML = html;
  document.querySelectorAll('.menu-kniha a').forEach(a => a.classList.toggle('on', a.dataset.m === menu));
  const nadp = OBSAH.querySelector('h1');
  let titulek = '';
  if (nadp) {
    const klon = nadp.cloneNode(true);
    klon.querySelectorAll('.de').forEach(x => x.remove());
    titulek = klon.textContent.trim();
  }
  document.title = (titulek ? titulek + ' – ' : '') + M.nazev;
  if (!(c[0] === 'kap' && c[2])) window.scrollTo(0, 0);
  napojRozbalVse($('#toc-vse'), $('#toc-hlavni'));
  const prepSken = $('#prepinac-sken');
  if (prepSken) prepSken.onclick = () => nastavSken(document.body.classList.contains('bez-sken'));
  const f = $('#filtr');
  if (f) f.addEventListener('input', () => {
    const q = bezDiakritiky(f.value);
    OBSAH.querySelectorAll('.hesla a').forEach(a => { a.hidden = Boolean(q && !a.dataset.f.includes(q)); });
    OBSAH.querySelectorAll('.kat').forEach(kat => { kat.hidden = ![...kat.querySelectorAll('.hesla a')].some(a => !a.hidden); });
  });
}
function route() {
  const rid = ++routeSeq;
  zavriBublinu();
  zavriObsahDrawer(false);
  const {c, dotaz} = rozeberHash(location.hash);
  const chybi = chybejiciCastiProCestu(c, dotaz);
  if (!chybi.length) { vykresliPohled(c, dotaz); return; }
  OBSAH.innerHTML = '<p class="prazdne">Načítám text…</p>';
  Promise.all(chybi.map(nactiCastObj)).then(() => {
    if (rid === routeSeq) vykresliPohled(c, dotaz);
  }, () => {
    if (rid === routeSeq) OBSAH.innerHTML = '<h1>Chyba načítání</h1><p class="prazdne">Nepodařilo se načíst část textu knihy.</p>';
  });
}
function cil(id) {
  const el = document.getElementById(id);
  if (!el) return;
  el.scrollIntoView({block: 'start'});
  el.classList.add('cil');
}

// ---------- vysouvací obsah knihy (drawer)
const DRAWER = $('#obsah-drawer'), CLONA = $('#obsah-clona'), PREP_OBSAH = $('#prepinac-obsah');
function otevriObsahDrawer() {
  if (!DRAWER) return;
  const maVetve = ODD.some(s => s.deti.length);
  DRAWER.innerHTML = `<div class="drawer-hlava"><b>Obsah knihy</b><div class="drawer-akce">${maVetve ? '<button type="button" class="tl" id="drawer-vse" aria-pressed="false">Rozbalit vše</button>' : ''}<button type="button" class="tl ikona" id="drawer-zavrit" aria-label="Zavřít obsah">×</button></div></div><div class="drawer-telo" id="drawer-toc">${vykresliStromObsahu(aktOddilId)}</div>`;
  napojRozbalVse($('#drawer-vse'), $('#drawer-toc'));
  $('#drawer-zavrit').onclick = () => zavriObsahDrawer(true);
  DRAWER.hidden = false;
  if (CLONA) CLONA.hidden = false;
  document.body.classList.add('drawer-otevren');
  if (PREP_OBSAH) PREP_OBSAH.setAttribute('aria-expanded', 'true');
  const akt = DRAWER.querySelector('.pol.aktivni');
  if (akt) { akt.scrollIntoView({block: 'center'}); akt.focus(); }
  else $('#drawer-zavrit').focus();
}
function zavriObsahDrawer(vratFokus) {
  if (!DRAWER || DRAWER.hidden) return;
  DRAWER.hidden = true;
  if (CLONA) CLONA.hidden = true;
  document.body.classList.remove('drawer-otevren');
  if (PREP_OBSAH) {
    PREP_OBSAH.setAttribute('aria-expanded', 'false');
    if (vratFokus) PREP_OBSAH.focus();
  }
}
if (PREP_OBSAH) PREP_OBSAH.onclick = () => DRAWER.hidden ? otevriObsahDrawer() : zavriObsahDrawer(true);
if (CLONA) CLONA.onclick = () => zavriObsahDrawer(true);

// ---------- bublina: poznámky, glosář a náhledy stran (myš, klávesnice i dotyk)
const BUB = $('#bublina');
const jeDotyk = () => window.matchMedia && window.matchMedia('(hover: none), (pointer: coarse)').matches;
let bubKotva = null, bubZamek = false, bubCasovac = null;
function zrusZavreniBubliny() { if (bubCasovac) { clearTimeout(bubCasovac); bubCasovac = null; } }
function zavriBublinu() {
  zrusZavreniBubliny();
  if (bubKotva) { bubKotva.removeAttribute('aria-describedby'); bubKotva = null; }
  bubZamek = false;
  BUB.hidden = true;
}
function naplanujZavreniBubliny() {
  if (bubZamek) return;
  zrusZavreniBubliny();
  bubCasovac = setTimeout(zavriBublinu, 180);
}
function obsahBubliny(el) {
  if (el.matches('a.term[data-h]')) {
    const h = heslo[el.dataset.h];
    if (!h) return '';
    return `<div class="bub-hlava"><b>${esc(h.cs)}</b><button type="button" class="bub-zavrit" aria-label="Zavřít">×</button></div>` +
      `<div>${esc(h.pozn || h.de.join(', '))}</div>` +
      `<div class="bub-pata"><a class="bub-akce" href="#/heslo/${h.id}">Výskyty v rejstříku (${h.v.length}) →</a></div>`;
  }
  if (el.matches('a[data-fn]')) {
    const [pid, n] = el.dataset.fn.split(':');
    return `<div class="bub-hlava"><b>Poznámka ${esc(n)}</b><button type="button" class="bub-zavrit" aria-label="Zavřít">×</button></div>` +
      `<div>${inline((strana[pid] && strana[pid].pozn && strana[pid].pozn[n]) || '', null)}</div>` +
      `<div class="bub-pata"><a class="bub-akce" href="#fn-${esc(pid)}-${esc(n)}" data-fn-skok="${esc(pid)}:${esc(n)}">Přejít k poznámce ↓</a></div>`;
  }
  if (el.matches('a[data-str]')) {
    const p = strana[el.dataset.str];
    if (!p) return '';
    const blokyStr = BL.slice(p.od, p.do).filter(Boolean);
    const img = blokyStr.find(b => b.img);
    const nadpis = blokyStr.find(b => b.t === 'nadpis' && b.cs);
    if (E.casti && p.do > p.od && chybiCasti(castiProRozsah(E.casti, p.od, p.do)).length) {
      nactiCasti(p.od, p.do).then(() => { if (bubKotva === el && !BUB.hidden) ukazBublinu(el, bubZamek); });
    }
    return `<div class="bub-hlava"><b>${esc(folioDlouze(p))}${nadpis ? ' · ' + esc(plain(nadpis.cs)) : ''}</b><button type="button" class="bub-zavrit" aria-label="Zavřít">×</button></div>` +
      `${img ? `<img class="nahled" src="obrazky/${esc(img.img)}" alt="">` : ''}` +
      `<div class="bub-pata"><a class="bub-akce" href="#/strana/${p.id}">Otevřít stranu →</a></div>`;
  }
  return '';
}
function ukazBublinu(el, zamknout = false) {
  const html = obsahBubliny(el);
  if (!html) return;
  zrusZavreniBubliny();
  if (bubKotva && bubKotva !== el) bubKotva.removeAttribute('aria-describedby');
  bubKotva = el;
  bubZamek = zamknout;
  el.setAttribute('aria-describedby', 'bublina');
  BUB.innerHTML = html;
  BUB.style.maxWidth = Math.min(360, window.innerWidth - 16) + 'px';
  BUB.hidden = false;
  const poz = vypoctiPoziciBubliny(
    el.getBoundingClientRect(),
    {w: BUB.offsetWidth, h: BUB.offsetHeight},
    {w: window.innerWidth, h: window.innerHeight},
    {x: window.scrollX, y: window.scrollY}
  );
  BUB.style.left = poz.left + 'px';
  BUB.style.top = poz.top + 'px';
  BUB.classList.toggle('nahore', poz.nahore);
}
const BUB_SEL = 'a.term[data-h], a[data-fn], a[data-str]';
document.addEventListener('mouseover', e => {
  if (jeDotyk()) return;
  if (e.target.closest('#bublina')) { zrusZavreniBubliny(); return; }
  const el = e.target.closest(BUB_SEL);
  if (el && !bubZamek) ukazBublinu(el, false);
});
document.addEventListener('mouseout', e => {
  if (jeDotyk() || bubZamek) return;
  const ze = e.target.closest(BUB_SEL + ', #bublina');
  const do_ = e.relatedTarget && e.relatedTarget.closest && e.relatedTarget.closest(BUB_SEL + ', #bublina');
  if (ze && !do_) naplanujZavreniBubliny();
});
document.addEventListener('focusin', e => {
  const el = e.target.closest(BUB_SEL);
  if (el) ukazBublinu(el, false);
});
document.addEventListener('focusout', e => {
  if (bubZamek) return;
  const do_ = e.relatedTarget && e.relatedTarget.closest && e.relatedTarget.closest(BUB_SEL + ', #bublina');
  if (!do_ && e.target.closest(BUB_SEL + ', #bublina')) naplanujZavreniBubliny();
});
document.addEventListener('click', e => {
  if (e.target.closest('.bub-zavrit')) { zavriBublinu(); return; }
  const skok = e.target.closest('a[data-fn-skok]');
  if (skok) { e.preventDefault(); const [pid, n] = skok.dataset.fnSkok.split(':'); zavriBublinu(); cil(`fn-${pid}-${n}`); return; }
  const el = e.target.closest(BUB_SEL);
  if (el) {
    if (jeDotyk() && (bubKotva !== el || BUB.hidden)) {
      e.preventDefault();
      ukazBublinu(el, true);
      return;
    }
    if (el.matches('a[data-fn]')) { e.preventDefault(); const [pid, n] = el.dataset.fn.split(':'); zavriBublinu(); cil(`fn-${pid}-${n}`); return; }
    zavriBublinu();
    return;
  }
  if (!BUB.hidden && !e.target.closest('#bublina')) zavriBublinu();
});

// ---------- okno „nahlásit chybu“ (Google Formuláře; bez nastavení v projekt.yaml zůstává e-mail)
const FORM = P.formular;
let HLASENI = null, hlasStrana = null;
function oknoHlaseni() {
  if (HLASENI) return HLASENI;
  const d = document.createElement('dialog');
  d.className = 'hlaseni';
  d.setAttribute('aria-labelledby', 'hlaseni-nadpis');
  d.innerHTML = `<form method="dialog" novalidate>
    <h2 id="hlaseni-nadpis">Nahlásit chybu</h2>
    <p class="m">Oprava překladu, přepisu originálu nebo termínu. Stačí vyplnit, co víte.</p>
    <label>Strana<input name="strana" autocomplete="off"></label>
    <label>Sporný termín<input name="sporny" autocomplete="off" placeholder="slovo nebo citace z překladu či originálu"></label>
    <label>Navrhovaný termín<input name="navrh" autocomplete="off" placeholder="jak by to mělo znít"></label>
    <label>Vysvětlení<textarea name="vysvetleni" rows="4" placeholder="proč, případně zdroj"></textarea></label>
    <label>E-mail <span class="m">(nepovinný – jen pokud chcete odpověď)</span><input name="email" type="email" autocomplete="email"></label>
    <p class="hlaseni-stav" role="status" aria-live="polite"></p>
    ${FORM.poznamka ? `<p class="m hlaseni-gdpr">${esc(FORM.poznamka)}</p>` : ''}
    <div class="tlacitka"><button type="button" class="tl" data-zavrit>Zavřít</button><button type="submit" class="tl hlavni">Odeslat</button></div>
  </form>`;
  document.body.appendChild(d);
  const f = d.querySelector('form'), stav = d.querySelector('.hlaseni-stav'), odeslat = f.querySelector('[type=submit]');
  d.querySelector('[data-zavrit]').onclick = () => d.close();
  f.addEventListener('submit', async e => {
    e.preventDefault();
    if (odeslat.dataset.hotovo) { d.close(); return; }
    const v = Object.fromEntries(['strana', 'sporny', 'navrh', 'vysvetleni', 'email'].map(k => [k, f.elements[k].value.trim()]));
    stav.className = 'hlaseni-stav';
    if (!v.sporny && !v.navrh && !v.vysvetleni) { stav.textContent = 'Vyplňte prosím aspoň sporný termín, návrh nebo vysvětlení.'; stav.classList.add('chyba'); f.elements.sporny.focus(); return; }
    if (v.email && !f.elements.email.checkValidity()) { stav.textContent = 'E-mail nemá platný tvar.'; stav.classList.add('chyba'); f.elements.email.focus(); return; }
    const data = new URLSearchParams();
    const pole = FORM.pole || {};
    const hodnoty = {...v, kniha: `${M.nazev} (${M.id}) · web ${(E.projekt || {}).verze || ''}`, odkaz: odkazStrany(hlasStrana)};
    for (const [k, entry] of Object.entries(pole)) if (hodnoty[k]) data.append(entry, hodnoty[k]);
    odeslat.disabled = true; stav.textContent = 'Odesílám…';
    try {
      // Google Formuláře nepovolují čtení odpovědi (CORS) – úspěch = požadavek odešel; výpadek sítě vyvolá chybu
      await fetch(FORM.odeslat, {method: 'POST', mode: 'no-cors', body: data});
      stav.textContent = 'Děkujeme, hlášení bylo odesláno.'; stav.classList.add('ok');
      f.querySelectorAll('input,textarea').forEach(x => x.disabled = true);
      odeslat.textContent = 'Hotovo'; odeslat.dataset.hotovo = '1';
    } catch (err) {
      stav.innerHTML = `Odeslání se nepovedlo (jste offline?). Můžete hlášení <a href="${esc(hlasit(hlasStrana, v))}">poslat e-mailem</a>.`;
      stav.classList.add('chyba');
    } finally { odeslat.disabled = false; }
  });
  return (HLASENI = d);
}
function otevriHlaseni(pid) {
  const d = oknoHlaseni(), f = d.querySelector('form'), odeslat = f.querySelector('[type=submit]');
  const nova = pid && strana[pid] ? strana[pid] : null;
  if (odeslat.dataset.hotovo || nova !== hlasStrana) {  // jiná strana nebo už odesláno: nové hlášení (jinak zůstane rozepsané)
    f.reset(); f.querySelectorAll('input,textarea').forEach(x => x.disabled = false);
    delete odeslat.dataset.hotovo; odeslat.textContent = 'Odeslat';
    d.querySelector('.hlaseni-stav').textContent = ''; d.querySelector('.hlaseni-stav').className = 'hlaseni-stav';
  }
  hlasStrana = nova;
  if (!f.elements.strana.value) f.elements.strana.value = hlasStrana ? folioDlouze(hlasStrana) : '';
  BUB.hidden = true;
  d.showModal();
  (hlasStrana ? f.elements.sporny : f.elements.strana).focus();
}
if (FORM) document.addEventListener('click', e => {
  const a = e.target.closest('a[data-hlasit]');
  if (!a || e.ctrlKey || e.metaKey || e.shiftKey) return;
  e.preventDefault();
  const pid = a.dataset.hlasit || (location.hash.match(/^#\/strana\/([^/?]+)/) || [])[1];
  otevriHlaseni(pid);
});

// ---------- přepínače a klávesy
const prepOrig = $('#prepinac-orig');
function nastavOrig(v) { document.body.classList.toggle('bez-orig', !v); prepOrig.setAttribute('aria-pressed', v); prepOrig.textContent = v ? 'Originál' : 'Jen překlad'; uloz('orig', v); }
prepOrig.onclick = () => nastavOrig(document.body.classList.contains('bez-orig'));
nastavOrig(nacti('orig', true));

function nastavSken(v) {
  document.body.classList.toggle('bez-sken', !v);
  const b = $('#prepinac-sken');
  if (b) { b.setAttribute('aria-pressed', String(v)); b.textContent = v ? 'Skrýt sken' : 'Zobrazit sken'; }
  uloz('sken', v);
}
nastavSken(nacti('sken', true));

const prepLista = $('#prepinac-lista'), knihaLista = document.querySelector('.kniha-lista');
if (prepLista && knihaLista) {
  prepLista.onclick = () => {
    const otev = knihaLista.classList.toggle('rozbalena');
    prepLista.setAttribute('aria-expanded', String(otev));
    if (otev) $('#q').focus();
  };
}
// motiv (světlý/tmavý) obsluhuje společný assets/tema.js
document.addEventListener('keydown', e => {
  if (e.key === 'Escape') {
    if (DRAWER && !DRAWER.hidden) { zavriObsahDrawer(true); return; }
    if (!BUB.hidden) { zavriBublinu(); return; }
  }
  if (e.target.closest('input,select,textarea') || e.ctrlKey || e.metaKey || e.altKey || HLASENI?.open) return;
  if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') {
    const a = OBSAH.querySelector(`.nav-ctecka a[data-klav="${e.key === 'ArrowRight' ? 'dalsi' : 'predchozi'}"]`);
    if (a) { e.preventDefault(); location.hash = a.getAttribute('href'); }
  } else if (e.key === 'o' || e.key === 'O') { prepOrig.click(); }
  else if (e.key === 't' || e.key === 'T') { e.preventDefault(); DRAWER.hidden ? otevriObsahDrawer() : zavriObsahDrawer(true); }
  else if (e.key === '/') {
    e.preventDefault();
    if (knihaLista && prepLista && getComputedStyle(prepLista).display !== 'none' && !knihaLista.classList.contains('rozbalena')) {
      knihaLista.classList.add('rozbalena');
      prepLista.setAttribute('aria-expanded', 'true');
    }
    $('#q').focus();
  }
});
const q = $('#q');
let qt;
function prejdiNaHledani(text, nahradit) {
  const cilHash = '#/hledat?q=' + encodeURIComponent(text);
  if (nahradit && location.hash.startsWith('#/hledat')) {
    try { history.replaceState(null, '', cilHash); route(); return; } catch (e) {}
  }
  location.hash = cilHash;
}
q.addEventListener('input', () => { clearTimeout(qt); qt = setTimeout(() => { const v = q.value.trim(); if (v.length >= 2) prejdiNaHledani(v, true); }, 350); });
q.addEventListener('keydown', e => { if (e.key === 'Enter') { clearTimeout(qt); prejdiNaHledani(q.value.trim(), false); } });
window.addEventListener('hashchange', route);
route();
})();
