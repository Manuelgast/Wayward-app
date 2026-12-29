// Covers of every book and letter at several phone sizes: nothing under the back button, nothing overlapping, the button on screen.
// 1.6: from 1.2 on every cover had its title under the back button and an empty strip at the bottom. Usage: node test/covers.js [outdir for screenshots]
// (serves app/www on :8800)
const { chromium } = require('/opt/node22/lib/node_modules/playwright'); const { spawn } = require('child_process'); const fs = require('fs');
const DIR = require('path').join(__dirname, '..', 'app', 'www'), OUT = process.argv[2], SHOTS = !!OUT; if (OUT) fs.mkdirSync(OUT, { recursive: true });
const srv = spawn('python3', ['-m', 'http.server', '8800', '--bind', '127.0.0.1'], { cwd: DIR, stdio: 'ignore' });
let bad = 0, n = 0;
(async () => {
  await new Promise(r => setTimeout(r, 700)); const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
  for (const [w, h] of [[360, 640], [360, 780], [390, 844], [412, 915]]) for (const lang of ['en', 'nl']) {
    const ctx = await b.newContext({ viewport: { width: w, height: h }, isMobile: true, hasTouch: true });
    await ctx.addInitScript(l => { window.Capacitor = { isNativePlatform: () => true, getPlatform: () => 'android', Plugins: {}, addListener: () => ({ remove() {} }), nativePromise: () => Promise.resolve({}) };
      const d = new Date(); localStorage.setItem('wayward.prefs.v1', JSON.stringify({ lang: l, speed: 'fast', introDay: d.getFullYear() + '-' + (d.getMonth() + 1) + '-' + d.getDate() })); }, lang);
    const p = await ctx.newPage(); await p.goto('http://127.0.0.1:8800/index.html'); await p.waitForTimeout(2500);
    const ids = await p.evaluate(() => (window.WAYWARD_BOOKS || []).map(b => b.id).concat((window.WAYWARD_SEALS || []).map(s => s.id)));
    for (const id of ids) {
      await p.evaluate(x => window.__wayward.switchBook(x).then(() => window.__wayward.show('cover')), id); await p.waitForTimeout(700);
      for (const stamp of [false, true]) {
        if (stamp) { await p.evaluate(() => { const s = window.__wayward.st(); s.firstPrint = '2027-01-08'; window.__wayward.show('library'); window.__wayward.show('cover'); }); await p.waitForTimeout(450); }
        const r = await p.evaluate(() => {
          const q = s => { const e = document.querySelector(s); if (!e || e.hidden || !e.offsetParent) return null; const b = e.getBoundingClientRect(); return { l: b.left, t: b.top, r: b.right, b: b.bottom }; };
          const body = document.querySelector('.cover-body'), back = q('#cover .topbar .icon-btn'), k = q('#coverKicker'), t = q('#coverTitle'), tag = q('#coverTag'), ex = q('#coverExlib'), go = q('#coverGo'), st = q('#coverStamp');
          const kr = document.createRange(); kr.selectNodeContents(document.querySelector('#coverKicker')); const kb = kr.getBoundingClientRect();
          const hit = (a, b) => a && b && a.l < b.r - 1 && b.l < a.r - 1 && a.t < b.b - 1 && b.t < a.b - 1;
          return { back, k: { l: kb.left, t: kb.top, r: kb.right, b: kb.bottom }, t, tag, ex, go, st, under: hit(back, { l: kb.left, t: kb.top, r: kb.right, b: kb.bottom }) || hit(back, t), tagex: hit(tag, ex), goOn: !!go && go.b <= innerHeight + 1, scroll: body.scrollHeight - body.clientHeight, top: Math.round(k.t), gap: Math.round(innerHeight - body.getBoundingClientRect().bottom) };
        });
        n++; const wrong = r.under || r.tagex || r.gap > 2 || (!r.goOn && r.scroll <= 0);
        if (wrong) { bad++; if (bad < 14) console.log('BAD', w + 'x' + h, lang, id, stamp ? 'stamp' : '', JSON.stringify({ under: r.under, tagex: r.tagex, goOn: r.goOn, scroll: r.scroll, top: r.top, gap: r.gap })); }
        if (SHOTS && (stamp || id === 'seal-09' || id === 'seal-04') && (w === 390 || w === 360 && h === 640)) await p.screenshot({ path: `${OUT}/${w}-${lang}-${id}${stamp ? '-st' : ''}.jpg`, type: 'jpeg', quality: 70 });
        if (id.indexOf('seal') === 0) break;
      }
    }
    await ctx.close();
  }
  await b.close(); srv.kill(); console.log(bad ? 'FAIL ' + bad + ' of ' + n : 'PASS ' + n + ' covers'); process.exit(bad ? 1 : 0);
})();
