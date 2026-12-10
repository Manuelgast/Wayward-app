"""Patch app.js and index.html for the True Histories (series II): a 'True' stamp on pages that carry a documented
fact (section.fact), a 'What really happened' sheet from the cover and the ending (book.history), the soot page edge,
and Book IX on the shelf. Additive only: books without fact/history look exactly as before.
Usage: python3 patch_app.py <dir with app.js and index.html>"""
import sys, os
D = sys.argv[1]

def sub(s, a, b, count=1):
    if b in s: return s
    assert s.count(a) == count, ('anchor', a[:80], s.count(a))
    return s.replace(a, b)

p = os.path.join(D, 'app.js'); s = open(p).read()
s = sub(s, "var EDGES = ['gilt', 'salted', 'firstclass', 'salt', 'sandglass', 'silk', 'ribbon', 'chalk'];",
           "var EDGES = ['gilt', 'salted', 'firstclass', 'salt', 'sandglass', 'silk', 'ribbon', 'chalk', 'soot'];")
# the stamp, under the page title (only on pages with a documented fact)
s = sub(s, "(s.tag ? '<span class=\"ptag\">' + esc(s.tag) + '</span>' : '') + '</div></div>' + FLOURISH });",
           "(s.tag ? '<span class=\"ptag\">' + esc(s.tag) + '</span>' : '') + (s.fact ? '<button class=\"truestamp\" data-act=\"fact\" aria-label=\"' + esc(t('trueAria')) + '\">' + esc(t('trueStamp')) + '</button>' : '') + '</div></div>' + FLOURISH }); // True Histories: a documented fact behind this page")
s = sub(s, "      else if (act === 'scene' && R.mode === 'read') runScene(R.p, function () { paintFoot(); });\n",
           "      else if (act === 'scene' && R.mode === 'read') runScene(R.p, function () { paintFoot(); });\n      else if (act === 'fact' && S[R.p] && S[R.p].fact) openFact(S[R.p].fact);\n")
TRUTH = r"""
  /* ---------------- True Histories (series II, 10-12): what really happened ----------------
     A page with a documented fact carries a small 'True' stamp; the book's history note (documented, made up,
     uncertain, sources) opens from the cover and the ending. Books without these fields never show either. */
  function openTruth(caps, title, html) {
    $('#truthCaps').textContent = caps; $('#truthTitle').textContent = title; $('#truthBody').innerHTML = html;
    $('#truthBody').scrollTop = 0; $('#truth').hidden = false; $('#sheetBg').hidden = false; AU.sfx('page', { gain: 0.6 }); $('#truthClose').focus();
  }
  function closeTruth() { if ($('#truth').hidden) return; $('#truth').hidden = true; if ($('#sheet').hidden && $('#settings').hidden) $('#sheetBg').hidden = true; }
  function openFact(f) { openTruth(t('factCaps'), t('trueTitle'), '<p class="tr-fact">' + esc(f.t) + '</p>' + (f.src ? '<p class="tr-src">' + esc(f.src) + '</p>' : '')); }
  function openHistory() {
    var h = BOOK && BOOK.history; if (!h) return;
    var list = function (k, key) { return h[k] && h[k].length ? '<h4>' + esc(t(key)) + '</h4><ul>' + h[k].map(function (x) { return '<li>' + esc(x) + '</li>'; }).join('') + '</ul>' : ''; };
    openTruth(BOOK.title, h.title || t('historyBtn'), (h.lead ? '<p class="tr-lead">' + esc(h.lead) + '</p>' : '') + list('true', 'histTrue') + list('invented', 'histInvented') + list('uncertain', 'histUncertain') + list('sources', 'histSources').replace('<ul>', '<ul class="tr-srcs">'));
  }
"""
s = sub(s, "\n  /* ---------------- endings ---------------- */\n", TRUTH + "\n  /* ---------------- endings ---------------- */\n")
s = sub(s, "    renderFirstPrint();\n    renderExlib();\n  }\n",
           "    renderFirstPrint();\n    renderExlib();\n    if ($('#coverTruth')) $('#coverTruth').hidden = !BOOK.history;\n  }\n")
