"""Build Book IX (The Sweetest Water) and Sealed Story 9 (Thirty Men Running) into the web source.
Usage: python3 build.py ../../web-src   (writes book9.*.json, interludes9.json, relics9.json, seal09*.json and patches
books.js, seals.js, series.js, puzzles.json, i18n.js). Running it again changes nothing when the sources are unchanged.
Sources: en_sections.py + nl_sections.py (pages), extras.py (scenes, cards, history notes), seal09.py (the letter),
positions.json (where the interactive scenes sit on the paintings). Edit these, never the JSON in web-src."""
import json, os, random, re, sys, copy
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]
ns = {}
exec(open(os.path.join(HERE, 'en_sections.py')).read(), ns); S = ns['S']
exec(open(os.path.join(HERE, 'nl_sections.py')).read(), ns); N = ns['N']
exec(open(os.path.join(HERE, 'extras.py')).read(), ns)
exec(open(os.path.join(HERE, 'seal09.py')).read(), ns); P = ns['P']
POS = json.load(open(os.path.join(HERE, 'positions.json'))) if os.path.exists(os.path.join(HERE, 'positions.json')) else {}
ROMAN = ['I','II','III','IV','V','VI','VII','VIII','IX','X','XI','XII','XIII','XIV','XV','XVI','XVII','XVIII','XIX','XX']

def numbering(ids, seed):
    ids = sorted(ids); rest = [i for i in ids if i != 1]
    nrs = list(range(2, len(ids) + 1)); random.Random(seed).shuffle(nrs)
    return {1: 1, **dict(zip(rest, nrs))}

# ---------------- Book IX ----------------
NR = numbering(S.keys(), 1854)
ends = sorted(k for k in S if 'ending' in S[k])
ENDNO = {k: ROMAN[i] for i, k in enumerate(ends)}
for k in S: assert k in N and len(S[k].get('choices', [])) == len(N[k].get('choices', [])), k

def book(lang):
    sc = {k: {"title": (v[0] if lang == 'en' else v[1]), "focus": "50% 55%"} for k, v in ns['SCENES'].items()}
    out = {"id": "sweetest-water",
           "title": "The Sweetest Water" if lang == 'en' else "Het zoetste water",
           "series": "The True Histories · Book I" if lang == 'en' else "De Ware Geschiedenissen · Boek I",
           "imprint": "A True History" if lang == 'en' else "Een ware geschiedenis",
           "tagline": ("Soho, 1854. Hundreds die in ten days, and everyone blames the air. You were hired to draw the map that proves it."
                       if lang == 'en' else "Soho, 1854. In tien dagen sterven honderden mensen, en iedereen geeft de lucht de schuld. Jij moet de kaart tekenen die dat bewijst."),
           "warning": ("Don’t read this book from start to finish. At the end of each page, you decide what happens next. The history here is real. Only your story is made up."
                       if lang == 'en' else "Lees dit boek niet van voor naar achter. Aan het eind van elke bladzijde beslis jij wat er gebeurt. De geschiedenis hierin is echt. Alleen jouw verhaal is verzonnen."),
           "start": 1, "scenes": sc, "sections": {}}
    for k in sorted(S):
        e, n = S[k], N[k]
        d = {"chapter": e['chapter'] if lang == 'en' else n['chapter'], "scene": e['scene'],
             "tag": e['tag'] if lang == 'en' else n['tag'], "text": e['text'] if lang == 'en' else n['text']}
        if 'choices' in e:
            d['choices'] = []
            for c, cn in zip(e['choices'], n['choices']):
                cc = {"text": c['text'] if lang == 'en' else cn[0], "short": c['short'] if lang == 'en' else cn[1], "to": c['to']}
                for x in ('looks', 'hidden', 'needs'):
                    if x in c: cc[x] = c[x]
                d['choices'].append(cc)
        if 'moment' in e:
            m = dict(e['moment'])
            if lang == 'nl': m.update(n['moment'])
            d['moment'] = m
        if 'ending' in e:
            en_ = e['ending']; d['ending'] = {"no": ENDNO[k], "title": en_['title'] if lang == 'en' else n['ending']['title'], "kind": en_['kind'],
                "epilogue": en_['epilogue'] if lang == 'en' else n['ending']['epilogue'], "hint": en_['hint'] if lang == 'en' else n['ending']['hint']}
            if en_.get('star'): d['ending']['star'] = True
        if 'fact' in e:
            assert lang == 'en' or 'fact' in n, ('nl fact missing', k)
            d['fact'] = {"t": e['fact']['t'] if lang == 'en' else n['fact'], "src": e['fact']['src']}
        d['nr'] = NR[k]
        out['sections'][str(k)] = d
    h = copy.deepcopy(ns['HISTORY'][lang]);
    if h.get('sources') is None: h['sources'] = ns['HISTORY']['en']['sources']
    out['history'] = h
    return out

