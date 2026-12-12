// Renderuje sceny.html klatka po klatce do MP4 (bez dźwięku).
// Użycie: node render.js <sceny.html> <wyjście.mp4> [--fps 30] [--workers 4] [--od 0] [--do 9999] [--skala 1]
// Wymaga Playwright (Chromium) i ffmpeg.
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');
const fs = require('fs');
const os = require('os');

const args = process.argv.slice(2);
const opt = (name, def) => { const i = args.indexOf('--' + name); return i >= 0 ? args[i + 1] : def; };
const html = path.resolve(args[0]);
const out = path.resolve(args[1]);
const fps = +opt('fps', 30);
const workers = +opt('workers', Math.max(1, Math.min(4, os.cpus().length)));
const scale = +opt('skala', 1);

function ffmpeg(outFile) {
  const p = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-',
    ...(scale !== 1 ? ['-vf', `scale=${Math.round(1920 * scale)}:-2`] : []),
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', String(fps), outFile], { stdio: ['pipe', 'inherit', 'inherit'] });
  const done = new Promise((res, rej) => p.on('close', c => c === 0 ? res() : rej(new Error('ffmpeg ' + c))));
  return { p, done };
}

async function worker(browser, idx, f0, f1, segFile) {
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  await page.goto('file://' + html);
  await page.evaluate(() => document.fonts.ready);
  const ff = ffmpeg(segFile);
  const t0 = Date.now();
  for (let f = f0; f < f1; f++) {
    await page.evaluate(t => window.seek(t), f / fps);
    const buf = await page.screenshot({ type: 'jpeg', quality: 94, clip: { x: 0, y: 0, width: 1920, height: 1080 } });
    if (!ff.p.stdin.write(buf)) await new Promise(r => ff.p.stdin.once('drain', r));
    if (idx === 0 && (f - f0) % (fps * 10) === 0) {
      const done = (f - f0) / (f1 - f0);
      process.stdout.write(`  ${Math.round(done * 100)}% (${((Date.now() - t0) / 1000).toFixed(0)} s)\n`);
    }
  }
  ff.p.stdin.end();
  await ff.done;
  await page.close();
}

(async () => {
  const browser = await chromium.launch();
  const probe = await browser.newPage();
  await probe.goto('file://' + html);
  const total = await probe.evaluate(() => window.TIMING.total);
  await probe.close();
  const from = Math.round(+opt('od', 0) * fps);
  const to = Math.round(Math.min(+opt('do', total), total) * fps);
  const n = to - from;
  console.log(`Render: ${(n / fps).toFixed(1)} s, ${n} klatek, ${fps} fps, ${workers} wątki`);
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'film-'));
  const segs = [];
  const jobs = [];
  for (let w = 0; w < workers; w++) {
    const a = from + Math.floor(n * w / workers), b = from + Math.floor(n * (w + 1) / workers);
    if (b <= a) continue;
    const seg = path.join(tmp, `seg${w}.mp4`);
    segs.push(seg);
    jobs.push(worker(browser, w, a, b, seg));
  }
  await Promise.all(jobs);
  await browser.close();
  const list = path.join(tmp, 'list.txt');
  fs.writeFileSync(list, segs.map(s => `file '${s}'`).join('\n'));
  await new Promise((res, rej) => spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', list, '-c', 'copy', '-movflags', '+faststart', out], { stdio: 'inherit' })
    .on('close', c => c === 0 ? res() : rej(new Error('concat ' + c))));
  fs.rmSync(tmp, { recursive: true, force: true });
  console.log('Gotowe: ' + out);
})().catch(e => { console.error(e); process.exit(1); });