s = sub(s, "    if (st.finger && st.finger !== prevP && st.finger !== p && S[st.finger]) { fb.hidden = false; fb.textContent = t('backToFinger', { p: PN(st.finger) }); } else fb.hidden = true;\n  }\n",
           "    if (st.finger && st.finger !== prevP && st.finger !== p && S[st.finger]) { fb.hidden = false; fb.textContent = t('backToFinger', { p: PN(st.finger) }); } else fb.hidden = true;\n    if ($('#eTruth')) $('#eTruth').hidden = !BOOK.history;\n  }\n")
s = sub(s, "  $('#eRestart').addEventListener('click', function () { openBook(startBook); });\n",
           "  $('#eRestart').addEventListener('click', function () { openBook(startBook); });\n  $('#coverTruth').addEventListener('click', openHistory); $('#eTruth').addEventListener('click', openHistory); $('#truthClose').addEventListener('click', closeTruth);\n")
s = sub(s, "  $('#sheetBg').addEventListener('click', function () { $('#credits').hidden = true; closeSheet(); closeSettings();",
           "  $('#sheetBg').addEventListener('click', function () { $('#credits').hidden = true; closeTruth(); closeSheet(); closeSettings();")
s = sub(s, "    if (e.key === 'Escape') { $('#credits').hidden = true; closeSheet(); closeSettings();",
           "    if (e.key === 'Escape') { $('#credits').hidden = true; closeTruth(); closeSheet(); closeSettings();")
# a series shows in the collection only when at least one of its books is in this build (app build: Series II stays
# out of sight until its first book is released)
s = sub(s, "  var SERIES = window.WAYWARD_SERIES || [];\n",
           "  var SERIES = (window.WAYWARD_SERIES || []).filter(function (sr) { return sr.books.some(function (id) { return SHELF.some(function (b) { return b.id === id; }); }); }); // 10-12: no empty series\n")
# a timed moment shows the True stamp under its chapter while the lines play (not during the timed choice)
s = sub(s, "    $('#mPage').textContent = t('page', { p: PN(p) }); $('#mChapter').textContent = s.chapter;\n",
           "    $('#mPage').textContent = t('page', { p: PN(p) }); $('#mChapter').textContent = s.chapter;\n    if ($('#mTrue')) $('#mTrue').hidden = !s.fact; // True Histories\n")
s = sub(s, "    function decide() {\n      clearTimers();\n",
           "    function decide() {\n      clearTimers(); if ($('#mTrue')) $('#mTrue').hidden = true;\n")
s = sub(s, "  $('#coverTruth').addEventListener('click', openHistory);",
           "  if ($('#mTrue')) $('#mTrue').addEventListener('click', function () { var f = S[st.page] && S[st.page].fact; if (f) openFact(f); });\n  $('#coverTruth').addEventListener('click', openHistory);")
# rope: an optional own sound (a pump handle splashes, a salute rumbles) and a calm variant without the quake
s = sub(s, "            AU.sfx('bell'); AU.sfx('rumble', { gain: 0.5 }); FX.ripple(host, bell.x, bell.y, 4);",
           "            AU.sfx(il.sound || 'bell'); AU.sfx('rumble', { gain: il.calm ? 0.15 : 0.5 }); FX.ripple(host, bell.x, bell.y, 4); // 10-12: il.sound / il.calm (True Histories)")
s = sub(s, "            app.classList.add('shake'); setTimeout(function () { app.classList.remove('shake'); }, 650);\n            if (OMENS && !short) OMENS.play('bell', 'quake');",
           "            if (!il.calm) { app.classList.add('shake'); setTimeout(function () { app.classList.remove('shake'); }, 650); }\n            if (OMENS && !short && !il.calm) OMENS.play('bell', 'quake');")
open(p, 'w').write(s)

p = os.path.join(D, 'index.html'); s = open(p).read()
s = sub(s, '<button class="btn-ghost" id="coverRestart" hidden data-i18n="restart"></button>',
           '<button class="btn-ghost" id="coverRestart" hidden data-i18n="restart"></button>\n        <button class="btn-ghost truthbtn" id="coverTruth" hidden data-i18n="historyBtn"></button>')
