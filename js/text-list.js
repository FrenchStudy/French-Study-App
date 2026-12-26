// js/text-list.js - the Questions-style list for Reading and Listening (same layout as Speaking and Writing; styles: css/look.css).
// Levels A1–C2 · ✨ New · 🔀 Random · 📝 Paste · ⏱️ TCF test · Theme (the 70 themes, js/themes.js) · All / 📖 Ready / ✨ Mine ·
// progress · one list, all drawn into #q-controls. Beside an open text (#x-list): the same list, shorter.
//
//   const TL = TextList.mount({
//       page: 'reading', noun: 'texts', title: 'Texts', verb: 'read', testHref, testLabel, about: { A1: '…', … },
//       level: () => 'B2',                 // the level to start on
//       setLevel: (lv) => {},              // remember it / load that level's library
//       items: (lv) => [ { id, src: 'ready'|'mine'|'idea', title, line, meta, th, done: {score,total}|null, kind } ],
//       open: (item, cardEl) => {},        // open a text (or write the topic's text)
//       write: ({ subject, focus, level, th }) => Promise,   // ✨ New
//       paste: () => {},                   // My own text
//       showAll: () => {}                  // back to the list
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

    function mount(cfg) {
        const K = cfg.page + '_q';
        const S = Object.assign({ theme: 'all', src: 'all' }, store.get(K, {}));
        let lv = LEVELS.includes(cfg.level()) ? cfg.level() : 'A1', shown = 40, current = null;
        const save = () => store.set(K, { theme: S.theme, src: S.src });
        const $ = (id) => document.getElementById(id);

        const inLevel = () => cfg.items(lv);
        const inTheme = (l) => S.theme === 'all' ? l : l.filter(q => q.th === Number(S.theme));
        const inSrc = (l) => S.src === 'all' ? l : l.filter(q => S.src === 'ready' ? q.src !== 'mine' : q.src === S.src);
        const filtered = () => inSrc(inTheme(inLevel()));

        function pageHtml() {
            const all = inLevel(), th = inTheme(all);
            const by = {}; all.forEach(q => { if (q.th) by[q.th] = (by[q.th] || 0) + 1; });
            const ids = Object.keys(by).map(Number).sort((a, b) => a - b);
            if (S.theme !== 'all' && !by[S.theme]) ids.push(Number(S.theme));
            const n = (k) => th.filter(q => k === 'all' || (k === 'ready' ? q.src !== 'mine' : q.src === k)).length;
            const list = filtered(), did = list.filter(q => q.done).length;
            const pct = list.length ? Math.max(did ? 2 : 0, Math.round(did / list.length * 100)) : 0;
            const names = ids.map(id => [String(id), (themeOf(id) || {}).name, by[id] || 0]).filter(x => x[1]);
            const themeBtn = ([v, name, count]) => `<button type="button" class="nx-th" data-tl-th="${v}" aria-pressed="${String(S.theme) === v}"><span>${esc(name)}</span><span>${count}</span></button>`;
            const levelDone = (l) => { const x = cfg.items(l), d = x.filter(q => q.done).length; return d ? `${d} of ${x.length} ${cfg.verb}` : LEVEL_NAME[l]; };
            return `<div class="space-y-5">
                <div class="nx-tabs nx-tabs-6" role="tablist" aria-label="Level">${LEVELS.map(l => `<button type="button" role="tab" class="nx-tab" data-tl-level="${l}" aria-selected="${l === lv}"><b>${l}</b><span>${levelDone(l)}</span></button>`).join('')}</div>
                ${cfg.testHref ? `<a class="nx-card nx-split nx-testrow" href="${esc(cfg.testHref)}"><span class="min-w-0"><b class="block text-lg">Timed test</b><span class="text-slate-600">${esc(cfg.testLabel)}</span></span><span class="nx-start font-bold">Start</span></a>` : ''}
                <div>${cfg.about && cfg.about[lv] ? `<p>${esc(cfg.about[lv])}</p>` : ''}
                    <label class="lg:hidden block mt-3 font-semibold">Theme
                        <select data-tl-theme class="block w-full min-h-[48px] mt-1 px-3 text-base font-normal bg-white border border-slate-200 rounded-xl"><option value="all">All themes (${all.length})</option>
                            ${names.map(([v, name, c]) => `<option value="${v}" ${v === String(S.theme) ? 'selected' : ''}>${esc(name)} (${c})</option>`).join('')}</select></label></div>
                <div class="nx-side">
                    <aside class="nx-card" aria-label="Themes"><h2>Themes</h2>${themeBtn(['all', 'All themes', all.length])}${names.map(themeBtn).join('')}</aside>
                    <section class="nx-card nx-list" aria-label="${esc(cfg.title)}">
                        <div class="nx-list-top"><div class="nx-split"><h2>${esc(cfg.title)}</h2>${actsHtml()}</div>
                            <div class="nx-split"><div class="nx-chips" role="group" aria-label="Show">${[['all', 'All'], ['ready', 'Ready'], ['mine', 'Mine']].map(([k, label]) =>
                                `<button type="button" class="nx-chip" data-tl-src="${k}" aria-pressed="${k === S.src}">${label} <span>${n(k)}</span></button>`).join('')}</div>
                            <div class="nx-prog"><div><div style="width:${pct}%"></div></div><span>${did} of ${list.length} ${esc(cfg.verb)}</span></div></div></div>
                        <div id="q-list">${listHtml()}</div>
                    </section>
                </div>
            </div>`;
        }
        const one = cfg.noun.replace(/s$/, '');
        const actsHtml = () => `<div class="nx-acts">
            <button type="button" class="nx-btn nx-line" data-tl-act="random">Random</button>
            <button type="button" class="nx-btn nx-line" data-tl-act="paste">My own text</button>
            <button type="button" class="nx-btn nx-line" data-tl-act="new">New ${esc(one)}</button></div>`;
        // One text, one row: its title, what it is, and your score
        function rowHtml(q, next) {
            const t = themeOf(q.th), what = [q.src === 'mine' ? (q.kind || 'Yours') + ', yours' : q.src === 'idea' ? 'New' : q.kind || 'Text', t && t.name].filter(Boolean).join(' · ');
            return `<a href="${esc(cfg.page)}.html${q.src === 'idea' ? '' : '?text=' + encodeURIComponent(q.id)}" data-tl-open="${esc(q.id)}" ${q.id === current ? 'aria-current="true"' : ''} class="nx-q${next || q.id === current ? ' nx-up' : ''}">
                <span class="min-w-0"><span ${q.src === 'idea' ? '' : 'lang="fr"'} class="nx-q-t">${esc(q.title)}</span>
                ${q.line && !current ? `<span ${q.src === 'idea' ? '' : 'lang="fr"'} class="nx-q-l">${esc(q.line)}</span>` : ''}
                <small>${current ? '' : esc(what) + (q.meta ? ' · ' : '')}<span data-topic-meta>${esc(q.meta || '')}</span></small></span>
                <span class="nx-q-r">${q.done ? `${q.done.score}/${q.done.total} <span style="color:var(--nx-green)">✓</span>` : next ? '<span class="nx-start">Start</span>' : current ? '' : '<i>To do</i>'}</span>
            </a>`;
        }
        function listHtml() {
            const list = filtered(), first = current ? null : list.find(q => !q.done);
            if (!list.length) return `<p class="text-slate-500 p-4 border-t border-slate-200">${S.src === 'mine' ? `The ${esc(cfg.noun)} you make with “New ${esc(one)}” or “My own text” appear here.` : `Nothing here yet. Try another theme or level, or tap New ${esc(one)}.`}</p>`;
            return list.slice(0, shown).map(q => rowHtml(q, q === first)).join('')
                + (list.length > shown ? `<button type="button" data-tl-more class="w-full min-h-[56px] border-t border-slate-200 font-semibold hover:bg-indigo-50">Show more (${list.length - shown} left)</button>` : '');
        }
        function render() {
            current = null;
            if ($('q-controls')) $('q-controls').innerHTML = pageHtml();
        }
        // Beside an open text: a few texts of the same list, starting near this one, and the timed test
        function side(id) {
            current = id;
            if (!$('x-list')) return;
            const list = filtered(), at = Math.max(0, list.findIndex(q => q.id === id)), from = Math.max(0, Math.min(at - 1, list.length - 6));
            $('x-list').innerHTML = `<section class="nx-card nx-list"><div class="nx-list-top"><h2>${esc(cfg.title)}, ${lv}</h2></div>${list.slice(from, from + 6).map(q => rowHtml(q)).join('')}
                    <div class="p-4 border-t border-slate-200 space-y-3"><button type="button" class="nx-btn nx-line w-full" data-tl-all>Show all (${list.length})</button>${actsHtml()}</div></section>
                ${cfg.testHref ? `<a class="nx-greenbox" href="${esc(cfg.testHref)}"><b>Timed test</b><span>${esc(cfg.testLabel)}</span><span class="nx-btn nx-yellow">Start a test</span></a>` : ''}`;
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
                    <div><h2 id="tl-new-title" class="text-lg font-black text-slate-900"></h2><p class="text-sm text-slate-500 mt-1">It is saved to your list (Mine), so you can come back to it.</p></div>
                    <div class="space-y-2"><p class="font-semibold">About</p>
                        <div id="tl-new-about" class="nx-chips"></div>
                        <input id="tl-new-own" type="text" maxlength="120" placeholder="…or type your own subject" class="w-full min-h-[44px] px-3 text-base border border-slate-200 rounded-xl">
                        <p id="tl-new-note" class="text-sm text-slate-500"></p></div>
                    <div class="space-y-2"><p class="font-semibold">Level</p><div id="tl-new-level" class="flex flex-wrap gap-2"></div></div>
                    <div class="flex flex-wrap gap-2">
                        <button id="tl-new-go" type="button" class="nx-btn nx-yellow disabled:opacity-50">Write it</button>
                        <button type="button" data-tl-close class="nx-btn nx-line">Cancel</button>
                    </div>
                    <p id="tl-new-error" class="hidden text-sm text-rose-700"></p>
                </div>
            </div>`);
        const lessons = () => { const R = typeof RecentLessons !== 'undefined' ? RecentLessons : { list: () => [] }; return { vocab: R.list('vocab')[0] || null, grammar: R.list('grammar')[0] || null }; };
        function drawNew() {
            const th = S.theme !== 'all' ? themeOf(S.theme) : null, L = lessons(), own = $('tl-new-own').value.trim();
            if (ns.about === 'theme' && !th) ns.about = 'any';
            if (ns.about === 'lessons' && !L.vocab && !L.grammar) ns.about = th ? 'theme' : 'any';
            $('tl-new-title').textContent = `New ${cfg.noun.replace(/s$/, '')}`;
            const chip = (k, label) => `<button type="button" class="nx-chip" data-tl-about="${k}" aria-pressed="${!own && ns.about === k}">${label}</button>`;
            $('tl-new-about').innerHTML = (th ? chip('theme', esc(th.name)) : '') + chip('any', 'Any theme') + ((L.vocab || L.grammar) ? chip('lessons', 'My lessons') : '');
            $('tl-new-note').textContent = own ? 'Your own subject.' : ns.about === 'lessons' ? `Uses words from ${[L.vocab && L.vocab.title, L.grammar && L.grammar.title].filter(Boolean).join(' and ')}.`
                : ns.about === 'theme' ? 'The theme chosen in the list. The AI picks a precise situation inside it.' : 'A theme picked at random; the AI picks a precise situation inside it.';
            $('tl-new-level').innerHTML = LEVELS.map(l => `<button type="button" class="nx-chip" data-tl-newlv="${l}" aria-pressed="${l === ns.level}">${l}</button>`).join('');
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
            btn.disabled = true; btn.textContent = 'The AI is writing…'; $('tl-new-error').classList.add('hidden');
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
            const thb = e.target.closest('[data-tl-th]');
            if (thb) { S.theme = thb.dataset.tlTh; refresh(); return; }
            if (e.target.closest('[data-tl-all]')) { cfg.showAll(); return; }
            const s = e.target.closest('[data-tl-src]');
            if (s) { S.src = s.dataset.tlSrc; refresh(); return; }
            if (e.target.closest('[data-tl-more]')) { shown += 40; $('q-list').innerHTML = listHtml(); return; }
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
