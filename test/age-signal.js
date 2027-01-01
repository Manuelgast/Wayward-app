// The age signal in app/store.js (Android): asked once per start, kept as one word on the phone, and used for one thing:
// a reader under 18 never gets personalised ads. The native side has its own tests: app/android, AgeSignalTest.java.
const fs = require('fs'), vm = require('vm');
const src = fs.readFileSync(__dirname + '/../app/store.js', 'utf8');
const cfg = JSON.parse(fs.readFileSync(__dirname + '/../app/store-config.json', 'utf8'));
let fails = 0; const ok = (name, cond, extra) => { console.log((cond ? 'PASS ' : 'FAIL ') + name + (extra ? ' — ' + extra : '')); if (!cond) fails++; };
const fast = (fn, ms) => setTimeout(fn, ms / 100); // 2 seconds after the start = 20 ms here
function start(platform, age, store = {}) {
  const calls = [], L = {};
  const cap = {
    isNativePlatform: () => true, getPlatform: () => platform,
    nativePromise: (p, m, o) => {
      calls.push([p, m, o]);
      if (p === 'AgeSignals') return typeof age === 'function' ? age() : Promise.resolve(age);
      if (m === 'requestConsentInfo') return Promise.resolve({ status: 'NOT_REQUIRED', canRequestAds: true });
      if (m === 'showRewardVideoAd') setTimeout(() => { (L.onRewardedVideoAdReward || []).forEach(f => f()); (L.onRewardedVideoAdDismissed || []).forEach(f => f()); }, 2);
      return Promise.resolve({});
    },
    addListener: (p, ev, fn) => { (L[ev] = L[ev] || []).push(fn); return { remove() {} }; }
  };
  const win = { Capacitor: cap, WAYWARD_STORE: cfg, localStorage: { getItem: k => (k in store ? store[k] : null), setItem: (k, v) => { store[k] = String(v); }, removeItem: k => { delete store[k]; } } };
  vm.runInNewContext(src, { window: win, setTimeout: fast, Promise, Object, String, Error });
  const find = m => (calls.find(c => c[1] === m) || [])[2];
  return { win, calls, store, find, asked: () => calls.filter(c => c[0] === 'AgeSignals').length };
}
const wait = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  const plain = o => o && !('npa' in o) && !('tagForUnderAgeOfConsent' in o) && !('tagForChildDirectedTreatment' in o) && !('maxAdContentRating' in o);
  let t = start('android', { status: 'none' });
  await wait(60); ok('asked by itself shortly after the start, before any ad', t.asked() === 1 && !t.find('initialize'));
  await t.win.WaywardAds.show(); await t.win.WaywardAds.show();
  ok('no such law here: nothing kept, ads as before, asked once per start', !('wayward.age.v1' in t.store) && plain(t.find('initialize')) && plain(t.find('requestConsentInfo')) && plain(t.find('prepareRewardVideoAd')) && t.asked() === 1);
  for (const [name, a, word] of [['0 to 12', { status: 'shared', lower: 0, upper: 12 }, 'child'], ['13 to 15', { status: 'shared', lower: 13, upper: 15 }, 'minor'], ['16 to 17', { status: 'shared', lower: 16, upper: 17 }, 'minor'],
    ['the law applies, no age known', { status: 'unknown' }, 'minor'], ['18 and over', { status: 'shared', lower: 18 }, '']]) {
    t = start('android', a); await t.win.WaywardAds.show();
    const i = t.find('initialize'), c = t.find('requestConsentInfo'), p = t.find('prepareRewardVideoAd');
    const good = word === '' ? plain(i) && plain(c) && plain(p)
      : word === 'child' ? i.tagForChildDirectedTreatment === true && !i.tagForUnderAgeOfConsent && i.maxAdContentRating === 'General' && c.tagForUnderAgeOfConsent === true && p.npa === true
      : i.tagForUnderAgeOfConsent === true && !i.tagForChildDirectedTreatment && i.maxAdContentRating === 'ParentalGuidance' && c.tagForUnderAgeOfConsent === true && p.npa === true;
    ok(name + ': ' + (word ? 'no personalised ads' : 'ads as before'), good && (t.store['wayward.age.v1'] || '') === word, JSON.stringify(i) + ' ' + JSON.stringify(t.store));
  }
  t = start('android', { status: 'error', error: -3 }, { 'wayward.age.v1': 'minor' }); await t.win.WaywardAds.show();
  ok('offline: what was known still holds', t.find('prepareRewardVideoAd').npa === true && t.store['wayward.age.v1'] === 'minor');
  t = start('android', { status: 'error', error: -3 }); await t.win.WaywardAds.show();
  ok('offline and nothing known: ads as before', plain(t.find('initialize')) && plain(t.find('prepareRewardVideoAd')));
  t = start('android', { status: 'shared', lower: 18 }, { 'wayward.age.v1': 'minor' }); await wait(60);
  ok('turned 18: the word is gone', !('wayward.age.v1' in t.store));
  t = start('android', () => Promise.reject(new Error('"AgeSignals" plugin is not implemented'))); await t.win.WaywardAds.show();
  ok('older build without the plugin: ads still work', plain(t.find('prepareRewardVideoAd')));
  t = start('android', () => new Promise(() => {})); const t0 = Date.now(); await t.win.WaywardAds.show();
  ok('no answer at all: the ad waits 8 seconds and goes on', Date.now() - t0 >= 70 && Date.now() - t0 < 1000, (Date.now() - t0) + ' ms (times 100)');
  t = start('ios', { status: 'shared', lower: 0, upper: 12 }); await wait(60); await t.win.WaywardAds.show();
  ok('iPhone: not asked', t.asked() === 0 && plain(t.find('initialize')));
  console.log(fails ? fails + ' FAILED' : 'ALL PASS'); process.exit(fails ? 1 : 0);
})();
