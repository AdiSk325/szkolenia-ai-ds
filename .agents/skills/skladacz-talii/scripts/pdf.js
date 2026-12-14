// PDF z talii zbudowanej przez skladaj.py. Użycie: node pdf.js <prezentacja.html> <wynik.pdf>
const {chromium} = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({viewport: {width: 1920, height: 1080}});
  await p.goto('file://' + path.resolve(process.argv[2]), {waitUntil: 'networkidle'});
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({path: process.argv[3], width: '1920px', height: '1080px', printBackground: true});
  await b.close(); console.log('PDF → ' + process.argv[3]);
})();
