// 1.6: a book the store does not know (product not made or not approved yet) shows no buy button anywhere; every other
// way to open it stays. When the store gives no answer (offline) nothing changes. Usage: node test/not-for-sale.js [book id] [sku]
// (serves app/www on :8779)
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const { spawn } = require('child_process');
const path = require('path');
const BOOK = process.argv[2] || 'town-on-rollers', SKU = process.argv[3] || 'book_rollers';
const srv = spawn('python3', ['-m', 'http.server', '8779', '--bind', '127.0.0.1'], { cwd: path.join(__dirname, '..', 'app', 'www'), stdio: 'ignore' });
let fails = 0; const ok = (n, c, x) => { console.log((c ? 'PASS ' : 'FAIL ') + n + (x ? ' — ' + x : '')); if (!c) fails++; };
(async () => {
  await new Promise(r => setTimeout(r, 800));
  const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
  for (const mode of ['missing', 'complete', 'offline']) {
    const ctx = await b.newContext({ viewport: { width: 412, height: 860 }, isMobile: true, hasTouch: true });
    const p = await ctx.newPage(), errs = []; p.on('pageerror', e => errs.push(e.message));
    await p.addInitScript(([mode, sku]) => {
      window.Capacitor = { isNativePlatform: () => true, getPlatform: () => 'android', Plugins: {}, addListener: () => ({ remove() {} }),
        nativePromise: (pl, m, o) => {
          if (m === 'isBillingSupported') return Promise.resolve({ isBillingSupported: mode !== 'offline' });
          if (m === 'getProducts') return Promise.resolve({ products: o.productIdentifiers.filter(id => mode === 'complete' || id.indexOf(sku) !== 0).map(id => ({ identifier: id, priceString: '€ 1,99' })) });
          if (m === 'getPurchases') return Promise.resolve({ purchases: [] });
          return Promise.resolve({});
        } };
      localStorage.setItem('wayward.prefs.v1', JSON.stringify({ lang: 'en', introDay: '2999-1-1' }));
    }, [mode, SKU]);
    await p.goto('http://127.0.0.1:8779/index.html'); await p.waitForTimeout(3000);
    const want = mode !== 'missing';
    // the unlock sheet of the locked book
    const unlock = await p.evaluate(id => { window.WaywardShop.unlock(id); const g = document.getElementById('shopGate'); const r = g ? [...g.querySelectorAll('[data-g]')].map(e => e.getAttribute('data-g')) : null; const l = g && g.querySelector('[data-g="later"]'); if (l) l.click(); return r; }, BOOK);
    ok(`[${mode}] unlock sheet ${want ? 'offers' : 'does not offer'} the purchase`, !!unlock && unlock.includes('buy') === want && unlock.includes('uad') && unlock.includes('pass'), JSON.stringify(unlock));
    // the shop, with this book unlocked
    const shop = await p.evaluate(id => { window.WaywardShop._ent().unlocked[id] = 'ads'; window.WaywardShop.open(); return [...document.querySelectorAll('#shopBody [data-shop="buy"]')].map(e => e.getAttribute('data-id')); }, BOOK);
    ok(`[${mode}] shop ${want ? 'has' : 'has no'} buy button for ${SKU}`, shop.some(s => s.indexOf(SKU) === 0) === want && shop.includes('book_mountain') && shop.includes('pass_lifetime'), shop.join(' '));
    const row = await p.evaluate(() => { const s = document.querySelector('#shopSheet'); return { w: s.scrollWidth <= s.clientWidth + 1 }; });
    ok(`[${mode}] the shop still fits the screen`, row.w);
    await p.evaluate(() => document.querySelector('#shopSheet [data-shop="close"]').click());
    // the gate when today's pages are used up, inside this book
    await p.evaluate(() => window.__wayward.show('library')); await p.waitForTimeout(500);
    await p.click(`.shelf .book[data-bookid="${BOOK}"]`); await p.waitForTimeout(1500);
    const gate = await p.evaluate(() => {
      const W = window.__wayward, S = W.book() && W.book(), e = window.WaywardShop._ent(); e.free = { endings: 0, pages: 0 }; e.ad = { endings: 0, pages: 0 }; e.bonus = 0;
      try { window.WaywardShop.page(2, () => {}); } catch (x) { return { err: x.message }; }
      const g = document.getElementById('shopGate'); return g ? [...g.querySelectorAll('[data-g]')].map(x => x.getAttribute('data-g')) : { none: true, book: S && S.id };
    });
    ok(`[${mode}] gate ${want ? 'offers' : 'does not offer'} the purchase`, Array.isArray(gate) && gate.includes('buy') === want && gate.includes('pass') && gate.includes('later'), JSON.stringify(gate));
    ok(`[${mode}] no page errors`, !errs.length, errs.join(' | '));
    await ctx.close();
  }
  await b.close(); srv.kill();
  console.log(fails ? fails + ' FAILED' : 'ALL PASS'); process.exit(fails ? 1 : 0);
})().catch(e => { console.error(e); srv.kill(); process.exit(1); });
