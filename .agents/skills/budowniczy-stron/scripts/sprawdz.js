#!/usr/bin/env node
/* Sprawdza gotową stronę w przeglądarce i robi zrzuty.

   Użycie: node sprawdz.js strona.html [--zrzuty FOLDER]

   Kontrola: szerokości 1280 i 390 px, jasny i ciemny wygląd, rozwinięte sekcje,
   przewijanie w bok, zbyt wąskie kolumny, kotwice, pliki lokalne, powtórzone id, opisy obrazów, kontrast tekstu,
   jeden nagłówek h1 i błędy skryptu. Kod wyjścia 1 przy błędach. Wymaga Playwright. */
const fs = require('fs'), path = require('path');
const arg = process.argv.slice(2);
if (!arg.length || arg.includes('--help')) {
  console.log(fs.readFileSync(__filename, 'utf8').match(/\/\*([\s\S]*?)\*\//)[1]);
  process.exit(arg.length ? 0 : 1);
}
const plik = path.resolve(arg[0]), i = arg.indexOf('--zrzuty');
const zrzuty = i > 0 ? path.resolve(arg[i + 1]) : null;
if (!fs.existsSync(plik)) { console.error('BŁĄD: nie ma pliku ' + plik); process.exit(1); }
const { chromium } = require('playwright');

const badanie = () => {
  const b = [], ids = [...document.querySelectorAll('[id]')].map(e => e.id);
  const bok = document.documentElement.scrollWidth - innerWidth;
  if (bok > 0) b.push(`strona przewija się w bok o ${bok} px`);
  for (const id of new Set(ids.filter((x, n) => ids.indexOf(x) !== n))) b.push(`powtórzone id: ${id}`);
  for (const a of document.querySelectorAll('a[href^="#"]'))
    if (!document.getElementById(decodeURIComponent(a.hash.slice(1)))) b.push(`martwa kotwica: ${a.hash}`);
  for (const o of document.images) if (!o.hasAttribute('alt')) b.push(`obraz bez opisu: ${o.src.split('/').pop()}`);
  if (document.querySelectorAll('h1').length !== 1) b.push('strona powinna mieć dokładnie jeden h1');
  for (const e of document.querySelectorAll('.karta,.kolumna,.glos'))
    if (e.clientWidth < 180) { b.push(`zbyt wąska kolumna: ${e.clientWidth} px`); break; }
  const rysunek = Object.assign(document.createElement('canvas'), { width: 1, height: 1 }).getContext('2d', { willReadFrequently: true });
  const rgba = k => { rysunek.clearRect(0, 0, 1, 1); rysunek.fillStyle = k; rysunek.fillRect(0, 0, 1, 1); return [...rysunek.getImageData(0, 0, 1, 1).data]; };
  const jasnosc = ([r, g, bl]) => { const f = x => (x /= 255) <= .03928 ? x / 12.92 : ((x + .055) / 1.055) ** 2.4; return .2126 * f(r) + .7152 * f(g) + .0722 * f(bl); };
  const slabe = new Set();
  for (const e of document.querySelectorAll('main *, nav *')) {
    if (![...e.childNodes].some(n => n.nodeType === 3 && n.data.trim()) || !e.getClientRects().length) continue;
    const s = getComputedStyle(e);
    let t = e, tlo = [255, 255, 255, 0];
    while (t && tlo[3] < 255) { tlo = rgba(getComputedStyle(t).backgroundColor); t = t.parentElement; }
    if (tlo[3] < 255) tlo = rgba(getComputedStyle(document.body).backgroundColor);
    const [x, y] = [jasnosc(rgba(s.color)), jasnosc(tlo)].sort((p, q) => q - p);
    const duzy = parseFloat(s.fontSize) >= 24 || (parseFloat(s.fontSize) >= 18.6 && s.fontWeight >= 700);
    if ((x + .05) / (y + .05) < (duzy ? 3 : 4.5)) slabe.add(`słaby kontrast: ${e.tagName.toLowerCase()} „${e.textContent.trim().slice(0, 30)}”`);
  }
  return [...b, ...slabe];
};

(async () => {
  const przegladarka = await chromium.launch(), bledy = new Set();
  for (const [nazwa, szer, wyglad] of [['komputer', 1280, 'light'], ['ciemny', 1280, 'dark'], ['telefon', 390, 'light']]) {
    const s = await (await przegladarka.newContext({ viewport: { width: szer, height: 900 }, colorScheme: wyglad })).newPage();
    s.on('pageerror', e => bledy.add('błąd skryptu: ' + e.message));
    await s.goto('file://' + plik);
    if (zrzuty) {
      fs.mkdirSync(zrzuty, { recursive: true });
      await s.screenshot({ path: path.join(zrzuty, `${path.basename(plik, '.html')}-${nazwa}.png`), fullPage: true });
    }
    await s.evaluate(() => document.querySelectorAll('details').forEach(d => d.open = true));
    for (const b of await s.evaluate(badanie)) bledy.add(`${nazwa}: ${b}`);
    const lokalne = await s.evaluate(() => [...document.querySelectorAll('a[href],img[src]')].map(e => e.href || e.src).filter(u => u.startsWith('file:')));
    for (const u of lokalne) {
      const cel = decodeURIComponent(new URL(u).pathname);
      if (!fs.existsSync(cel)) bledy.add('nie ma pliku: ' + path.relative(path.dirname(plik), cel));
    }
  }
  await przegladarka.close();
  for (const b of bledy) console.log('BŁĄD', b);
  console.log(`${path.basename(plik)}: błędy ${bledy.size}`);
  process.exit(bledy.size ? 1 : 0);
})();
