// word-list.js - a « by ear » word list: search, filter chips, a topic menu, rows with the meaning and a memory hook,
// a Play list that reads the words aloud, Learned ticks and Copy (for Excel or Sheets). Used by Vocab → Words by ear
// (content/by-ear/words.json) and Exam → Mon lexique TCF (content/by-ear/lexique.json). Needs config.js (LocalStore),
// js/ai.js (MEDIA_ICON) and js/by-ear-kit.js.
//   WordList.mount(el, cfg)
//   cfg = { url, key (LocalStore prefix), noun ('words'), prep(json) → { items, topics },
//           groups: [{ key, label, items: [[value, label]] }], example (true: the Play list can read the example) }
//   item = { id, n (number shown), fr, say, en, tags: [[class, text]], hooks: [text], pic, g: { groupKey: value },
//            topics: [id], detail (HTML shown when the row is opened), ex, exe, key (search text) }
//   optional: load() (a Promise of the json, in place of url; without prep it must be { items, topics }), hookLang ('fr' when the "hook" column holds French), hookName (its name in the Play list options),
//             practise(list) (adds 🃏 Practise for the words shown), rowExtra(it) (HTML after the row's buttons)
//             compact (true: no search box, the phone layout at any width, for a narrow side panel)
//   returns { stop(), redraw(), items() } (redraw after changing items' g values from outside)
//
//   WordList.mountWords(el, words, o): a list of sample-answer words with the same tools as Vocab → ⭐ My words
//   (Filters, 🃏 Practise, Play list, Copy, ✓, Review, ☆). Used by Speaking → a theme's 🔤 Words.
//   Needs js/word-bank.js and js/star-words.js.
//   words = [{ fr, en, ex (example, optional), n (in how many answers here, optional) }]
//   o = { key (LocalStore prefix), title (the flashcards' title), here ('this theme': adds the "how often here" filter),
//         compact }
//   The example sentence and "how often in all the sample answers" come from content/tcf/sample-words.json.
//   🃏 Practise opens Vocab flashcards of the words shown (vocab.html reads vocab_mine_practise once).
(function () {
'use strict';
const esc = ByEar.esc, norm = ByEar.norm;
const WL_CSS = `
.wl-bar{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.wl-search{flex:1 1 240px;min-width:0;min-height:44px;font-size:16px;padding:0 14px;background:#fff;border:1px solid #cbd5e1;border-radius:12px}
.wl-search:focus{outline:none;box-shadow:0 0 0 2px #1f8a5b}
.wl-sel{min-height:44px;max-width:100%;font-size:14px;padding:0 10px;background:#fff;border:1px solid #e2e8f0;border-radius:12px;color:#334155}
.wl-btn{min-height:44px;padding:0 14px;border-radius:12px;border:1px solid #e2e8f0;background:#fff;color:#334155;font-size:14px;font-weight:700;cursor:pointer;display:inline-flex;align-items:center;gap:6px}
.wl-btn:hover{border-color:#7fb9a3}
.wl-btn.pri{background:#0b5d46;border-color:#0b5d46;color:#fff}
.wl-btn[aria-expanded="true"]{background:#e6f2ec;border-color:#3f9c76;color:#0b5d46}
.wl-badge{font-size:12px;background:#0b5d46;color:#fff;border-radius:999px;padding:0 7px;line-height:20px}
.wl-panel{background:#fff;border:1px solid #e2e8f0;border-radius:16px;padding:14px 16px;display:flex;flex-direction:column;gap:12px}
.wl-panel[hidden]{display:none}
.wl-opts{display:flex;flex-wrap:wrap;gap:8px 18px;align-items:center;font-size:14px;color:#334155;border-top:1px solid #f1f5f9;padding-top:12px}
.wl-opts label{display:inline-flex;align-items:center;gap:8px;min-height:36px;cursor:pointer}
.wl-opts input{width:16px;height:16px;accent-color:#0b5d46}
.wl-opts select{min-height:36px;font-size:14px;border:1px solid #e2e8f0;border-radius:10px;padding:0 8px;background:#fff}
.wl-count{font-size:14px;color:#64748b;margin:10px 0}
.wl-count b{color:#0f172a}
.wl-count button{border:0;background:none;color:#084a37;font-weight:700;font-size:14px;cursor:pointer;padding:0 4px}
.wl-hooks{display:flex;flex-direction:column;gap:2px}
.wl-detail{font-size:14px;color:#334155;line-height:1.6;background:#f8fafc;border:1px solid #e2e8f0;border-radius:12px;padding:10px 14px}
.wl-detail b{color:#0f172a}
.wl-detail .m{color:#64748b}
.wl-acts{display:inline-flex;gap:6px;align-items:center;flex:none}
.wl-list .be-top{grid-template-columns:28px 40px minmax(140px,200px) 140px minmax(0,1fr) auto}
@media (max-width: 767px){.wl-list .be-top{grid-template-columns:28px minmax(0,1fr) auto}.wl-list .be-top > .wl-acts{grid-column:3;grid-row:1}}
.wl-rev{min-height:36px;padding:0 10px;border-radius:999px;border:1px solid #e2e8f0;background:#fff;color:#475569;font-size:12px;font-weight:700;cursor:pointer}
.wl-rev:hover{border-color:#1f8a5b;color:#084a37}.wl-rev:disabled{cursor:default;color:#059669;border-color:#a7f3d0}
.wl-compact .wl-search{display:none}
.wl-compact .wl-btn{padding:0 11px}
.wl-compact .wl-list .be-top{grid-template-columns:28px minmax(0,1fr) auto;gap:4px 10px}
.wl-compact .be-num{display:none}
.wl-compact .be-top > .be-w{grid-column:2}
.wl-compact .wl-list .be-top > .wl-acts{grid-column:3;grid-row:1}
.wl-compact .be-top > .be-tags{grid-column:2 / -1;flex-direction:row;flex-wrap:wrap}
.wl-compact .be-top > .be-hook{grid-column:2 / -1}
.wl-compact .be-detail{margin-left:0}
.wl-compact .be-row-lbl{min-width:100%}
.wl-toast{position:fixed;left:50%;bottom:84px;transform:translateX(-50%);background:#0f172a;color:#fff;font-size:14px;font-weight:600;padding:10px 16px;border-radius:12px;z-index:70}
`;
function addCss() { if (document.getElementById('wl-css')) return; const s = document.createElement('style'); s.id = 'wl-css'; s.textContent = WL_CSS; document.head.appendChild(s); }

function mount(el, cfg) {
    addCss();
    const K = cfg.key, noun = cfg.noun || 'words';
    const F = Object.assign(Object.fromEntries(cfg.groups.map(g => [g.key, []])), LocalStore.get(K + '_filters', {}));
    const opts = Object.assign({ mean: true, hook: true, ex: false, hideLearned: false, topic: '' }, LocalStore.get(K + '_play', {}));
    // Learned ticks live in the shared word bank (js/word-bank.js): the same tick as in Vocab topics, Review and the
    // other lists, saved to the account. word(it) is what the bank stores for a row.
    const word = (it) => ({ fr: String(it.fr).replace(/\s*\([^)]*\)/g, '').trim(), en: it.en, ex: it.ex || '', exe: it.exe || '' });
    let known = () => false, inReview = () => false;
    const refreshKnown = () => { const r = WordBank.reader(); known = (it) => r(word(it).fr) === 'known'; inReview = (it) => r(word(it).fr) === 'learning'; };
    refreshKnown();
    let ITEMS = [], TOPICS = [], query = '', shownN = 60, list = [], openId = null, chipsUi = null;
    el.innerHTML = `<div class="space-y-3${cfg.compact ? ' wl-compact' : ''}">
        <div class="wl-bar">
            <input type="search" class="wl-search" data-r="q" placeholder="${esc(cfg.placeholder || 'Search French or English')}" aria-label="Search the ${esc(noun)}">
            <select class="wl-sel" data-r="topic" aria-label="Topic"><option value="">All topics</option></select>
            <button type="button" class="wl-btn" data-r="fbtn" aria-expanded="false">Filters <span class="wl-badge" data-r="badge" hidden></span></button>
            ${cfg.practise ? '<button type="button" class="wl-btn pri" data-r="practise">🃏 Practise</button>' : ''}
            <button type="button" class="wl-btn${cfg.practise ? '' : ' pri'}" data-r="play">${MEDIA_ICON.play(16)} Play list</button>
            <button type="button" class="wl-btn" data-r="copy" title="Copy the ${esc(noun)} shown, to paste into Excel or Sheets">Copy</button>
        </div>
        <div class="wl-panel" data-r="panel" hidden>
            <div data-r="chips"></div>
            <div class="wl-opts">
                <span class="font-bold text-slate-700">Play list reads the French, then</span>
                <label><input type="checkbox" data-o="mean"> the meaning</label>
                <label><input type="checkbox" data-o="hook"> ${esc(cfg.hookName || 'the memory hook')}</label>
                ${cfg.example ? '<label><input type="checkbox" data-o="ex"> the example</label>' : ''}
                <label>Speed <select data-r="rate"><option value="1">Normal</option><option value="0.85">A little slower</option><option value="0.7">Slow</option></select></label>
                <label><input type="checkbox" data-o="hideLearned"> Hide ${esc(noun)} I've ticked as learned</label>
            </div>
        </div>
        <p class="wl-count" data-r="count">Loading the ${esc(noun)}…</p>
        <div class="be-list wl-list" data-r="list" role="list"></div>
    </div>`;
    const R = (k) => el.querySelector(`[data-r="${k}"]`);

    // A group's value for a row, always a list: it.g[key], or g.val(it, { known, review }) for values that change (Status)
    const gvals = (g, it) => [].concat(g.val ? g.val(it, { known: known(it), review: inReview(it) }) : it.g[g.key]);
    const passes = (it, skip) => {
        if (opts.hideLearned && known(it)) return false;
        if (opts.topic && !it.topics.includes(opts.topic)) return false;
        return cfg.groups.every(g => g.key === skip || !F[g.key].length || gvals(g, it).some(v => F[g.key].includes(v)));
    };
    function compute() {
        const q = norm(query);
        const base = ITEMS.filter(it => passes(it));
        if (!q) return base;
        const score = (it) => { const fr = norm(it.fr), en = norm(it.en);
            if (fr === q || fr.replace(/^(le |la |les |l'|un |une |des |se |s')/, '') === q) return 0;
            if (fr.startsWith(q) || fr.includes(' ' + q)) return 1; if (en.includes(q)) return 2; if (fr.includes(q)) return 3; if (it.key.includes(q)) return 4; return 9; };
        return base.map(it => [score(it), it]).filter(x => x[0] < 9).sort((a, b) => a[0] - b[0] || a[1].n - b[1].n).map(x => x[1]);
    }
    function row(it) {
        const open = it.id === openId;
        return `<div class="be-item${open ? ' be-open' : ''}${known(it) ? ' be-done' : ''}" data-id="${esc(it.id)}" role="listitem"${it.exam ? ' style="background:#fffbeb;box-shadow:inset 4px 0 0 #fcd34d"' : ''}>
            <div class="be-top">
                <button type="button" class="be-chev" data-act="open" aria-expanded="${open}" aria-label="More about ${esc(it.fr)}">${ByEar.icons.CHEV}</button>
                <span class="be-num">${it.n}</span>
                <div class="be-w"><div class="be-word"><button type="button" class="be-spk main" data-act="say" aria-label="Hear ${esc(it.fr)}">${ByEar.icons.SPK}</button><span lang="fr">${esc(it.fr)}</span></div><span class="be-mean">${esc(it.en)}</span></div>
                <div class="be-tags">${it.tags.map(([c, t]) => c === 'lvl' ? `<span class="be-lvl">${esc(t)}</span>` : c === 'xb' ? `<span class="be-tag" style="background:#fef3c7;color:#92400e">${esc(t)}</span>` : `<span class="be-tag ${c}">${esc(t)}</span>`).join('')}</div>
                <div class="be-hook">${it.pic ? `<span class="be-pic" role="img" aria-label="Picture for ${esc(it.fr)}">${it.pic}</span>` : ''}${it.hooks.length ? `<button type="button" class="be-spk" data-act="hook" aria-label="Hear ${esc(cfg.hookName || 'the memory hook')}">${ByEar.icons.SPK}</button><span class="wl-hooks"${(it.hookLang || cfg.hookLang) ? ` lang="${it.hookLang || cfg.hookLang}"` : ''}>${it.hooks.map(h => `<span>${esc(h)}</span>`).join('')}</span>` : `<span class="be-empty">${cfg.hookLang ? '' : 'No hook needed'}</span>`}</div>
                <span class="wl-acts"><button type="button" class="wl-rev" data-act="review" aria-label="Add ${esc(it.fr)} to Review" title="Add to Review"${inReview(it) ? ' disabled' : ''}>${inReview(it) ? 'In Review' : 'Review'}</button>
                <button type="button" class="be-learn" data-act="learn" aria-pressed="${known(it)}" aria-label="I know ${esc(it.fr)}" title="I know it">${ByEar.icons.TICK}</button>${cfg.rowExtra ? cfg.rowExtra(it) : ''}</span>
            </div>
            <div class="be-detail"${open ? '' : ' hidden'}>${open ? `<div class="wl-detail">${it.detail}</div>` : ''}</div>
        </div>`;
    }
    function draw() {
        refreshKnown();   // ticks may have changed in Vocab or another list
        list = compute();
        R('list').innerHTML = list.length ? list.slice(0, shownN).map(row).join('') +
            (list.length > shownN ? `<button type="button" class="be-more" data-act="more">Show ${Math.min(60, list.length - shownN)} more of ${list.length.toLocaleString()} ${esc(noun)}</button>` : '')
            : `<p class="p-4 text-sm text-slate-500">Nothing matches. Try fewer filters or another spelling.</p>`;
        const nf = cfg.groups.reduce((n, g) => n + (F[g.key].length ? 1 : 0), 0) + (opts.hideLearned ? 1 : 0);
        R('badge').hidden = !nf; R('badge').textContent = nf;
        // Words shown that are in Review (or starred): one button takes them all out
        const sg = cfg.groups.find(g => g.key === 's'), inRev = list.filter(it => inReview(it) || (sg && gvals(sg, it).includes('learning')));
        R('count').innerHTML = `Showing <b>${list.length.toLocaleString()}</b> of ${ITEMS.length.toLocaleString()} ${esc(noun)}${nf || query || opts.topic ? ' <button type="button" data-r="clear">Clear search and filters</button>' : ''}` +
            (inRev.length ? ` <button type="button" data-r="unreview">Take ${inRev.length.toLocaleString()} out of Review</button>` : '');
        const u = R('unreview'); if (u) u.onclick = () => {
            if (!confirm(`Take ${inRev.length.toLocaleString()} ${inRev.length === 1 ? 'word' : 'words'} out of Review?\n\nThey go back to New. Words you ticked ✓ stay known.`)) return;
            WordBank.forget(inRev.map(word)); draw(); if (chipsUi) chipsUi.redraw();
            toast(`${inRev.length.toLocaleString()} taken out of Review`);
        };
        const c = R('clear'); if (c) c.onclick = () => { query = ''; R('q').value = ''; opts.topic = ''; R('topic').value = ''; cfg.groups.forEach(g => F[g.key] = []); opts.hideLearned = false; el.querySelector('[data-o="hideLearned"]').checked = false; save(); chipsUi.redraw(); shownN = 60; draw(); };
    }
    const save = () => { LocalStore.set(K + '_filters', F); LocalStore.set(K + '_play', opts); };

    R('list').addEventListener('click', (e) => {
        const a = e.target.closest('[data-act]');
        if (!a) {
            if (e.target.closest('.be-w') && !e.target.closest('button')) {
                const r = e.target.closest('.be-item');
                // Text selected in the row (dragging across the word to copy it): leave the row as it is
                const sel = window.getSelection && window.getSelection();
                if (r && sel && !sel.isCollapsed && r.contains(sel.anchorNode)) return;
                if (r) toggle(r.dataset.id);
            }
            return;
        }
        if (a.dataset.act === 'more') { shownN += 60; draw(); return; }
        const r = a.closest('.be-item'), it = r && ITEMS.find(x => x.id === r.dataset.id); if (!it) return;
        if (a.dataset.act === 'open') toggle(it.id);
        else if (a.dataset.act === 'say') ByEar.say(it.say, 'fr');
        else if (a.dataset.act === 'hook') ByEar.say(it.hooks.join(' '), it.hookLang || cfg.hookLang || 'en');
        else if (a.dataset.act === 'ex') ByEar.say(it.ex, 'fr');
        else if (a.dataset.act === 'learn') {
            const on = !known(it);
            WordBank.setKnown(word(it), on);
            a.setAttribute('aria-pressed', String(on)); r.classList.toggle('be-done', on);
            if (on && typeof Activity !== 'undefined') Activity.record();
        }
        else if (a.dataset.act === 'review') {
            WordBank.review(word(it));
            a.textContent = 'In Review'; a.disabled = true;
            toast(`${it.fr} is in Review: Vocab → Review`);
        }
    });
    function toast(t) { const tt = document.createElement('div'); tt.className = 'wl-toast'; tt.textContent = t; document.body.appendChild(tt); setTimeout(() => tt.remove(), 2200); }
    // Tapping a word picks where the Play list starts; while it plays, it jumps there.
    let fromId = null;
    const playLabel = () => { const k = fromId == null ? -1 : list.findIndex(x => x.id === fromId); return k > 0 ? `${MEDIA_ICON.play(16)} Play from ${k + 1}` : `${MEDIA_ICON.play(16)} Play list`; };
    function toggle(id) {
        openId = openId === id ? null : id; fromId = id; draw();
        if (ByEar.Player.current === player) { const k = player.items.findIndex(x => x.id === id); if (k >= 0) player.skip(k - player.i); }
        else R('play').innerHTML = playLabel();
    }
    let t = null;
    R('q').addEventListener('input', (e) => { clearTimeout(t); t = setTimeout(() => { query = e.target.value; shownN = 60; openId = null; draw(); }, 150); });
    R('topic').addEventListener('change', (e) => { opts.topic = e.target.value; save(); shownN = 60; draw(); if (chipsUi) chipsUi.redraw(); });
    R('fbtn').addEventListener('click', () => { const p = R('panel'); p.hidden = !p.hidden; R('fbtn').setAttribute('aria-expanded', String(!p.hidden)); });
    el.querySelectorAll('[data-o]').forEach(i => { i.checked = !!opts[i.dataset.o]; i.addEventListener('change', () => { opts[i.dataset.o] = i.checked; save(); if (i.dataset.o === 'hideLearned') { shownN = 60; draw(); } }); });
    R('rate').value = String(ByEar.rate());
    R('rate').addEventListener('change', (e) => ByEar.setRate(+e.target.value));

    const player = new ByEar.Player({
        steps: (it) => [[it.say, 'fr']].concat(opts.mean ? [[it.en, 'en']] : [], opts.hook && it.hooks.length ? [[it.hooks.join(' '), it.hookLang || cfg.hookLang || 'en']] : [], opts.ex && it.ex ? [[it.ex, 'fr']] : []),
        label: (it) => it.fr,
        onItem: (it, i) => {
            if (i >= shownN) { shownN = Math.ceil((i + 1) / 60) * 60; draw(); }
            el.querySelectorAll('.be-item.be-now').forEach(r => r.classList.remove('be-now'));
            const r = el.querySelector(`.be-item[data-id="${CSS.escape(it.id)}"]`);
            if (r) { r.classList.add('be-now'); r.scrollIntoView({ behavior: 'smooth', block: 'center' }); }
        },
        onDone: () => { el.querySelectorAll('.be-item.be-now').forEach(r => r.classList.remove('be-now')); fromId = player.items[player.i] ? player.items[player.i].id : fromId; R('play').innerHTML = playLabel(); }
    });
    R('play').addEventListener('click', () => {
        if (ByEar.Player.current === player) { player.stop(); return; }
        if (!list.length) return;
        const at = fromId != null ? Math.max(0, list.findIndex(x => x.id === fromId)) : 0;
        player.start(list, at); R('play').innerHTML = `${MEDIA_ICON.stop(16)} Stop`;
    });
    if (cfg.practise) R('practise').addEventListener('click', () => { if (list.length) cfg.practise(list); });
    R('copy').addEventListener('click', async () => {
        const q = ByEar.cell;
        const head = ['No.', 'French', 'Meaning', 'Tags', 'Memory hook'].concat(cfg.example ? ['Example', 'Example in English'] : []);
        const text = [head.map(q).join('\t')].concat(list.map(it => [it.n, q(it.fr), q(it.en), q(it.tags.map(x => x[1]).join(' · ')), q(it.hooks.join(' '))]
            .concat(cfg.example ? [q(it.ex || ''), q(it.exe || '')] : []).join('\t'))).join('\n');
        try { await navigator.clipboard.writeText(text); }
        catch (e) { const ta = document.createElement('textarea'); ta.value = text; ta.style.position = 'fixed'; ta.style.opacity = '0'; document.body.appendChild(ta); ta.select(); try { document.execCommand('copy'); } catch (x) {} ta.remove(); }
        const tt = document.createElement('div'); tt.className = 'wl-toast'; tt.textContent = `Copied ${list.length.toLocaleString()} ${noun}: paste into Excel or Sheets`; document.body.appendChild(tt); setTimeout(() => tt.remove(), 2200);
    });

    window.addEventListener('wordbank', () => { refreshKnown(); if (ITEMS.length) { if (chipsUi) chipsUi.redraw(); draw(); } });
    (cfg.load ? cfg.load() : ByEar.load(cfg.url)).then(json => {
        const p = cfg.prep ? cfg.prep(json) : json; ITEMS = p.items; TOPICS = p.topics || [];
        // ticks made before the shared word bank (this device only) move into it once
        const old = new Set(LocalStore.get(K + '_learned', []));
        WordBank.migrate(K + '_learned_moved', ITEMS.filter(it => old.has(it.id)).map(word));
        refreshKnown();
        R('topic').innerHTML = `<option value="">All topics (${TOPICS.length})</option>` + TOPICS.map(t => `<option value="${esc(t.id)}">${esc(t.name)}</option>`).join('');
        if (!TOPICS.some(t => t.id === opts.topic)) opts.topic = '';
        R('topic').value = opts.topic;
        R('topic').hidden = !TOPICS.length;   // a list without topics (e.g. one Speaking theme): no menu
        chipsUi = ByEar.chips(R('chips'), cfg.groups, F, (g, v) => { const G = cfg.groups.find(x => x.key === g); return ITEMS.filter(it => passes(it, g) && gvals(G, it).includes(v)).length; }, () => { save(); shownN = 60; draw(); });
        draw();
        if (cfg.onLoad) cfg.onLoad(ITEMS);
    }).catch(err => { R('count').textContent = err.message + ' Reload the page to try again.'; });
    return { stop: () => player.stop(), redraw: () => { if (ITEMS.length) { if (chipsUi) chipsUi.redraw(); draw(); } }, items: () => ITEMS };
}
const live = new Set();   // lists made by mountWords: their "Starred" filter follows ☆
window.addEventListener('starwords', () => {
    const S = LocalStore.get('star_words', {});
    live.forEach(x => { if (!x.el.isConnected) { live.delete(x); return; }
        x.list.items().forEach(it => { it.g.st = (S[it.id] || {}).on ? 'yes' : 'no'; }); x.list.redraw(); });
});
function mountWords(el, words, o) {
    o = o || {};
    const S = LocalStore.get('star_words', {});
    const ALL = (n) => n >= 5 ? 'core' : n >= 3 ? 'freq' : 'less', HERE = (n) => n >= 3 ? 'h3' : n === 2 ? 'h2' : 'h1';
    const groups = (o.here ? [{ key: 'h', label: `How often in ${o.here}`, items: [['h3', 'In 3+ answers'], ['h2', 'In 2 answers'], ['h1', 'In 1 answer']] }] : []).concat([
        { key: 'f', label: 'How often in all the sample answers', items: [['core', '🔥 Core (5+ answers)'], ['freq', 'Frequent (3–4)'], ['less', 'Less often (1–2)']] },
        { key: 'st', label: 'Starred', items: [['yes', '⭐ Starred'], ['no', 'Not starred']] }
    ]);
    const list = mount(el, {
        key: o.key || 'words_list', noun: 'words', hookLang: 'fr', hookName: 'the example sentence', compact: !!o.compact,
        placeholder: 'Search French or English', groups,
        load: () => ByEar.load('content/tcf/sample-words.json').catch(() => ({ w: [] })).then(j => {
            const all = new Map((j.w || []).map(r => [WordBank.key(r[0]), r])), seen = new Set();
            const rows = [];
            words.forEach((w, i) => { const id = WordBank.key(w.fr) || String(w.fr).toLowerCase(); if (!id || seen.has(id)) return; seen.add(id);
                const r = all.get(id); rows.push({ id, i, fr: w.fr, en: w.en, n: w.n || 1, ex: w.ex || (r && r[4]) || '', total: (r && r[5]) || w.n || 1 }); });
            if (o.here) rows.sort((a, b) => b.n - a.n || b.total - a.total || a.i - b.i);
            return { topics: [], items: rows.map((w, k) => {
                const f = ALL(w.total);
                return { id: w.id, n: k + 1, fr: w.fr, say: w.fr, en: w.en, hooks: w.ex ? [w.ex] : [], ex: '', exe: '', topics: [],
                    tags: [...(f === 'core' ? [['xb', '🔥 Core']] : f === 'freq' ? [['', 'Frequent']] : []), ...(o.here ? [['', `${w.n} answer${w.n === 1 ? '' : 's'} here`]] : [])],
                    g: Object.assign({ f, st: (S[w.id] || {}).on ? 'yes' : 'no' }, o.here ? { h: HERE(w.n) } : {}),
                    key: norm(w.fr + ' ' + w.en + ' ' + w.ex),
                    detail: `<div class="m">${o.here ? `In ${w.n} sample answer${w.n === 1 ? '' : 's'} of ${esc(o.here)} · ` : ''}In ${w.total} of all the sample answers (Speaking and Writing)</div>` };
            }) };
        }),
        practise: (items) => {
            LocalStore.set('vocab_mine_practise', { keys: items.map(it => it.id), title: `${o.title || 'Words'} · ${items.length} words`, at: Date.now() });
            location.href = 'vocab.html?topic=mine&step=practise';
        },
        rowExtra: (it) => window.StarWords ? StarWords.btn(it.fr, it.en, it.hooks[0] || '') : ''
    });
    live.add({ el, list });
    return list;
}
window.WordList = { mount, mountWords };
})();
