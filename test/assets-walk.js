// Store build (app/www): open every page of every book and fail on any missing file (HTTP 4xx/5xx or a failed request).
// Guards the build-time pruning of unused pictures and videos. Usage: node test/assets-walk.js  (serves app/www on :8778)
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const { spawn } = require('child_process');
const path = require('path'), fs = require('fs');
const WWW = process.env.WWW || path.join(__dirname, '..', 'app', 'www');
const srv = spawn('python3', ['-m', 'http.server', '8778', '--bind', '127.0.0.1'], { cwd: WWW, stdio: 'ignore' });
// 1.5: every released book and sealed letter (books.js without preview books, seals.js), so the weekly update is walked too
const BOOKS = (() => { const w = {}; global.window = w; require(path.join(WWW, 'books.js')); require(path.join(WWW, 'seals.js'));
  return w.WAYWARD_BOOKS.filter(b => !b.preview).map(b => [b.id, b.file + '.en.json']).concat((w.WAYWARD_SEALS || []).map(s => [s.id, s.file + '.en.json'])); })();
let fails = 0; const ok = (n, c, x) => { console.log((c ? 'PASS ' : 'FAIL ') + n + (x ? ' — ' + x : '')); if (!c) fails++; };
(async () => {
  await new Promise(r => setTimeout(r, 800));
  const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium', args: ['--autoplay-policy=no-user-gesture-required'] });
  let total = 0;
  for (const [book, file] of BOOKS) {
    const ids = Object.keys(JSON.parse(fs.readFileSync(path.join(WWW, file), 'utf8')).sections);
    const ctx = await b.newContext({ viewport: { width: 412, height: 860 }, isMobile: true, hasTouch: true });
    await ctx.addInitScript((book) => {
      window.Capacitor = { isNativePlatform: () => true, getPlatform: () => 'android', Plugins: {}, addListener: () => ({ remove() {} }),
        nativePromise: (pl, m) => Promise.resolve(m === 'isBillingSupported' ? { isBillingSupported: true } : m === 'getProducts' ? { products: [] } : m === 'getPurchases' ? { purchases: [] } : {}) };
      if (!sessionStorage.getItem('seeded')) {
        sessionStorage.setItem('seeded', '1');
        localStorage.setItem('wayward.prefs.v1', JSON.stringify({ lang: 'en', music: true, sfx: true, speed: 'fast', introDay: '2000-1-1', turns: 30, book }));
      }
    }, book);
    const p = await ctx.newPage();
    const bad = [];
    p.on('response', r => { if (r.status() >= 400) bad.push(r.status() + ' ' + r.url().replace(/^https?:\/\/[^/]+\//, '')); });
    p.on('requestfailed', r => { const u = r.url(); if (!/favicon/.test(u)) bad.push('failed ' + u.replace(/^https?:\/\/[^/]+\//, '')); });
    await p.goto('http://127.0.0.1:8778/index.html'); await p.waitForTimeout(2500);
    await p.evaluate(() => window.__wayward && window.__wayward.show && window.__wayward.show('library')); await p.waitForTimeout(600);
    for (const id of ids) {
      await p.evaluate((id) => { try { window.__wayward.goTo(isNaN(+id) ? id : +id); } catch (e) {} }, id);
      await p.waitForTimeout(350);
    }
    await p.waitForTimeout(1500);
    total += ids.length;
    ok(`${book}: ${ids.length} pages, no missing files`, bad.length === 0, bad.slice(0, 6).join(' | '));
    await ctx.close();
  }
  // 1.6: every overview with everything found and every letter opened. Cards and envelopes ask for small pictures no page
  // shows, so the walk above does not see them (until 1.5.1 an opened letter had no picture on its envelope in the app)
  const W = global.window, seed = {}, num = k => (isNaN(+k) ? k : +k);
  for (const x of W.WAYWARD_BOOKS.filter(x => !x.preview).concat(W.WAYWARD_SEALS || [])) {
    const secs = JSON.parse(fs.readFileSync(path.join(WWW, x.file + '.en.json'), 'utf8')).sections, keys = Object.keys(secs).map(num);
    seed[x.store] = { page: null, trail: [], visited: keys, found: keys.filter(k => secs[k].ending), scenes: [],
      relics: (JSON.parse(fs.readFileSync(path.join(WWW, x.relics), 'utf8')).relics || []).map(r => r.id) };
  }
  const day = '2026-11-01', opened = {}; (W.WAYWARD_SEALS || []).forEach(x => { opened[x.id] = day; });
  const ctx = await b.newContext({ viewport: { width: 412, height: 860 }, isMobile: true, hasTouch: true });
  await ctx.addInitScript(({ seed, opened }) => {
    window.Capacitor = { isNativePlatform: () => true, getPlatform: () => 'android', Plugins: {}, addListener: () => ({ remove() {} }),
      nativePromise: (pl, m) => Promise.resolve(m === 'isBillingSupported' ? { isBillingSupported: true } : m === 'getProducts' ? { products: [] } : m === 'getPurchases' ? { purchases: [] } : {}) };
    if (sessionStorage.getItem('seeded')) return; sessionStorage.setItem('seeded', '1');
    localStorage.setItem('wayward.prefs.v1', JSON.stringify({ lang: 'en', music: true, sfx: true, speed: 'fast', introDay: '2000-1-1', turns: 30, book: 'hollow-mountain' }));
    localStorage.setItem('wayward.seals.v1', JSON.stringify({ opened }));
    Object.keys(seed).forEach(k => localStorage.setItem(k, JSON.stringify(seed[k])));
  }, { seed, opened });
  const p = await ctx.newPage(), bad = [], small = new Set();
  p.on('request', r => { const m = r.url().match(/img\/([\w-]+-sm)\.webp/); if (m) small.add(m[1]); });
  p.on('response', r => { if (r.status() >= 400) bad.push(r.status() + ' ' + r.url().replace(/^https?:\/\/[^/]+\//, '')); });
  await p.goto('http://127.0.0.1:8778/index.html'); await p.waitForTimeout(2500);
  for (const scr of ['library', 'collection', 'allendings', 'allrelics', 'allpaths', 'relics', 'endings', 'map', 'profile']) {
    await p.evaluate(s => window.__wayward.show(s), scr); await p.waitForTimeout(900);
  }
  await p.evaluate(() => window.__wayward.show('library')); await p.waitForTimeout(500);
  const art = await p.$$eval('#sealRow .env-art', els => els.length), letters = (W.WAYWARD_SEALS || []).length;
  ok(`everything found: ${small.size} small pictures on 9 screens, no missing files`, bad.length === 0 && small.size > 60, [...new Set(bad)].slice(0, 8).join(' | '));
  ok(`${letters} opened letters show their picture`, art === letters && (W.WAYWARD_SEALS || []).every(x => small.has(x.coverScene + '-sm')), art + ' envelopes');
  await ctx.close();
  // 1.6: a book that is not out yet (preview: true in web-src/books.js) leaves nothing behind in the app
  const S = {}; { const keep = global.window; global.window = S; const f = path.join(__dirname, '..', 'web-src', 'books.js'); if (fs.existsSync(f)) require(f); global.window = keep; }
  const hidden = (S.WAYWARD_BOOKS || []).filter(x => x.preview), www = fs.readdirSync(WWW), html = fs.readFileSync(path.join(WWW, 'index.html'), 'utf8');
  const inApp = new Set(W.WAYWARD_BOOKS.filter(x => !x.preview).flatMap(x => x.imgs || []));
  const left = hidden.flatMap(x => www.filter(f => f.startsWith(x.file + '.') || f === x.relics || f === x.interludes).concat(html.includes('data-bookid="' + x.id + '"') ? ['shelf button ' + x.id] : [],
    (x.imgs || []).filter(i => !inApp.has(i) && fs.existsSync(path.join(WWW, 'img', i + '.webp'))).map(i => 'img/' + i + '.webp')))
    .concat(www.filter(f => /^seal\d+/.test(f) && f !== 'seals.js' && !(W.WAYWARD_SEALS || []).some(x => f.startsWith(x.file))), W.WAYWARD_BOOKS.filter(x => x.preview).map(x => 'entry ' + x.id));
  ok('books that are not out yet are not in the app (' + (hidden.map(x => x.id).join(', ') || 'none waiting') + ')', left.length === 0, left.slice(0, 8).join(' | '));
  await b.close(); srv.kill();
  console.log(fails ? fails + ' FAIL' : 'ALL PASS (' + total + ' pages)'); process.exit(fails ? 1 : 0);
})().catch(e => { console.error(e); srv.kill(); process.exit(1); });
