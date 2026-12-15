// Renderuje każdy slajd talii HTML (zbudowanej przez skladaj.py) do PNG 1920×1080
// i mierzy go: słowa, najmniejszy font, przepełnienia, nachodzące teksty, układ.
// Użycie: node render.js <prezentacja.html> <katalog_wyjścia>
const {chromium} = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const [src, out] = process.argv.slice(2);
  fs.mkdirSync(out, {recursive: true});
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 1920, height: 1080}});
  await p.goto('file://' + path.resolve(src), {waitUntil: 'networkidle'});
  await p.evaluate(() => document.fonts.ready);
  await p.addStyleTag({content: 'body{background:#000!important} section{margin:0!important}'});
  const n = await p.$$eval('section', s => s.length);
  const wyniki = [];
  for (let i = 0; i < n; i++) {
    const m = await p.evaluate((i) => {
      const secs = [...document.querySelectorAll('section')];
      secs.forEach((s, k) => s.style.display = k === i ? '' : 'none');
      const s = secs[i]; window.scrollTo(0, 0);
      const R = s.getBoundingClientRect();
      const vis = el => { const st = getComputedStyle(el); return st.display !== 'none' && st.visibility !== 'hidden' && parseFloat(st.opacity) > 0.05 && !el.closest('aside'); };
      // liście tekstowe: elementy z własnym tekstem
      const leaves = [...s.querySelectorAll('*')].filter(el => vis(el) && [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()));
      const blocks = [...new Set(leaves.map(el => el.closest('p,h1,h2,h3,li,td,th,div') || el))].filter(vis);
      const rects = blocks.map(el => { const r = el.getBoundingClientRect(); return {x: r.x - R.x, y: r.y - R.y, w: r.width, h: r.height, f: parseFloat(getComputedStyle(el).fontSize), c: el.className || el.tagName, t: el.innerText.trim().slice(0, 60)}; }).filter(r => r.w > 2 && r.h > 2);
      const media = [...s.querySelectorAll('img,video,svg,canvas')].filter(vis).map(el => { const r = el.getBoundingClientRect(); return {x: r.x - R.x, y: r.y - R.y, w: r.width, h: r.height, tlo: r.width >= 1800 && r.height >= 1000}; });
      const tekst = blocks.filter(el => !el.closest('.zrodlo,.poglad,.podpis,.autor-foto,table')).map(el => el.innerText).join(' ');
      const slowa = (tekst.match(/[\p{L}\p{N}]+/gu) || []).length;
      const fontMin = Math.min(...rects.filter(r => !/zrodlo|poglad|podpis|autor-foto|etykieta|data/.test(r.c)).map(r => r.f), 999);
      const poza = rects.filter(r => r.x < -2 || r.y < -2 || r.x + r.w > 1922 || r.y + r.h > 1082).map(r => r.t);
      const nach = [];
      for (let a = 0; a < rects.length; a++) for (let c = a + 1; c < rects.length; c++) {
        const A = rects[a], C = rects[c];
        const ix = Math.min(A.x + A.w, C.x + C.w) - Math.max(A.x, C.x), iy = Math.min(A.y + A.h, C.y + C.h) - Math.max(A.y, C.y);
        if (ix > 8 && iy > 8 && !(A.x <= C.x && A.y <= C.y && A.x + A.w >= C.x + C.w && A.y + A.h >= C.y + C.h) && !(C.x <= A.x && C.y <= A.y && C.x + C.w >= A.x + A.w && C.y + C.h >= A.y + A.h)) nach.push([A.t, C.t]);
      }
      // odcisk układu: siatka 8×6 pól: duży tekst ≥64 px (T), tekst (t), obraz (o)
      const siatka = Array.from({length: 48}, () => '.');
      const zaznacz = (r, z) => { for (let gy = 0; gy < 6; gy++) for (let gx = 0; gx < 8; gx++) { const cx = gx * 240, cy = gy * 180; const ix = Math.min(r.x + r.w, cx + 240) - Math.max(r.x, cx), iy = Math.min(r.y + r.h, cy + 180) - Math.max(r.y, cy); if (ix > 60 && iy > 45) siatka[gy * 8 + gx] = z; } };
      media.filter(m => !m.tlo).forEach(m => zaznacz(m, 'o'));
      rects.filter(r => r.f >= 30).sort((a, b) => a.f - b.f).forEach(r => zaznacz(r, r.f >= 64 ? 'T' : 't'));
      const karty = [...s.querySelectorAll('.karta,.karta-cel,.karta-ok,.karta-stop,.wezel,.kafel')].filter(vis).length;
      const pigulki = [...s.querySelectorAll('.dymek-ty')].filter(vis).length;
      return {karty, pigulki, id: s.id || ('slajd-' + (i + 1)), kadr: s.dataset.kadr || '', klasy: s.className, slowa, fontMin: fontMin === 999 ? null : fontMin, poza, nachodzi: nach.slice(0, 5), tlo: media.some(m => m.tlo), obrazy: media.filter(m => !m.tlo).length, siatka: siatka.join(''), maks: Math.max(0, ...rects.filter(r => r.f >= 30).map(r => r.f))};
    }, i);
    await p.screenshot({path: path.join(out, String(i + 1).padStart(2, '0') + '-' + m.id + '.png'), clip: {x: 0, y: 0, width: 1920, height: 1080}});
    m.nr = i + 1; wyniki.push(m);
  }
  fs.writeFileSync(path.join(out, 'uklady.json'), JSON.stringify(wyniki, null, 1));
  await b.close();
  console.log(n + ' slajdów → ' + out);
})();