for lang in ('en', 'nl'):
    json.dump(book(lang), open(os.path.join(OUT, f'book9.{lang}.json'), 'w'), ensure_ascii=False, indent=1)

def place(il, key, table):
    p = POS.get(table, {}).get(key)
    il = dict(il)
    if il['type'] == 'wipe' or il['type'] == 'letter':
        if p: il.update(p)
        il.setdefault('x', None); il.setdefault('y', None); return il
    if not p: il['x'], il['y'] = 50, 45;
    else: il.update(p)
    if il['type'] == 'knock': il.setdefault('zoom', [il['x'], il['y']])
    if il['type'] == 'rope': il.setdefault('bell', [il['x'] + 10, il['y']])
    if il['type'] in ('trace', 'follow') and 'path' not in il:
        il['path'] = [[il['x'] - 20 + 4 * i, il['y'] - 2 * i] for i in range(11)]
    if il['type'] == 'follow': il.setdefault('door', [il['path'][-1][0] - 6, il['path'][-1][1] - 6, il['path'][-1][0] + 6, il['path'][-1][1] + 4])
    return il

json.dump({k: place(v, k, 'book') for k, v in ns['INTERLUDES'].items()}, open(os.path.join(OUT, 'interludes9.json'), 'w'), ensure_ascii=False, indent=1)

# findability: share of random readers who reach each page (uniform choices, secret choice taken when allowed)
def walk(S, start, rng):
    p, seen = start, []
    while True:
        seen.append(p); s = S[p]
        if 'ending' in s: return seen
        ch = [c for c in s['choices'] if not c.get('hidden') or all(x in seen for x in c.get('needs', {}).get('seen', []))]
        p = rng.choice(ch)['to']
rng = random.Random(9); runs = [walk(S, 1, rng) for _ in range(20000)]
def find(page): return round(100 * sum(1 for r in runs if page in r) / len(runs), 1)
rel = []
for r in ns['RELICS']:
    r = dict(r); r['find'] = find(r['page']); rel.append(r)
json.dump({"tiers": ns['TIERS'], "relics": rel, "secret": ns['SECRET']}, open(os.path.join(OUT, 'relics9.json'), 'w'), ensure_ascii=False, indent=1)
print('relic findability', [(r['id'], r['rarity'], r['find']) for r in rel])

# puzzle
pz = json.load(open(os.path.join(OUT, 'puzzles.json')))
pz['sweetest-water'] = ns['PUZZLE']
json.dump(pz, open(os.path.join(OUT, 'puzzles.json'), 'w'), ensure_ascii=False, indent=1)

# ---------------- Sealed story 9 ----------------
NRS = numbering(P.keys(), 1628)
sends = sorted(k for k in P if 'ending' in P[k]['en'])
SEND = {k: ROMAN[i] for i, k in enumerate(sends)}
def seal(lang):
    sc = {k: {"title": (v[0] if lang == 'en' else v[1]), "focus": "50% 55%"} for k, v in ns['SEAL_SCENES'].items()}
    out = {"id": "seal-09", "title": "Thirty Men Running" if lang == 'en' else "Dertig man rennen",
           "series": "The True Histories · Sealed Story" if lang == 'en' else "De Ware Geschiedenissen · Verzegeld verhaal",
           "imprint": "A True History" if lang == 'en' else "Een ware geschiedenis",
           "tagline": ("Stockholm, 1628. Thirty men ran across the king’s new warship, and stopped. She sailed anyway." if lang == 'en'
                       else "Stockholm, 1628. Dertig man renden over het nieuwe oorlogsschip van de koning, en stopten. Ze voer toch uit."),
           "start": 1, "scenes": sc, "sections": {}}
    for k in sorted(P):
        e, n = P[k]['en'], P[k][lang]
        d = {"chapter": n['chapter'], "scene": P[k]['scene'], "tag": n['tag'], "text": n['text']}
        if 'choices' in e:
            d['choices'] = []
            for c, cn in zip(e['choices'], P[k]['nl']['choices']):
                cc = {"text": c[0] if lang == 'en' else cn[0], "short": c[1] if lang == 'en' else cn[1], "to": c[2]}
                if len(c) > 3: cc.update(c[3])
                d['choices'].append(cc)
        if 'moment' in e:
            m = dict(e['moment'])
            if lang == 'nl': m.update(P[k]['nl']['moment'])
            d['moment'] = m
        if 'ending' in e:
            d['ending'] = {"no": SEND[k], "title": n['ending']['title'], "kind": e['ending']['kind'], "epilogue": n['ending']['epilogue'], "hint": n['ending']['hint']}
            if e['ending'].get('star'): d['ending']['star'] = True
        if 'fact' in e:
            d['fact'] = {"t": e['fact'][0] if lang == 'en' else P[k]['nl']['fact'], "src": e['fact'][1]}
        d['nr'] = NRS[k]
        out['sections'][str(k)] = d
    h = copy.deepcopy(ns['SEAL_HISTORY'][lang])
    if h.get('sources') is None: h['sources'] = ns['SEAL_HISTORY']['en']['sources']
    out['history'] = h
    return out
