// js/text-list.js - the Questions-style list for Reading and Listening (same layout as Speaking and Writing).
// Levels A1–C2 · ✨ New · 🔀 Random · 📝 Paste · ⏱️ TCF test · Theme (the 70 themes, js/themes.js) · All / 📖 Ready / ✨ Mine ·
// progress · one list. On a laptop the controls and the list stay beside the open text (#x-controls, #x-list).
//
//   const TL = TextList.mount({
//       page: 'reading', noun: 'texts', verb: 'read', testHref, testLabel, about: { A1: '…', … },
//       level: () => 'B2',                 // the level to start on
//       setLevel: (lv) => {},              // remember it / load that level's library
//       items: (lv) => [ { id, src: 'ready'|'mine'|'idea', title, line, meta, th, done: {score,total}|null, kind } ],
//       open: (item, cardEl) => {},        // open a text (or write the topic's text)
//       write: ({ subject, focus, level, th }) => Promise,   // ✨ New
//       paste: () => {}                    // 📝 Paste
//   });
//   TL.render() (the list page) · TL.side(currentId) (beside an open text) · TL.refresh()
window.TextList = (function () {
    const esc = (s) => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
    const LEVELS = ['A1', 'A2', 'B1', 'B2', 'C1', 'C2'];
    const LEVEL_NAME = { A1: 'Beginner', A2: 'Elementary', B1: 'Intermediate', B2: 'Upper int.', C1: 'Advanced', C2: 'Mastery' };
    const store = {
        get(k, d) { try { const v = localStorage.getItem(k); return v == null ? d : JSON.parse(v); } catch (e) { return d; } },
        set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
    };
    const themeOf = (n) => (window.themeById && window.themeById(Number(n))) || null;
    // Themes the ✨ New « Any theme » picks from: the subject themes (not the grammar-like topics or the verb groups)
    const ANY = () => (window.THEMES || []).filter(t => t.kind !== 'verbs' && ![2, 3, 4, 5, 6, 7, 14, 16, 17, 30, 53, 55].includes(t.id)).map(t => t.id);

    const CSS = `
.tl-bar{display:flex;flex-direction:column;gap:10px}
.tl-levels{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
.tl-level{min-height:56px;padding:6px 4px;border-radius:14px;border:2px solid #e2e8f0;background:#fff;color:#334155;text-align:center;line-height:1.15;cursor:pointer}
.tl-level b{display:block;font-size:18px}.tl-level span{display:block;font-size:12px;font-weight:600;opacity:.85}
.tl-level[aria-selected="true"]{border-color:#4f46e5;background:#4f46e5;color:#fff}
.tl-acts{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
.tl-act{min-height:48px;padding:0 12px;border-radius:12px;border:1px solid #e2e8f0;background:#fff;color:#0f172a;font-size:16px;font-weight:700;white-space:nowrap;cursor:pointer;display:inline-flex;align-items:center;justify-content:center}
.tl-act:hover{border-color:#a5b4fc}.tl-new{background:#4f46e5;border-color:#4f46e5;color:#fff;font-weight:800}.tl-new:hover{background:#4338ca}
.tl-test{min-height:48px;display:flex;align-items:center;justify-content:space-between;gap:8px;padding:0 14px;background:#fffbeb;border:1px solid #fcd34d;border-radius:14px;color:#78350f;font-size:16px;font-weight:700}
.tl-row{display:flex;flex-direction:column;gap:10px}
.tl-chips{display:flex;flex-wrap:wrap;gap:6px}
.tl-chip{min-height:40px;padding:0 12px;border-radius:999px;border:1px solid #cbd5e1;background:#fff;color:#334155;font-size:14px;font-weight:700;cursor:pointer}
.tl-chip span{font-weight:600;opacity:.75}.tl-chip[aria-pressed="true"]{background:#0f172a;border-color:#0f172a;color:#fff}
.tl-prog{display:flex;align-items:center;gap:10px}.tl-prog>div{flex:1;height:8px;background:#e2e8f0;border-radius:99px;overflow:hidden}
.tl-prog>div>div{height:100%;background:#10b981;border-radius:99px}
.tl-card[aria-current="true"]{border-color:#6366f1;background:#eef2ff;box-shadow:inset 0 0 0 1px #6366f1}
.tl-idea{border-style:dashed!important}
.tl-wide,.tl-side{display:none}
.tl-sheet-lv{min-width:52px;min-height:44px;border-radius:12px;border:1px solid #cbd5e1;background:#fff;font-weight:800;cursor:pointer}
.tl-sheet-lv[aria-pressed="true"]{background:#4f46e5;border-color:#4f46e5;color:#fff}
@media (min-width:1024px){
 .tl-bar{flex-direction:row;align-items:center;justify-content:space-between}
 .tl-levels{display:flex;gap:6px}.tl-level{min-width:84px;min-height:52px}
 .tl-acts{display:flex}
 .tl-row{flex-direction:row;align-items:center;flex-wrap:wrap}.tl-row select{width:260px}.tl-chips{flex-wrap:nowrap}.tl-prog{margin-left:auto;width:260px}
 .tl-wide{display:block}
 .tl-split{display:grid;grid-template-columns:26rem minmax(0,1fr);gap:24px;align-items:start}
 .tl-side{display:block;position:sticky;top:1rem;max-height:calc(100vh - 10rem);overflow-y:auto;padding:2px}
 .tl-test.tl-inline{display:none}
}`;

    function mount(cfg) {
        if (!document.getElementById('tl-css')) { const st = document.createElement('style'); st.id = 'tl-css'; st.textContent = CSS; document.head.appendChild(st); }
        const K = cfg.page + '_q';
        const S = Object.assign({ theme: 'all', src: 'all' }, store.get(K, {}));
        let lv = LEVELS.includes(cfg.level()) ? cfg.level() : 'A1', shown = 40, current = null;
        const save = () => store.set(K, { theme: S.theme, src: S.src });
        const $ = (id) => document.getElementById(id);

        const inLevel = () => cfg.items(lv);
        const inTheme = (l) => S.theme === 'all' ? l : l.filter(q => q.th === Number(S.theme));
        const inSrc = (l) => S.src === 'all' ? l : l.filter(q => S.src === 'ready' ? q.src !== 'mine' : q.src === S.src);
        const filtered = () => inSrc(inTheme(inLevel()));

        function controlsHtml(wide) {
            const all = inLevel(), th = inTheme(all);
            const by = {}; all.forEach(q => { if (q.th) by[q.th] = (by[q.th] || 0) + 1; });
            const ids = Object.keys(by).map(Number).sort((a, b) => a - b);
            if (S.theme !== 'all' && !by[S.theme]) ids.push(Number(S.theme));
            const n = (k) => th.filter(q => k === 'all' || (k === 'ready' ? q.src !== 'mine' : q.src === k)).length;
            const list = filtered(), did = list.filter(q => q.done).length;
            const pct = list.length ? Math.max(did ? 2 : 0, Math.round(did / list.length * 100)) : 0;
            const levelDone = (l) => { const x = cfg.items(l); return `${x.filter(q => q.done).length}/${x.length}`; };
            return `<div class="space-y-3">
                ${cfg.testHref ? `<a class="tl-test tl-inline" href="${esc(cfg.testHref)}"><span>${esc(cfg.testLabel)}</span><span aria-hidden="true">→</span></a>` : ''}
                <div class="tl-bar">
                    <div class="tl-levels" role="tablist" aria-label="Level">${LEVELS.map(l => `<button type="button" role="tab" class="tl-level" data-tl-level="${l}" aria-selected="${l === lv}"><b>${l}</b><span>${wide ? levelDone(l) : LEVEL_NAME[l]}</span></button>`).join('')}</div>
                    <div class="tl-acts">
                        <button type="button" class="tl-act tl-new" data-tl-act="new">✨ New</button>
                        <button type="button" class="tl-act" data-tl-act="random">🔀 Random</button>
                        <button type="button" class="tl-act" data-tl-act="paste">📝 Paste</button>
                        ${cfg.testHref ? `<a class="tl-act tl-wide" style="color:#78350f;background:#fffbeb;border-color:#fcd34d;line-height:46px" href="${esc(cfg.testHref)}">⏱️ TCF test</a>` : ''}
                    </div>
                </div>
                ${cfg.about && cfg.about[lv] ? `<p class="text-sm text-slate-600">${esc(cfg.about[lv])}</p>` : ''}
                <div class="tl-row">
                    <label class="flex flex-col sm:flex-row sm:items-center gap-1 sm:gap-2"><span class="text-xs font-bold uppercase tracking-wide text-slate-500">Theme</span>
                        <select data-tl-theme aria-label="Theme" class="min-h-[44px] w-full sm:w-auto px-3 text-base bg-white border border-slate-200 rounded-xl">
                            <option value="all">All themes</option>
                            ${ids.map(id => { const t = themeOf(id); return t ? `<option value="${id}" ${String(id) === String(S.theme) ? 'selected' : ''}>${id}. ${t.e} ${esc(t.name)} (${by[id] || 0})</option>` : ''; }).join('')}
                        </select></label>
                    <div class="tl-chips" role="group" aria-label="Show">${[['all', 'All'], ['ready', '📖 Ready'], ['mine', '✨ Mine']].map(([k, label]) =>
                        `<button type="button" class="tl-chip" data-tl-src="${k}" aria-pressed="${k === S.src}">${label} <span>${n(k)}</span></button>`).join('')}</div>
                    <div class="tl-prog"><div><div style="width:${pct}%"></div></div><span class="text-sm font-semibold text-slate-600 whitespace-nowrap">${did} of ${list.length} ${esc(cfg.verb)}</span></div>
                </div>
            </div>`;
        }
        function cardHtml(q) {
            const t = themeOf(q.th), tn = t ? `${t.e} ${t.name}` : '';
            const badge = q.src === 'mine' ? `<span class="text-xs font-bold text-violet-700 bg-violet-50 px-2 py-0.5 rounded-full">✨ ${esc(q.kind || 'Yours')}${tn ? ' · ' + esc(tn) : ''}</span>`
                : q.src === 'idea' ? `<span class="text-xs font-bold text-slate-700 bg-slate-100 px-2 py-0.5 rounded-full">💡 New${tn ? ' · ' + esc(tn) : ''}</span>`
                : `<span class="text-xs font-bold text-indigo-700 bg-indigo-50 px-2 py-0.5 rounded-full">📖 ${esc(q.kind || 'Text')}${tn ? ' · ' + esc(tn) : ''}</span>`;
            const done = q.done ? `<span class="shrink-0 text-xs font-bold text-emerald-700 bg-emerald-50 px-2 py-0.5 rounded-full">✓ ${q.done.score}/${q.done.total}</span>` : '';
            return `<a href="${esc(cfg.page)}.html${q.src === 'idea' ? '' : '?text=' + encodeURIComponent(q.id)}" data-tl-open="${esc(q.id)}" ${q.id === current ? 'aria-current="true"' : ''}
                class="tl-card ${q.src === 'idea' ? 'tl-idea ' : ''}group flex flex-col gap-1.5 bg-white border border-slate-200 hover:border-indigo-400 hover:shadow-md transition rounded-2xl p-4">
                <span class="flex items-center justify-between gap-2">${badge}${done}</span>
                <span ${q.src === 'idea' ? '' : 'lang="fr"'} class="font-bold text-slate-900 leading-snug group-hover:text-indigo-700">${esc(q.title)}</span>
                ${q.line ? `<span class="text-sm text-slate-600 leading-snug line-clamp-2">${esc(q.line)}</span>` : ''}
                <span data-topic-meta class="text-xs font-semibold text-slate-500">${esc(q.meta || '')}</span>
            </a>`;
        }
        function listHtml() {
            const list = filtered();
            if (!list.length) return `<p class="text-sm text-slate-500 bg-white border border-slate-200 rounded-2xl p-4">${S.src === 'mine' ? `The ${esc(cfg.noun)} you make with ✨ New or 📝 Paste appear here.` : `Nothing here yet. Try another theme or level, or ✨ New.`}</p>`;
            return list.slice(0, shown).map(cardHtml).join('')
                + (list.length > shown ? `<button type="button" data-tl-more class="w-full min-h-[48px] bg-white border border-slate-200 hover:border-indigo-300 rounded-xl font-semibold">Show more (${list.length - shown} left)</button>` : '');
        }
        function render() {
            current = null;
            if ($('q-controls')) $('q-controls').innerHTML = controlsHtml(false);
            if ($('q-list')) $('q-list').innerHTML = `<div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3">${listHtml()}</div>`;
        }
        function side(id) {
            current = id;
            if ($('x-controls')) $('x-controls').innerHTML = controlsHtml(true);
            if ($('x-list')) {
                $('x-list').innerHTML = listHtml();
                const cur = $('x-list').querySelector('[aria-current="true"]');
                if (cur) $('x-list').scrollTop = cur.offsetTop - $('x-list').offsetTop - 80;
            }
        }
        const refresh = () => { shown = 40; save(); if (current) side(current); else render(); };
        function random() {
            const list = filtered(), fresh = list.filter(q => !q.done && q.id !== current);
            const pool = fresh.length ? fresh : list;
            if (pool.length) cfg.open(pool[Math.floor(Math.random() * pool.length)], null);
        }

        // ---------- ✨ New: the AI writes a text at the chosen level, on the list's theme, any theme or your lessons ----------
        const ns = { about: 'theme', level: lv };
        document.body.insertAdjacentHTML('beforeend', `
            <div id="tl-new" class="hidden fixed inset-0 z-[60] flex items-end sm:items-start justify-center sm:pt-20 bg-slate-900/40" role="dialog" aria-modal="true" aria-labelledby="tl-new-title">
                <div class="w-full sm:max-w-lg bg-white rounded-t-2xl sm:rounded-2xl p-5 space-y-4 max-h-[90vh] overflow-y-auto shadow-xl">
                    <div><h2 id="tl-new-title" class="text-lg font-black text-slate-900"></h2><p class="text-sm text-slate-500 mt-1">It is saved to your list (✨ Mine), so you can come back to it.</p></div>
                    <div class="space-y-2"><p class="text-xs font-bold uppercase tracking-wide text-slate-500">About</p>
                        <div id="tl-new-about" class="tl-chips"></div>
                        <input id="tl-new-own" type="text" maxlength="120" placeholder="…or type your own subject" class="w-full min-h-[44px] px-3 text-base border border-slate-200 rounded-xl">
                        <p id="tl-new-note" class="text-xs text-slate-500"></p></div>
                    <div class="space-y-2"><p class="text-xs font-bold uppercase tracking-wide text-slate-500">Level</p><div id="tl-new-level" class="flex flex-wrap gap-2"></div></div>
                    <div class="flex flex-wrap gap-2">
                        <button id="tl-new-go" type="button" class="min-h-[48px] px-5 bg-indigo-600 hover:bg-indigo-700 disabled:opacity-50 text-white font-bold rounded-xl">✨ Write it</button>
                        <button type="button" data-tl-close class="min-h-[48px] px-4 bg-white border border-slate-200 font-semibold rounded-xl">Cancel</button>
                    </div>
                    <p id="tl-new-error" class="hidden text-sm text-rose-700"></p>
                </div>
            </div>`);
        const lessons = () => { const R = typeof RecentLessons !== 'undefined' ? RecentLessons : { list: () => [] }; return { vocab: R.list('vocab')[0] || null, grammar: R.list('grammar')[0] || null }; };
        function drawNew() {
            const th = S.theme !== 'all' ? themeOf(S.theme) : null, L = lessons(), own = $('tl-new-own').value.trim();
            if (ns.about === 'theme' && !th) ns.about = 'any';
            if (ns.about === 'lessons' && !L.vocab && !L.grammar) ns.about = th ? 'theme' : 'any';
            $('tl-new-title').textContent = `✨ New ${cfg.noun.replace(/s$/, '')}`;
            const chip = (k, label) => `<button type="button" class="tl-chip" data-tl-about="${k}" aria-pressed="${!own && ns.about === k}">${label}</button>`;
            $('tl-new-about').innerHTML = (th ? chip('theme', `${th.e} ${esc(th.name)}`) : '') + chip('any', '🎲 Any theme') + ((L.vocab || L.grammar) ? chip('lessons', '📚 My lessons') : '');
            $('tl-new-note').textContent = own ? 'Your own subject.' : ns.about === 'lessons' ? `Uses words from ${[L.vocab && L.vocab.title, L.grammar && L.grammar.title].filter(Boolean).join(' and ')}.`
                : ns.about === 'theme' ? 'The theme chosen in the list. The AI picks a precise situation inside it.' : 'A theme picked at random; the AI picks a precise situation inside it.';
            $('tl-new-level').innerHTML = LEVELS.map(l => `<button type="button" class="tl-sheet-lv" data-tl-newlv="${l}" aria-pressed="${l === ns.level}">${l}</button>`).join('');
        }
        function openNew() { ns.level = lv; $('tl-new-own').value = ''; $('tl-new-error').classList.add('hidden'); drawNew(); $('tl-new').classList.remove('hidden'); }
        const closeNew = () => $('tl-new').classList.add('hidden');
        async function writeNew() {
            const own = $('tl-new-own').value.trim(), L = lessons();
            let subject, focus = null, th = 0;
            if (own) { subject = own; th = Number(S.theme) || 0; }
            else if (ns.about === 'lessons') {
                subject = L.vocab ? L.vocab.title : 'everyday life'; th = L.vocab && L.vocab.n ? Number(L.vocab.n) : 0;
                focus = { words: L.vocab ? L.vocab.words || [] : [], grammar: L.grammar ? `${L.grammar.title}${L.grammar.rule ? ' (' + L.grammar.rule + ')' : ''}` : '' };
            } else {
                th = ns.about === 'theme' ? Number(S.theme) : 0;
                if (!th) { const a = ANY(); th = a[Math.floor(Math.random() * a.length)] || 26; }
                subject = (themeOf(th) || { name: 'everyday life' }).name;
                focus = { note: 'Choose the exact topic yourself, inside this area: something specific and interesting, not the obvious one.' };
            }
            const btn = $('tl-new-go'), label = btn.textContent;
            btn.disabled = true; btn.textContent = '✨ The AI is writing…'; $('tl-new-error').classList.add('hidden');
            try { await cfg.write({ subject, focus, level: ns.level, th }); closeNew(); }
            catch (err) { $('tl-new-error').textContent = err.message || String(err); $('tl-new-error').classList.remove('hidden'); }
            finally { btn.disabled = false; btn.textContent = label; }
        }

        // ---------- Events ----------
        document.addEventListener('click', (e) => {
            const o = e.target.closest('[data-tl-open]');
            if (o && !e.metaKey && !e.ctrlKey) { e.preventDefault(); const q = cfg.items(lv).find(x => x.id === o.dataset.tlOpen); if (q) cfg.open(q, o); return; }
            const l = e.target.closest('[data-tl-level]');
            if (l) { lv = l.dataset.tlLevel; S.theme = 'all'; cfg.setLevel(lv); refresh(); return; }
            const s = e.target.closest('[data-tl-src]');
            if (s) { S.src = s.dataset.tlSrc; refresh(); return; }
            if (e.target.closest('[data-tl-more]')) { shown += 40; if (current) side(current); else render(); return; }
            const a = e.target.closest('[data-tl-act]');
            if (a) { const k = a.dataset.tlAct; if (k === 'new') openNew(); else if (k === 'paste') cfg.paste(); else random(); return; }
            const ab = e.target.closest('[data-tl-about]');
            if (ab) { ns.about = ab.dataset.tlAbout; $('tl-new-own').value = ''; drawNew(); return; }
            const nl = e.target.closest('[data-tl-newlv]');
            if (nl) { ns.level = nl.dataset.tlNewlv; drawNew(); return; }
            if (e.target.closest('[data-tl-close]') || e.target.id === 'tl-new') { closeNew(); return; }
        });
        document.addEventListener('change', (e) => { if (e.target.matches('[data-tl-theme]')) { S.theme = e.target.value; refresh(); } });
        document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && !$('tl-new').classList.contains('hidden')) closeNew(); });
        $('tl-new-own').addEventListener('input', drawNew);
        $('tl-new-go').addEventListener('click', writeNew);

        return { render, side, refresh, level: () => lv, setLevel: (l) => { if (LEVELS.includes(l)) { lv = l; cfg.setLevel(l); } } };
    }
    return { mount };
})();