s = sub(s, '<button class="btn-glass" id="eFinger" hidden></button>',
           '<button class="btn-glass" id="eFinger" hidden></button>\n        <button class="btn-glass truthbtn" id="eTruth" hidden data-i18n="historyBtn"></button>')
s = sub(s, '<div class="sheet glass" id="settings" hidden role="dialog"',
           '<div class="sheet glass truth" id="truth" hidden role="dialog" aria-modal="true" aria-labelledby="truthTitle">\n    <span class="caps gold" id="truthCaps"></span>\n    <h3 id="truthTitle"></h3>\n    <div class="truth-body" id="truthBody"></div>\n    <div class="row2"><button class="btn-gold sm" id="truthClose" data-i18n="close"></button></div>\n  </div>\n  <div class="sheet glass" id="settings" hidden role="dialog"')
s = sub(s, '<span class="tb-sub" id="mChapter"></span></div>',
           '<span class="tb-sub" id="mChapter"></span><button class="truestamp mtrue" id="mTrue" hidden data-i18n="trueStamp"></button></div>')
CSS = ("\n/* True Histories (10-12): the 'True' stamp, the history sheet, the soot edge of Book IX */\n"
       ".truestamp{align-self:flex-start;margin-top:6px;height:24px;padding:0 10px;border:1.5px solid rgba(138,58,30,.72);border-radius:4px;transform:rotate(-2.5deg);font-family:'IM Fell English',var(--serif);font-size:12px;font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:#8A3A1E;background:rgba(255,248,232,.6);box-shadow:inset 0 0 0 2px rgba(255,248,232,.65),0 1px 0 rgba(120,70,20,.15)}\n"
       ".truestamp:active{transform:rotate(-2.5deg) translateY(1px)}\n"
       ".truestamp.mtrue{align-self:center;margin-top:5px;pointer-events:auto;font-family:'IM Fell English',var(--serif);font-style:normal}\n"
       ".truth{max-height:min(78%,620px);z-index:27}\n"
       ".truth-body{overflow-y:auto;-webkit-overflow-scrolling:touch;margin:0 -4px;padding:0 4px;font-family:var(--read);font-size:14.5px;line-height:1.5}\n"
       ".truth-body p{margin:0 0 10px}.truth-body .tr-lead{font-style:italic}.truth-body .tr-src{font-size:12px;font-style:italic;color:var(--muted)}\n"
       ".truth-body h4{margin:12px 0 4px;font-family:var(--serif);font-size:15px;letter-spacing:.04em;color:var(--gold,#E3B866)}\n"
       ".truth-body ul{margin:0 0 6px;padding-left:18px}.truth-body li{margin:0 0 6px}.truth-body .tr-srcs li{font-size:12.5px;color:var(--muted)}\n"
       ".soot .tome-stack{background:repeating-linear-gradient(90deg,#EFEBE2 0 1px,#56524C 1px 2px);box-shadow:1px 0 8px rgba(30,30,30,.45)}\n"
       ".soot .tome-stack.b{background:linear-gradient(0deg,#3E3B37 0 2px,#5E8CB8 2px 3px,#3E3B37 3px)}\n")
i = s.rfind('</style>'); assert i > 0
if '.truestamp{' not in s: s = s[:i] + CSS + s[i:]
# Book IX on the shelf (hidden until books.js lists it)
SHELF = ('<button class="book" data-bookid="sweetest-water" id="shelfBook9" hidden><span class="shadow"></span><span class="b3">\n'
         '          <span class="spine" style="background:linear-gradient(90deg,#141B22,#34434E 50%,#141B22)"></span><span class="top"></span>\n'
         '          <span class="front"><img src="img/pump-sm.webp" alt=""><span class="frame"></span><span class="bt"><span class="gold-foil" data-i18n="bookWater"></span></span><span class="gloss"></span><span class="soon" data-i18n="preview"></span></span>\n'
         '        </span></button>\n')
if 'id="shelfBook9"' not in s:
    a = s.find('id="shelfBook8"'); b = s.find('</button>', a) + len('</button>\n')
    while s[b] in ' \n': b += 1
    s = s[:b] + SHELF + '      ' + s[b:]
open(p, 'w').write(s)
print('patched', D)