for lang in ('en', 'nl'):
    json.dump(seal(lang), open(os.path.join(OUT, f'seal09.{lang}.json'), 'w'), ensure_ascii=False, indent=1)
json.dump({k: place(v, k, 'seal') for k, v in ns['SEAL_INTERLUDES'].items()}, open(os.path.join(OUT, 'seal09_interludes.json'), 'w'), ensure_ascii=False, indent=1)

# ---------------- shelf files ----------------
def js_patch(path, marker, insert, after=True):
    s = open(path).read()
    if insert.strip() in s: return
    i = s.rfind(marker) if after == 'last' else s.find(marker)
    assert i >= 0, (path, marker)
    s = s[:i] + insert + s[i:]
    open(path, 'w').write(s)

scenes = list(ns['SCENES'].keys())
OMENS = {"pump": ["drips", "whisper"], "attic": ["quill", "moth"], "brewery": ["drips", "moth"], "nightcry": ["whisper", "moth"],
         "sewersoffice": ["quill", "whisper"], "pestfield": ["whisper", "wind"], "emptystreet": ["wind", "whisper"], "stlukes": ["whisper", "moth"],
         "registry": ["quill", "whisper"], "workhouse": ["whisper", "quill"], "capfactory": ["whisper", "quill"], "coffeeshop": ["drips", "moth"],
         "hampstead": ["wind"], "hospital": ["whisper", "moth"], "vestry": ["quill", "whisper"], "nohandle": ["drips", "wind"], "excavation": ["drips", "quake"],
         "s09cover": ["wind"], "s09deck": ["wind", "quake"], "s09harbour": ["wind", "drips"]}
MUSIC = {"pump": "village.mp3", "attic": "library.mp3", "brewery": "lanternhall.mp3", "nightcry": "procession.mp3", "sewersoffice": "library.mp3",
         "pestfield": "chamber.mp3", "emptystreet": "procession.mp3", "stlukes": "bell.mp3", "registry": "library.mp3", "workhouse": "chamber.mp3",
         "capfactory": "stairs.mp3", "coffeeshop": "lanternhall.mp3", "hampstead": "dawn.mp3", "hospital": "heart.mp3", "vestry": "lanternhall.mp3",
         "nohandle": "dawn.mp3", "excavation": "river.mp3", "s09cover": "village.mp3", "s09deck": "ridge.mp3", "s09harbour": "lake.mp3"}
imgs = scenes + list(ns['SEAL_SCENES'].keys())
entry = ("    { id: 'sweetest-water', released: '2027-01-14', no: 9, sku: 'book_water', freeEndings: 4, totalEndings: %d, file: 'book9', relics: 'relics9.json', interludes: 'interludes9.json', store: 'wayward.sweetest-water.v1', cover: 'img/pump-sm.webp', coverScene: 'pump',\n"
         "      titleKey: 'bookWater', series: 'true-histories', spine: 'linear-gradient(90deg,#141B22,#34434E 50%%,#141B22)', veil: 'ash', ui: 'none', noVideo: true, creep: { 5: 'ash', 26: 'ash', 38: 'ash' },\n"
         "      roles: { edge: 'soot', map: 'barmap', secret: 'page0' },\n"
         "      // Series II, The True Histories (10-12, Manuel's brief on real history): real events, only the reader is invented. Released in app 1.7 (Manuel merged it 28-12)\n"
         "      imgs: %s, fallback: 'pump',\n"
         "      omens: %s,\n      music: %s }") % (len(ends), json.dumps(imgs).replace('"', "'"), json.dumps({k: OMENS[k] for k in imgs}), json.dumps({k: MUSIC[k] for k in imgs}).replace('"', "'"))
