/* Edice Dobové krejčovství – společné jádro (čtečka knihy, Knihovna i Hledání).
   Čisté funkce bez DOM: v prohlížeči jako window.JADRO, v Node.js (testy) jako module.exports. */
(() => {
'use strict';

// malá písmena bez diakritiky (ſ → s, ß → ss, œ → oe, æ → ae) – pro hledání „bez ohledu na diakritiku“
const bezDiakritiky = s => String(s || '').toLowerCase().replace(/ſ/g,'s').replace(/ß/g,'ss').replace(/œ/g,'oe').replace(/æ/g,'ae').normalize('NFD').replace(/[̀-ͯ]/g, '');

// text bloku bez značek edice ([[id|text]], [^n], {Termín} → [Termín], *, _) – jako plain() v build.py
const plain = v => v == null ? '' : Array.isArray(v) ? v.map(plain).join(' ') : String(v).replace(/\[\[[^|\]]+\|([^\]]+)\]\]/g,'$1').replace(/\[\^\d+\]/g,'').replace(/\{([^}]*)\}\*?/g,'[$1]').replace(/[*_]/g,'');

// pozice shody nq (už bez diakritiky) v původním textu: {od, do} v indexech původního řetězce, nebo null
function najdiPozici(text, nq) {
  if (!text || !nq) return null;
  let norm = '';
  const mapOd = [], mapDo = [];
  for (let i = 0; i < text.length; ) {
    const cp = text.codePointAt(i);
    const len = cp > 0xffff ? 2 : 1;
    let konec = i + len;
    // připojit navazující kombinační diakritiku k základnímu znaku (NFD)
    while (konec < text.length && /[̀-ͯ]/.test(text[konec])) konec++;
    const n = bezDiakritiky(text.slice(i, konec));
    for (let j = 0; j < n.length; j++) {
      norm += n[j];
      mapOd.push(i);
      mapDo.push(konec);
    }
    i = konec;
  }
  const idx = norm.indexOf(nq);
  if (idx < 0) return null;
  return {od: mapOd[idx], do: mapDo[idx + nq.length - 1]};
}

// století z údaje o roku vydání („1559“, „1564/1573“, „kolem 1530“) – 16 pro 1501–1600; null bez roku
function stoleti(rok) {
  const m = String(rok == null ? '' : rok).match(/\d{3,4}/);
  return m ? Math.floor((parseInt(m[0], 10) - 1) / 100) + 1 : null;
}

const esc = s => String(s ?? '').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');

// krátký alternativní text obrázku: popis bez značek edice a bez [původních termínů], jen první věta (nejvýš
// ~MAX znaků) – celý popis je v <figcaption> hned pod obrázkem, čtečka ho tak nečte dvakrát ani se značkami
function altText(popis, max = 140) {
  const t = plain(popis).replace(/\s*\[[^\]]*\]/g, '').replace(/\s+/g, ' ').trim();
  if (!t) return 'vyobrazení';
  const veta = t.match(/^.+?[.!?](?=\s|$)/);
  if (veta && veta[0].length <= max) return veta[0];
  if (t.length <= max) return t;
  const kus = t.slice(0, max);
  return kus.slice(0, Math.max(kus.lastIndexOf(' '), max / 2)).replace(/[\s,;:–-]+$/, '') + '…';
}

// názvy stavů stran (pole `stav` ve strany/*.yaml) – jediný zdroj pro čtečku (STAVY) i dlaždice Knihovny (STAVY_KRATCE)
const STAVY = {zkontrolovano: 'zkontrolováno strojově', prelozeno: 'přeloženo (čeká na kontrolu)', castecne: 'částečně přeloženo', chybi_preklad: 'bez překladu', chybi_original: 'bez textu'};
const STAVY_KRATCE = {...STAVY, prelozeno: 'přeloženo', castecne: 'částečně'};

const JADRO = {bezDiakritiky, plain, najdiPozici, stoleti, esc, altText, STAVY, STAVY_KRATCE};
if (typeof module !== 'undefined' && module.exports && typeof document === 'undefined') module.exports = JADRO;
else window.JADRO = JADRO;
})();