bp = os.path.join(OUT, 'books.js'); s = open(bp).read()
if "id: 'sweetest-water'" in s: # rebuild: drop the old entry (from its line up to the store-links end of the list)
    a0 = s.rfind(',\n', 0, s.find("{ id: 'sweetest-water'")); b0 = s.find('\n  ];\n  // store links')
    assert 0 < a0 < b0; s = s[:a0] + s[b0:]
i = s.find('\n  ];\n  // store links')
assert i > 0
s = s[:i] + ',\n' + entry + s[i:]
open(bp, 'w').write(s)

sp = os.path.join(OUT, 'seals.js'); s = open(sp).read()
head, arr = s.split('window.WAYWARD_SEALS = ', 1); seals = json.loads(arr.strip().rstrip(';'))
seals = [x for x in seals if x['id'] != 'seal-09'] + [{
    "id": "seal-09", "no": 9, "seal": True, "parent": "sweetest-water", "series": "true-histories", "rarity": "common", "wax": "black", "mark": "V",
    "file": "seal09", "relics": "relics_none.json", "interludes": "seal09_interludes.json", "store": "wayward.seal-09.v1", "coverScene": "s09cover", "freeEndings": 99,
    "title": {"en": "Thirty Men Running", "nl": "Dertig man rennen"},
    "teaser": {"en": "Thirty men ran across her deck, and stopped. She sailed anyway.", "nl": "Dertig man renden over haar dek, en stopten. Ze voer toch uit."},
    "postmark": {"en": "Stockholm, Sunday 10 August 1628", "nl": "Stockholm, zondag 10 augustus 1628"}}]
open(sp, 'w').write(head + 'window.WAYWARD_SEALS = ' + json.dumps(seals, indent=1, ensure_ascii=False) + ';\n')

srp = os.path.join(OUT, 'series.js'); s = open(srp).read()
m = re.search(r'window\.WAYWARD_SERIES = (\[.*\]);', s, re.S); series = json.loads(m.group(1))
cards = {}
for r in rel: cards.setdefault(r['rarity'], []).append(r['id'])
st = {"sweetest-water": {"endings": len(ends), "gold": [k for k in ends if S[k]['ending'].get('star')],
                         "silver": [k for k in ends if S[k]['ending']['kind'] == 'silver'],
                         "cards": {k: cards.get(k, []) for k in ('common', 'rare', 'silver', 'gold')}},
      "seal-09": {"endings": len(sends), "gold": [k for k in sends if P[k]['en']['ending'].get('star')],
                  "silver": [k for k in sends if P[k]['en']['ending']['kind'] == 'silver']}}
series = [x for x in series if x['id'] != 'true-histories'] + [{
    "id": "true-histories", "no": 2, "name": {"en": "The True Histories", "nl": "De Ware Geschiedenissen"},
    "tagline": {"en": "The history is real. Only your story is made up.", "nl": "De geschiedenis is echt. Alleen jouw verhaal is verzonnen."},
    "books": ["sweetest-water"], "seals": ["seal-09"], "stats": st}]
s = s[:m.start(1)] + json.dumps(series, ensure_ascii=False) + s[m.end(1):]
open(srp, 'w').write(s)

ip = os.path.join(OUT, 'i18n.js'); s = open(ip).read()
ADD = {'en': "bookWater: 'The Sweetest Water', trueStamp: 'True', trueAria: 'What really happened on this page', factCaps: 'Documented', trueTitle: 'This really happened', historyBtn: 'What really happened', histTrue: 'True', histInvented: 'Made up', histUncertain: 'Uncertain', histSources: 'Sources', ",
       'nl': "bookWater: 'Het zoetste water', trueStamp: 'Echt', trueAria: 'Wat er op deze bladzijde echt gebeurde', factCaps: 'Vastgelegd', trueTitle: 'Dit is echt gebeurd', historyBtn: 'Wat er echt gebeurde', histTrue: 'Echt gebeurd', histInvented: 'Verzonnen', histUncertain: 'Onzeker', histSources: 'Bronnen', "}
# rebuild: take out what an earlier build put in (from bookWater up to the next original key)
s = re.sub(r"bookWater: '.*?histSources: '[^']*', ?", '', s)
if 'bookWater' not in s:
    s = s.replace("bookAtlas: 'The King’s Atlas', ", "bookAtlas: 'The King’s Atlas', " + ADD['en'], 1)
    s = s.replace("bookAtlas: 'De Atlas van de Koning', ", "bookAtlas: 'De Atlas van de Koning', " + ADD['nl'], 1)
    assert s.count('bookWater') == 2
    open(ip, 'w').write(s)
print('book9:', len(S), 'pages,', len(ends), 'endings; seal09:', len(P), 'pages,', len(sends), 'endings')
