// js/lesson-kit.js - the Grammar course (lesson.html) and the hands-on lessons used by Vocab topics.
// Needs: js/ai.js (escapeHtml, speakFrench), js/conjugate.js, js/lessons-data.js,
// and js/lessons-index.js (theme titles for "See also" links).
//
// The Grammar course is the 78 grammar lessons plus the 44 verb (conjugation) lessons:
// a verb lesson that teaches the same thing as a grammar lesson is shown inside it ("Verb forms"),
// the others are their own lessons (id "v6"), placed where they belong in each level.
//
// LessonKit.mount(rootElement, {
//     section: 'grammar',
//     pagePath: 'lesson.html', param: 'g',   // deep link: lesson.html?g=33
//     keepParams: { tab: 'lessons' },         // extra URL params to keep (optional)
//     intro: '<p>…</p>',                     // HTML shown above the list (optional)
//     onViewChange: (isLessonOpen) => {}      // e.g. hide the page's own tabs (optional)
// }) -> { open(id, push), showList(push), route(params) }

window.currentPracticeTarget = '';   // used by the clock and weather widgets in two interactive lessons

const LessonKit = (function () {
    const db = window.mySupabase;
    const C = window.Conjugator;
    const L = window.LESSONS || { grammar: {}, grammarLevels: [], conjugation: {}, conjugationLevels: [] };

    // Interactive lessons (hand-built pages in content/)
    const INTERACTIVE = [
        { id: 'lalphabet', emoji: '🔤', title: "L'alphabet", blurb: 'The alphabet and spelling out loud.', level: 'A1', path: 'content/vocab/lalphabet.html' },
        { id: 'nationalites', emoji: '🌍', title: 'Les nationalités', blurb: 'Countries and nationalities.', level: 'A1', path: 'content/vocab/nationalites.html', theme: 10, grammar: [2], widget: 'nationalites' },
        { id: 'professions', emoji: '👩‍⚕️', title: 'Les professions', blurb: 'Jobs, with and without an article.', level: 'A1', path: 'content/vocab/professions.html', theme: 11, grammar: [11] },
        { id: 'lheure-prix', emoji: '⏰', title: "L'heure et les prix", blurb: 'Telling the time and prices, with a practice clock.', level: 'A1', path: 'content/vocab/lheure-prix.html', theme: 6, widget: 'clock' },
        { id: 'meteo-date-jours', emoji: '⛅', title: 'Météo, date et jours', blurb: 'Dates, weather, temperature and seasons, with a forecast builder and a quiz.', level: 'A1', path: 'content/vocab/meteo-date-jours.html', theme: 8, widget: 'meteo' },
        { id: 'loisirs-hobbies', emoji: '⚽', title: 'Les loisirs', blurb: 'Hobbies and free time.', level: 'A1', path: 'content/vocab/loisirs-hobbies.html', theme: 26 },
        { id: 'contraires', emoji: '↔️', title: 'Les contraires', blurb: '31 everyday opposites with pictures, feminine forms and BAGS.', level: 'A1', path: 'content/vocab/contraires.html', theme: 16, page1: 'Opposites' },
        // Grammar practice pages, shown inside their grammar topics
        { id: 'articles-definis-indefinis-partitifs', emoji: '📰', title: 'Les articles', blurb: 'le, un, du: definite, indefinite and partitive.', level: 'A1', path: 'content/grammar/articles-definis-indefinis-partitifs.html', embedIn: [2] },
        { id: 'prepositions-temps-lieu', emoji: '📍', title: 'Prépositions de temps et de lieu', blurb: 'à, en, dans, depuis, pendant...', level: 'A2', path: 'content/grammar/prepositions-temps-lieu.html', embedIn: [10, 28] }
    ];
    const VOCAB_LESSONS = INTERACTIVE.filter(x => !x.embedIn);
    // A lesson with page1 is its Vocab topic's first tab (named page1), in place of a palace or tool; the Words tab then shows the words only
    window.VocabTools = window.VocabTools || {};
    INTERACTIVE.filter(x => x.page1 && x.theme).forEach(x => {
        window.VocabTools[x.theme] = { name: x.page1, next: `See the ${x.page1.toLowerCase()}`,
            mount: (el) => { el.innerHTML = `<div class="lk-root text-base" data-interactive="${x.id}"><p class="text-sm text-indigo-600 animate-pulse">Loading…</p></div>`; loadInteractive(el); } };
    });

    // ---------- The Grammar course ----------
    // Verb lessons merged into the grammar lesson that teaches the same thing
    const MERGE = { 5: [4, 5], 13: [9], 14: [8], 15: [11, 12], 16: [13], 17: [15], 18: [7], 23: [14], 24: [16],
        32: [19], 33: [18], 35: [21], 36: [24], 39: [23], 40: [22], 42: [20], 45: [31], 47: [27], 48: [26],
        49: [28], 50: [30], 52: [32], 59: [29] };
    // Teaching order per level: numbers are grammar lessons, "vN" are verb lessons of their own.
    // Inside each level, related topics sit together: articles and places, then pronouns, then verbs, then sentences.
    const ORDER = [
        [1, 2, 10, 4, 29, 9, 'v1', 11, 5, 13, 14, 8, 6, 7],
        [19, 20, 31, 30, 21, 22, 24, 'v10', 15, 18, 16, 17, 23, 'v17', 28, 25, 26],
        [43, 44, 37, 45, 38, 36, 32, 42, 33, 34, 35, 'v25', 40, 39, 41, 46],
        [48, 49, 60, 47, 53, 54, 50, 58, 52, 59, 51, 55, 56, 57, 'v33'],
        ['v34', 'v35', 'v39', 67, 68, 'v36', 'v37', 'v38', 'v40', 64, 65, 61, 69, 70],
        ['v41', 'v42', 'v43', 71, 72, 73, 74, 75, 76, 'v44', 78]
    ];
    // Lessons folded into one (Nov 2026): 2 holds 27 (countries and cities) and 3 (partitive); v1 holds v2 (aller, faire),
    // v3 (modals) and v6 (key irregular verbs). Their content is rewritten as one lesson in lessons-data.js.
    const VERB_INTO = { v2: 'v1', v3: 'v1', v6: 'v1' };
    // C1 lessons that repeated a B2 one now live inside it, as its "Going further" part
    const MERGED_INTO = { 62: 55, 63: 51, 66: 57, 77: 69, 27: 2, 3: 2, 12: 'v1' };   // 77 (Quebec French) was removed: the app teaches France French
    const COURSE_LEVELS = ORDER.map((ids, i) => [(L.grammarLevels[i] || [`Level ${i + 1}`])[0], ids]);
    const COURSE_IDS = ORDER.flat();
    const isVerbId = (id) => typeof id === 'string' && /^v\d+$/.test(id);
    // Where each old conjugation lesson now lives
    const CONJ_HOME = {};
    Object.entries(MERGE).forEach(([g, cs]) => cs.forEach(c => { CONJ_HOME[c] = Number(g); }));
    COURSE_IDS.filter(isVerbId).forEach(id => { CONJ_HOME[Number(id.slice(1))] = id; });
    Object.entries(VERB_INTO).forEach(([v, to]) => { CONJ_HOME[Number(v.slice(1))] = to; });
    const courseCache = {};
    function courseGet(id) {
        if (courseCache[id]) return courseCache[id];
        let t = null;
        if (isVerbId(id)) {
            const c = L.conjugation[Number(id.slice(1))];
            if (c) t = { ...c, verbs: true, forms: [] };
        } else if (L.grammar[id]) {
            const forms = (MERGE[id] || []).map(c => L.conjugation[c]).filter(Boolean);
            t = { ...L.grammar[id], verbs: forms.length > 0, forms };
        }
        if (t) { t.n = COURSE_IDS.indexOf(id) + 1; courseCache[id] = t; }
        return t;
    }
    const courseIdOf = (raw) => /^v\d+$/.test(String(raw)) ? (VERB_INTO[String(raw)] || String(raw)) : (MERGED_INTO[Number(raw)] || Number(raw));

    // Where each kind of lesson lives
    const URLS = {
        grammar: (id) => `lesson.html?g=${encodeURIComponent(id)}`,
        conjugation: (n) => `lesson.html?g=${encodeURIComponent(CONJ_HOME[n] || 'v' + n)}`,
        interactive: (id) => `vocab.html?lesson=${encodeURIComponent(id)}`,
        theme: (n) => `vocab.html?topic=theme:${encodeURIComponent(n)}`,
        verb: (v) => `conjugations.html?verb=${encodeURIComponent(v)}`
    };

    const SECTIONS = {
        grammar: { name: 'Grammar', prefix: 'g', levels: () => COURSE_LEVELS, get: courseGet }
    };

    // ---------- Helpers ----------
    const plain = (s) => String(s).toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
    const toText = (html) => { const d = document.createElement('div'); d.innerHTML = html; return d.textContent.trim(); };
    const levelCode = (name) => String(name).split(':')[0];
    if (!window.speakText) window.speakText = (text) => speakFrench(String(text || '').replace(/\(e\)|\(s\)/g, ''));

    // ---------- Progress: this device, plus user_progress when logged in ----------
    const store = {
        get(k, d) { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch (e) { return d; } },
        set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
    };
    let done = store.get('lessons_done', {});
    // Verb lessons keep their old progress key (c:6), so earlier ticks still count
    const doneKey = (section, id) => isVerbId(id) ? `c:${id.slice(1)}` : `${SECTIONS[section].prefix}:${id}`;
    const isDone = (section, id) => !!done[doneKey(section, id)];
    async function setDone(section, id, value) {
        done = store.get('lessons_done', {});
        if (value) done[doneKey(section, id)] = true; else delete done[doneKey(section, id)];
        store.set('lessons_done', done);
        if (value && typeof Activity !== 'undefined') Activity.record();
        try {
            const { data: { user } } = await db.auth.getUser();
            if (!user) return;
            await db.from('user_progress').upsert({
                user_id: user.id, module_type: isVerbId(id) ? 'lesson-conjugation' : 'lesson-' + section,
                module_id: isVerbId(id) ? id.slice(1) : String(id),
                completed: value, updated_at: new Date()
            }, { onConflict: 'user_id, module_type, module_id' });
        } catch (err) {
            console.warn('Progress saved on this device only.', err);
        }
    }

    // ---------- Search: every word must match; French and English grammar names are treated alike ----------
    const SYNONYMS = [['subjonc', 'subjunc'], ['imparf', 'imperf'], ['pronom', 'pronoun'], ['passif', 'passive'],
        ['gerondif', 'gerund'], ['plus-que-parfait', 'pluperfect'], ['passe compose', 'perfect'], ['nombre', 'number'],
        ['heure', 'time'], ['famille', 'family']];
    const queryWords = (raw) => plain(raw).replace(/^(le|la|les|l')\s*/, '').split(/\s+/).filter(Boolean);
    function matches(text, words) {
        const hay = plain(text);
        return words.every(w => hay.includes(w) ||
            SYNONYMS.some(([a, b]) => (w.startsWith(a) && hay.includes(b)) || (w.startsWith(b) && hay.includes(a))));
    }

    // ---------- Lesson building blocks ----------
    function card(title, inner, extra = '') {
        return `<section class="bg-white border border-slate-200 rounded-2xl p-4 space-y-3 ${extra}">
            ${title ? `<h2 class="text-sm font-bold uppercase tracking-wide text-slate-500">${title}</h2>` : ''}${inner}</section>`;
    }

    function dataTable(t) {
        const fr = new Set(t.fr || []);
        const head = t.head && t.head.some(h => h) ? `<thead><tr>${t.head.map(h => `<th class="text-left px-2 sm:px-3 py-2 font-semibold text-slate-600 bg-slate-50">${h}</th>`).join('')}</tr></thead>` : '';
        const body = t.rows.map(r => `<tr class="border-t border-slate-100">${r.map((cell, i) => {
            const isFr = fr.has(i) && String(cell).trim();
            const nowrap = i === 0 && toText(cell).length <= 10 ? ' whitespace-nowrap' : '';
            return isFr
                ? `<td class="px-2 sm:px-3 py-2 align-top${nowrap}"><button type="button" data-say="${escapeHtml(toText(cell))}" class="text-left font-semibold text-slate-900 hover:text-indigo-700">${cell}</button></td>`
                : `<td class="px-2 sm:px-3 py-2 align-top text-slate-600${nowrap}">${cell}</td>`;
        }).join('')}</tr>`).join('');
        // Phones: a table of 3 or more columns becomes one small card per row (column name: value), so nothing scrolls sideways
        const cell = (c, i) => fr.has(i) && String(c).trim() ? `<button type="button" data-say="${escapeHtml(toText(c))}" class="text-left font-semibold text-slate-900 hover:text-indigo-700">${c}</button>` : `<span class="text-slate-700">${c}</span>`;
        const cards = (t.head || []).length >= 3 ? `<div class="sm:hidden space-y-2">${t.rows.map(r => `<dl class="border border-slate-200 rounded-xl px-3 py-2 text-sm space-y-1">${r.map((c, i) => String(c).trim() ? `<div><dt class="inline text-slate-500">${t.head[i] || ''}${t.head[i] ? ': ' : ''}</dt><dd class="inline">${cell(c, i)}</dd></div>` : '').join('')}</dl>`).join('')}</div>` : '';
        return `<figure class="space-y-1">
            ${t.cap ? `<figcaption class="text-sm font-bold text-slate-800">${escapeHtml(t.cap)}</figcaption>` : ''}
            ${cards}<div class="${cards ? 'hidden sm:block ' : ''}overflow-x-auto border border-slate-200 rounded-xl"><table class="w-full text-sm sm:text-sm">${head}<tbody>${body}</tbody></table></div>
        </figure>`;
    }

    // t.means (optional): one short English meaning per verb, shown under each verb
    function verbTable(t) {
        const verbs = t.verbs.map(v => C.find(v)).filter(Boolean);
        const tense = C.tenses.find(x => x.key === t.tense);
        const cols = verbs.map(v => C.forms(v, t.tense));
        const rows = cols[0] || [];
        const body = rows.map((r0, i) => `<tr class="border-t border-slate-100">
            <td class="px-3 py-2 text-slate-500 whitespace-nowrap">${escapeHtml(r0.cp)}</td>
            ${cols.map((col, j) => {
                const r = col[i];
                return r ? `<td class="px-3 py-2"><button type="button" data-say="${escapeHtml(r.say)}" class="text-left font-semibold text-slate-900 hover:text-indigo-700">${C.highlight(verbs[j], t.tense, i, r.cf)}</button></td>` : '<td></td>';
            }).join('')}</tr>`).join('');
        // Phones: one small card per verb, side by side when they fit, so nothing scrolls sideways
        const cards = verbs.length < 2 ? '' : `<div class="sm:hidden grid grid-cols-[repeat(auto-fill,minmax(9.5rem,1fr))] gap-2">${verbs.map((v, j) => `
            <div class="border border-slate-200 rounded-xl overflow-hidden">
                <a class="block px-2.5 py-1.5 bg-slate-50 text-sm font-semibold text-slate-600 hover:text-indigo-700" href="${URLS.verb(v.disp)}">${escapeHtml(v.disp)}${t.means && t.means[j] ? ` <span class="font-normal text-xs text-slate-500">${escapeHtml(t.means[j])}</span>` : ''}</a>
                <ul class="text-sm divide-y divide-slate-100">${cols[j].map((r, i) => r ? `<li class="px-2.5 py-1.5"><button type="button" data-say="${escapeHtml(r.say)}" class="text-left hover:text-indigo-700"><span class="text-slate-500">${escapeHtml(rows[i] ? rows[i].cp : '')}</span> <span class="font-semibold text-slate-900">${C.highlight(v, t.tense, i, r.cf)}</span></button></li>` : '').join('')}</ul>
            </div>`).join('')}</div>`;
        return `<figure class="space-y-1">
            <figcaption class="text-sm font-bold text-slate-800">${escapeHtml(t.cap || '')}${tense ? ` <span class="font-normal text-slate-500">· ${escapeHtml(tense.name)}</span>` : ''}</figcaption>
            ${cards}<div class="${cards ? 'hidden sm:block ' : ''}overflow-x-auto border border-slate-200 rounded-xl"><table class="w-full text-sm">
                <thead><tr><th class="bg-slate-50"></th>${verbs.map(v => `<th class="text-left px-3 py-2 font-semibold text-slate-600 bg-slate-50"><a class="hover:text-indigo-700" href="${URLS.verb(v.disp)}">${escapeHtml(v.disp)}</a></th>`).join('')}</tr></thead>
                <tbody>${t.means ? `<tr><td class="px-3 py-1 text-xs text-slate-500">means</td>${verbs.map((v, j) => `<td class="px-3 py-1 text-xs text-slate-500">${escapeHtml(t.means[j] || '')}</td>`).join('')}</tr>` : ''}${body}</tbody></table></div>
        </figure>`;
    }

    // "See also" in the cheat sheet points at lessons by their old numbers ("Grammar topics 15 to 17",
    // "Conjugaison sheet topic 21", "Vocab Blocks 9 and 11"). Turn it into links named after each lesson or topic,
    // and keep the sentences that are plain notes ("Types 3 and mixed are at B2.").
    const themeTitle = (n) => ((window.LESSON_INDEX || {}).themes || {})[n];
    const link = (href, text) => `<a class="text-indigo-700 font-semibold hover:underline" href="${href}">${escapeHtml(text)}</a>`;
    const REF = /(Grammar topics?|Conjugaison (?:sheet )?topics?|Vocab (?:sheet )?Blocks?|Blocks?|topics?)|(?<![A-Za-z\/\d])(\d+)(?:\s+to\s+(\d+))?(?![\d\/])/g;
    function seeAlsoParts(text, fromVerbs, out) {
        String(text || '').split(/;\s+|\.\s+(?=[A-Z])/).forEach(clause => {
            let kind = null, found = false;
            if (/verb finder/.test(clause)) { out.verbTables = true; found = true; }
            if (/Vocab sheet/.test(clause)) found = true;
            for (const m of clause.matchAll(REF)) {
                if (m[1]) {
                    kind = /^Grammar/.test(m[1]) ? 'g' : /^Conjugaison/.test(m[1]) ? 'c' : /Block/.test(m[1]) ? 'v' : (fromVerbs ? 'c' : 'g');
                    continue;
                }
                if (!kind) continue;
                found = true;
                const a = Number(m[2]), z = m[3] ? Number(m[3]) : a;
                for (let n = a; n <= z; n++) {
                    if (kind === 'v') out.themes.push(n);
                    else out.lessons.push(kind === 'c' ? CONJ_HOME[n] : (MERGED_INTO[n] || n));
                }
            }
            const note = clause.trim().replace(/\.$/, '');
            if (!found && note) out.notes.push(note + '.');
        });
        return out;
    }
    function seeAlsoHtml(id, t) {
        const out = seeAlsoParts(t.see, isVerbId(id), { lessons: [], themes: [], notes: [], verbTables: false });
        (t.forms || []).forEach(f => seeAlsoParts(f.see, true, out));
        const lessons = [...new Set(out.lessons)].filter(x => x !== undefined && x !== id && courseGet(x)).sort((a, b) => courseGet(a).n - courseGet(b).n);
        const themes = [...new Set(out.themes)].filter(n => themeTitle(n));
        const rows = [];
        if (lessons.length || out.verbTables) rows.push(`<div><span class="font-semibold text-slate-700">Related lessons:</span> ${[
            ...lessons.map(x => link(URLS.grammar(x), `${courseGet(x).n}. ${courseGet(x).title}`)),
            ...(out.verbTables ? [link('conjugations.html', 'Verb tables')] : [])].join(' · ')}</div>`);
        if (themes.length) rows.push(`<div><span class="font-semibold text-slate-700">Vocab topics:</span> ${themes.map(n => link(URLS.theme(n), themeTitle(n))).join(' · ')}</div>`);
        const notes = [...new Set(out.notes)];
        if (notes.length) rows.push(`<p class="text-slate-500">${notes.map(escapeHtml).join(' ')}</p>`);
        return rows.length ? `<section class="lk-see text-sm text-slate-600 space-y-1.5 border-t border-slate-200 pt-4"><h2 class="text-sm font-bold uppercase tracking-wide text-slate-500">See also</h2>${rows.join('')}</section>` : '';
    }

    function examplesBlock(ex) {
        return `<ul class="divide-y divide-slate-100">${ex.map(([fr, en]) => `
            <li class="py-2 flex items-start gap-3">
                <button type="button" data-say="${escapeHtml(fr)}" class="shrink-0 w-10 h-10 rounded-xl bg-indigo-50 hover:bg-indigo-100 text-indigo-700" aria-label="Listen">🔊</button>
                <span><span class="block text-base text-slate-900">${escapeHtml(fr)}</span><span class="block text-sm text-slate-500">${escapeHtml(en)}</span></span>
            </li>`).join('')}</ul>`;
    }

    // ---------- Practice: type the answer, the app checks it ----------
    // Checking is forgiving: capitals, punctuation and apostrophes don't matter, a slash or
    // parentheses in the answer give alternatives, and you can type only the missing part
    // (e.g. "vendent" for "ils (vendre)"). Accent slips count, with a note. When the checker
    // disagrees with you (a sentence can be translated several ways), "I was right" overrules it.
    const ACCENTS = ['é', 'è', 'ê', 'ë', 'à', 'â', 'ç', 'î', 'ï', 'ô', 'ù', 'û', 'œ', '«', '»'];
    const normAns = (s) => String(s).normalize('NFC').toLowerCase().replace(/[’‘`]/g, "'").replace(/[«»"“”.,!?;:…()\[\]→]/g, ' ').replace(/\s+/g, ' ').trim();
    const noAccents = (s) => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/œ/g, 'oe');
    function answerVariants(ansText) {
        const out = new Set();
        String(ansText).split(/\s+\/\s+|\s+or\s+|\s+ou\s+/).forEach(v => {
            const plain = v.replace(/\([^)]*\)/g, ' ');                                  // without notes
            const expanded = v.replace(/\((e|s|es|x|ne|le|se)\)/g, '$1').replace(/\([^)]*\)/g, ' ');   // devenu(e) -> devenue
            [plain, expanded].forEach(x => { const n = normAns(x); if (n) out.add(n); });
        });
        return [...out];
    }
    function judgeAnswer(input, qHtml, ansHtml) {
        const said = normAns(input);
        if (!said) return 'empty';
        const qWords = new Set(normAns(toText(qHtml)).split(' '));
        const forms = [];
        answerVariants(toText(ansHtml)).forEach(v => {
            forms.push(v);
            const missing = v.split(' ').filter(w => !qWords.has(w)).join(' ');   // just the part to fill in
            if (missing && missing !== v) forms.push(missing);
        });
        if (forms.includes(said)) return 'right';
        if (forms.some(f => noAccents(f) === noAccents(said))) return 'accents';
        // The noun right but without its article ("prix" for "les prix"): counted, with a reminder
        const ART = /^(?:de la |de l'|les |le |la |l'|une |un |des |du )/;
        if (forms.some(f => ART.test(f) && noAccents(f.replace(ART, '')) === noAccents(said))) return 'article';
        return 'wrong';
    }
    // ---------- Practice ----------
    // An item is [question, answer] or [question, answer, rule]. A wrong answer gets a hint and a second try; after that
    // the answer is shown next to yours (the difference marked) with its rule. The questions you
    // missed come first next time, marked « missed last time ».
    const MISSED_KEY = 'lessons_missed';
    const missedOf = (key) => (store.get(MISSED_KEY, {})[key] || []);
    function setMissed(key, qText, missed) {
        const all = store.get(MISSED_KEY, {}), list = new Set(all[key] || []);
        if (missed) list.add(qText); else list.delete(qText);
        if (list.size) all[key] = [...list]; else delete all[key];
        store.set(MISSED_KEY, all);
    }
    const wordsOf = (t) => normAns(t).split(' ').filter(Boolean);
    const loose = (w) => noAccents(w).replace(/'$/, '');
    // The answer that is closest to what was typed (an answer can have several forms: « a / b »), word by word
    // Words already in the question (« Je vais ___ marché ») count as there: only the gap is hinted or marked
    function compareAnswer(said, ansHtml, qHtml) {
        const given = new Set(wordsOf(qHtml ? toText(qHtml) : '').map(loose));
        const forms = toText(ansHtml).split(/\s+\/\s+|\s+or\s+|\s+ou\s+/).map(v => v.replace(/\([^)]*\)/g, ' ').replace(/\s+/g, ' ').trim()).filter(Boolean);
        const mine = wordsOf(said).map(loose);
        let best = null;
        forms.forEach(f => {
            const parts = f.split(' '), got = parts.map(p => { const w = wordsOf(p)[0]; return !!w && (mine.includes(loose(w)) || given.has(loose(w))); });
            const score = got.filter(Boolean).length;
            if (!best || score > best.score) best = { parts, got, score };
        });
        if (!best) best = { parts: [toText(ansHtml)], got: [false], score: 0 };
        const theirs = new Set(best.parts.flatMap(p => wordsOf(p)).map(loose));
        best.extra = [...new Set(wordsOf(said).filter(w => !theirs.has(loose(w))))];
        best.extra = best.extra.filter(w => !(given.has(loose(w)) && theirs.has(loose(w))));
        return best;
    }
    // Hint: the words you have stay, the others show their first letter (a·· marché); words that should not be there are named
    function hintHtml(said, ansHtml, qHtml) {
        const c = compareAnswer(said, ansHtml, qHtml);
        const mask = (p) => { const m = p.match(/^([«"(]*)(.)(.*?)([.,!?;:»")]*)$/u); return m ? m[1] + m[2] + m[3].replace(/[^\s'’-]/gu, '·') + m[4] : p; };
        const shape = c.parts.map((p, i) => c.got[i] ? escapeHtml(p) : `<b class="text-indigo-700">${escapeHtml(mask(p))}</b>`).join(' ');
        const missing = c.got.filter(x => !x).length;
        return `<div class="mt-1 text-slate-800">Hint: <span class="font-mono tracking-wide">${shape}</span></div>`
            + (missing ? `<div class="text-sm text-slate-600">${missing === 1 ? '1 word is' : missing + ' words are'} missing or wrong.</div>` : '')
            + (c.extra.length ? `<div class="text-sm text-slate-600">Not needed: ${c.extra.map(w => `<b>${escapeHtml(w)}</b>`).join(', ')}</div>` : '');
    }
    // After the second try: the answer with the words you did not have marked
    function diffHtml(said, ansHtml, qHtml) {
        const c = compareAnswer(said, ansHtml, qHtml);
        return c.parts.map((p, i) => c.got[i] ? escapeHtml(p) : `<mark class="bg-amber-200 text-slate-900 rounded px-1">${escapeHtml(p)}</mark>`).join(' ');
    }
    function drillBlock(drill, key) {
        const missed = new Set(missedOf(key));
        const order = drill.map((d, i) => ({ d, i, m: missed.has(toText(d[0])) })).sort((x, y) => (y.m - x.m) || (x.i - y.i));
        return `<div class="flex flex-wrap gap-1" aria-label="French letters">${ACCENTS.map(a => `<button type="button" data-accent="${a}" class="min-w-[36px] min-h-[36px] px-2 text-base bg-slate-100 hover:bg-indigo-100 rounded-lg text-slate-700">${a}</button>`).join('')}</div>
            ${missed.size ? `<p class="text-sm text-amber-800">↻ The questions you missed last time come first.</p>` : ''}
            <ol class="space-y-2" data-drill-key="${escapeHtml(key)}">${order.map(({ d: [qn, ans, rule], m }, i) => `
            <li data-drill class="border border-slate-200 rounded-xl p-3 space-y-2">
                <div class="text-base text-slate-900"><span class="text-slate-400 font-bold mr-1">${i + 1}.</span>${qn}${m ? ' <span class="ml-1 text-xs font-bold text-amber-800 bg-amber-100 px-1.5 py-0.5 rounded-full">missed last time</span>' : ''}</div>
                <template data-answer>${ans}</template>
                <template data-question>${qn}</template>
                ${rule ? `<template data-rule>${rule}</template>` : ''}
                <form data-drill-form class="flex flex-wrap gap-2">
                    <input type="text" lang="fr" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="Your answer to question ${i + 1}" placeholder="Type your answer"
                        class="lk-drill-input flex-1 min-w-[12rem] text-base px-3 py-2 bg-white border border-slate-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-indigo-500">
                    <button type="submit" class="min-h-[44px] px-4 text-sm font-bold text-white bg-indigo-600 hover:bg-indigo-700 rounded-lg">Check</button>
                    <button type="button" data-drill-show class="min-h-[44px] px-3 text-sm font-semibold text-slate-500 hover:text-slate-800">Show answer</button>
                </form>
                <div data-drill-result class="hidden text-base" role="status"></div>
            </li>`).join('')}</ol>`;
    }
    const ruleOf = (li) => { const r = li.querySelector('template[data-rule]'); return r ? r.innerHTML : ''; };
    // First wrong answer: the box stays open, with a hint (and the rule when the question has one)
    function drillHint(li) {
        const said = li.querySelector('input').value.trim();
        const box = li.querySelector('[data-drill-result]');
        li.dataset.tries = '1';
        li.className = 'border border-amber-300 bg-amber-50/50 rounded-xl p-3 space-y-2';
        box.innerHTML = `<div class="font-bold text-amber-900">✗ Not yet. Try again.</div>${hintHtml(said, li.querySelector('template[data-answer]').innerHTML, li.querySelector('template[data-question]').innerHTML)}`
            + (ruleOf(li) ? `<div class="mt-1 text-sm text-slate-700 bg-white border border-amber-200 rounded-lg px-2 py-1">${ruleOf(li)}</div>` : '');
        box.classList.remove('hidden');
        const input = li.querySelector('input'); input.focus(); input.select();
    }
    function drillResult(li, verdict) {
        const ans = li.querySelector('template[data-answer]').innerHTML;
        const said = li.querySelector('input').value.trim();
        const box = li.querySelector('[data-drill-result]');
        const ok = verdict === 'right' || verdict === 'accents' || verdict === 'self' || verdict === 'article' || verdict === 'hint';
        li.dataset.result = ok ? 'right' : 'wrong';
        li.querySelector('input').readOnly = true;
        li.querySelectorAll('form button').forEach(b => b.classList.add('hidden'));
        li.className = `border rounded-xl p-3 space-y-2 ${ok ? 'border-emerald-300 bg-emerald-50/50' : 'border-rose-300 bg-rose-50/50'}`;
        const key = li.closest('[data-drill-key]')?.dataset.drillKey;
        if (key) setMissed(key, toText(li.querySelector('template[data-question]').innerHTML), !(verdict === 'right' || verdict === 'accents' || verdict === 'article' || verdict === 'self'));
        const head = { right: '✓ Right!', accents: '✓ Right, but watch the accents.', article: '✓ Right! Learn it with its article:', self: '✓ Counted as right.', hint: '✓ Right, with the hint. It comes back next time.', wrong: '✗ Not quite. Here is the answer:', shown: 'The answer:' }[verdict];
        const show = verdict === 'wrong' && said ? diffHtml(said, ans, li.querySelector('template[data-question]').innerHTML) : ans;
        const rule = ruleOf(li);
        box.innerHTML = `<div class="font-bold ${ok ? 'text-emerald-800' : 'text-rose-800'}">${head}</div>
            ${verdict === 'right' || verdict === 'hint' ? '' : `<div class="mt-1 font-semibold text-slate-900">${show} <button type="button" data-say="${escapeHtml(toText(ans))}" class="ml-1 text-indigo-600 text-sm" aria-label="Listen">🔊</button></div>`}
            ${verdict === 'wrong' && said ? `<div class="text-sm text-slate-600">You wrote: ${escapeHtml(said)}</div>` : ''}
            ${!ok && rule ? `<div class="mt-1 text-sm text-slate-700 bg-white border border-slate-200 rounded-lg px-2 py-1">${rule}</div>` : ''}`;
        box.classList.remove('hidden');
        const next = [...li.closest('ol').querySelectorAll('[data-drill]')].find(x => !x.dataset.result); if (!ok && next) next.querySelector('input').focus({ preventScroll: true });
    }

    // Grammar topics 2, 3, 10 and 28 have a hand-built practice page shown inside them
    // Lessons 2, 3, 10 and 28 used to show an old reference page here; it repeated the lesson
    // (and lesson 27 for countries) without any exercises, so it is no longer shown.
    function embeddedPractice() { return ''; }
    // explore: [script, global]; mounted with { say } when the lesson opens
    const EXPLORE = { articles: [['js/articles-lesson.js'], 'ArticlesLesson'], place: [['js/grammar-practice.js', 'js/place-lesson.js'], 'PlaceLesson'], avoir: [['js/grammar-practice.js', 'js/avoir-lesson.js'], 'AvoirLesson'], negation: [['js/grammar-practice.js', 'js/negation-lesson.js'], 'NegationLesson'], tools: [['js/grammar-practice.js', 'js/grammar-tools.js'], 'GrammarTools'] };
    // « Now type them »: from the practice to the typing part of the page
    const toTyping = () => { const t = document.getElementById('lk-type'); if (!t) return; t.scrollIntoView({ behavior: 'smooth', block: 'start' }); const i = t.querySelector('[data-drill] input'); if (i) i.focus({ preventScroll: true }); };
    async function mountExplore(container) {
        for (const box of container.querySelectorAll('[data-explore]')) {
            const [srcs, name] = EXPLORE[box.dataset.explore] || [];
            if (!srcs) continue;
            try { if (!window[name]) for (const src of srcs) await loadScript(src); window[name].mount(box, { say: (t) => window.speakText(t), done: toTyping, page: window.GRAMMAR_PAGES && window.GRAMMAR_PAGES[box.dataset.page] }); }
            catch (err) { box.innerHTML = '<p class="text-sm text-rose-700">This part could not be loaded. Check your connection and try again.</p>'; }
        }
    }

    function lessonParts(t, ruleTitle) {
        const parts = [];
        if (t.rule && t.rule.length) parts.push(card(ruleTitle, t.rule.map(p => `<p class="text-base text-slate-800 leading-relaxed">${p}</p>`).join('')));
        // a table can carry its own cards (tb.cards: [{ title, html }]) and a short note (tb.note) shown right under it
        const cardGrid = (cs) => `<div class="grid grid-cols-1 sm:grid-cols-${cs.length > 4 ? 4 : cs.length} gap-2">${cs.map(c => `
            <div class="border border-slate-200 rounded-xl px-3 py-2 text-sm text-slate-700 leading-relaxed"><div class="font-bold text-slate-900">${escapeHtml(c.title)}</div>${c.html}</div>`).join('')}</div>`;
        const after = (tb) => `${tb.cards && tb.cards.length ? `<div class="space-y-1"><div class="text-sm font-bold text-slate-800">${escapeHtml(tb.cardsTitle || '')}</div>${cardGrid(tb.cards)}</div>` : ''}${tb.note ? `<p class="text-sm text-slate-600">${tb.note}</p>` : ''}`;
        if (t.tables && t.tables.length) parts.push(card('Tables', t.tables.map(tb => (tb.tense ? verbTable(tb) : dataTable(tb)) + after(tb)).join('') +
            '<p class="text-xs text-slate-400">Tap any French word to hear it.</p>'));
        if (t.likes && t.likes.length) parts.push(card('Verbs that follow the same pattern', t.likes.map(g => `
            <div><div class="text-sm font-semibold text-slate-700 mb-1">${escapeHtml(g.label)}</div>
            <div class="flex flex-wrap gap-1.5">${g.verbs.map(v => `<a href="${URLS.verb(v)}" class="text-sm px-2 py-1 bg-slate-100 hover:bg-indigo-100 rounded-lg text-slate-700">${escapeHtml(v)}</a>`).join('')}</div></div>`).join('')));
        if (t.cards && t.cards.length) parts.push(card(t.cardsTitle || 'Which one?', cardGrid(t.cards)));
        if (t.ex && t.ex.length) parts.push(card('Examples', examplesBlock(t.ex)));
        // t.mistakes: [[wrong, right, why]]
        if (t.mistakes && t.mistakes.length) parts.push(card('Common mistakes', `<div class="border border-slate-200 rounded-xl overflow-hidden"><table class="w-full text-sm">
            <thead><tr class="bg-slate-50 text-left text-slate-600"><th class="px-3 py-2 font-semibold">✗</th><th class="px-3 py-2 font-semibold">✓</th><th class="px-3 py-2 font-semibold">Why</th></tr></thead>
            <tbody>${t.mistakes.map(([w, r, y]) => `<tr class="border-t border-slate-100"><td class="px-3 py-2 text-rose-700 line-through">${w}</td><td class="px-3 py-2"><button type="button" data-say="${escapeHtml(toText(r))}" class="text-left font-semibold text-emerald-700 hover:text-indigo-700">${r}</button></td><td class="px-3 py-2 text-slate-600">${y}</td></tr>`).join('')}</tbody></table></div>`));
        if (t.watch) parts.push(card('⚠️ Watch out', `<div class="text-base text-amber-900 leading-relaxed">${t.watch}</div>`, 'bg-amber-50 border-amber-200'));
        return parts;
    }

    // An interactive page (t.page = 'steps'): the rule in one line, See it and Practise, then Type; the long
    // explanation, the tables and the examples wait under « More detail »
    function stepsBody(section, id, t) {
        // Two tabs: the full lesson first, then the rule in short, the tools to try and the exercises
        const lesson = `${lessonParts(t, 'The rule in full').join('')}${(t.forms || []).map(f => `<h3 class="pt-2 text-lg font-black text-slate-900">${escapeHtml(f.title)}</h3>${lessonParts(f, f.ruleTitle || 'How to form it').join('')}`).join('')}`;
        const practice = [card('The rule', `<p class="text-lg text-slate-900 leading-relaxed">${t.line}</p>${t.words ? `<p class="text-sm text-slate-600">${t.words}</p>` : ''}`),
            card('See it and practise', `<div data-explore="${t.explore}" data-page="${escapeHtml(String(id))}"></div>`)];
        if (t.drill && t.drill.length) practice.push(`<div id="lk-type">${card('Now type them', drillBlock(t.drill, `${section}:${id}`))}</div>`);
        return tabsHtml(lesson, practice.join(''), seeAlsoHtml(id, t));
    }
    function tabsHtml(lesson, practice, after) {
        // the same tabs as a Vocab topic: numbered, blue text and a blue line under the one you're on
        const tab = (k, n, label, on) => `<button type="button" role="tab" class="lk-tab flex-1 sm:flex-none text-center shrink-0 min-h-[44px] px-1.5 sm:px-0 border-b-2 ${on ? 'border-indigo-600 text-indigo-700' : 'border-transparent text-slate-500 hover:text-slate-800'}" data-tab="${k}" aria-selected="${on}"><span class="hidden sm:inline">${n}</span> ${label}</button>`;
        return `<nav class="lk-tabs flex gap-0 sm:gap-6 text-sm font-semibold overflow-x-auto overflow-y-hidden shadow-[inset_0_-1px_0_#e2e8f0]" role="tablist" aria-label="Lesson or practice">${tab('lesson', 1, 'Leçon', true)}${tab('practice', 2, 'Exercices', false)}</nav>
            <div class="space-y-4" data-panel="lesson" role="tabpanel">${lesson}${after}</div>
            <div class="space-y-4" data-panel="practice" role="tabpanel" hidden>${practice}</div>`;
    }
    // Switch the Leçon / Exercices tabs; the page goes back to the top of the tabs
    function wireTabs(body) {
        const tabs = body.querySelectorAll('.lk-tab');
        tabs.forEach(b => b.addEventListener('click', () => {
            tabs.forEach(x => { const on = x === b; x.setAttribute('aria-selected', on); ['border-indigo-600', 'text-indigo-700'].forEach(c => x.classList.toggle(c, on)); ['border-transparent', 'text-slate-500', 'hover:text-slate-800'].forEach(c => x.classList.toggle(c, !on)); });
            body.querySelectorAll('[data-panel]').forEach(p => { p.hidden = p.dataset.panel !== b.dataset.tab; });
            const top = body.querySelector('.lk-tabs').getBoundingClientRect().top;
            if (top < 0) body.querySelector('.lk-tabs').scrollIntoView({ block: 'start' });
        }));
    }
    function topicBody(section, id, t) {
        // a page written in js/grammar-pages.js: its rule line, words, drill and See-it steps replace the old ones
        const gp = window.GRAMMAR_PAGES && window.GRAMMAR_PAGES[String(id)];
        if (gp) return stepsBody(section, id, { ...t, page: 'steps', explore: 'tools', line: gp.line, words: gp.words, drill: gp.drill || t.drill });
        if (t.page === 'steps' && t.explore && EXPLORE[t.explore]) return stepsBody(section, id, t);
        // Leçon: the rule, tables and verb forms. Exercices: everything to do.
        const lesson = lessonParts(t, 'The rule'), practice = [embeddedPractice(section, id)];
        if (t.explore && EXPLORE[t.explore]) practice.push(card('Explore and practise', `<div data-explore="${t.explore}"></div>`));
        if (t.drill && t.drill.length) practice.push(`<div id="lk-type">${card(t.explore ? 'Now type them' : 'Practice', drillBlock(t.drill, `${section}:${id}`))}</div>`);
        (t.forms || []).forEach(f => {
            lesson.push(`<h2 class="pt-4 text-xl font-black text-slate-900 flex items-center gap-2"><span class="text-xs font-bold uppercase tracking-wide text-violet-700 bg-violet-50 px-2 py-1 rounded-full">Verb forms</span>${escapeHtml(f.title)}</h2>`);
            lesson.push(...lessonParts(f, 'How to form it'));
            if (f.drill && f.drill.length) practice.push(card(`Practice the forms: ${escapeHtml(f.title)}`, drillBlock(f.drill, `${section}:${id}:${f.title}`)));
        });
        const doing = practice.filter(Boolean).join('');
        if (!doing) return lesson.join('') + seeAlsoHtml(id, t);
        return tabsHtml(lesson.join(''), doing, seeAlsoHtml(id, t));
    }

    // Load a lesson's own script once, when the lesson is first opened
    const scripts = {};
    function loadScript(src) {
        return scripts[src] || (scripts[src] = new Promise((ok, fail) => {
            const s = document.createElement('script');
            s.src = src + (typeof APP_VERSION !== 'undefined' && APP_VERSION ? '?v=' + APP_VERSION : ''); s.onload = ok; s.onerror = () => { delete scripts[src]; fail(new Error(src)); };
            document.head.appendChild(s);
        }));
    }

    // Fill every [data-interactive] placeholder with its lesson page
    async function loadInteractive(container) {
        for (const box of container.querySelectorAll('[data-interactive]')) {
            const item = INTERACTIVE.find(x => x.id === box.dataset.interactive);
            if (!item) continue;
            try {
                const res = await fetch(item.path);
                if (!res.ok) throw new Error(res.status);
                box.innerHTML = await res.text();
                if (item.widget === 'clock') { if (!window.FrenchClock) await loadScript('js/clock.js'); bindClockModuleEvents(box); }
                if (item.widget === 'meteo') { if (!window.MeteoLesson) await loadScript('js/meteo-lesson.js'); window.MeteoLesson.bind(box); }
                if (item.widget === 'nationalites') { if (!window.Nationalites) await loadScript('js/nationalites.js'); window.Nationalites.bind(box); }
            } catch (err) {
                box.innerHTML = '<p class="text-sm text-rose-700">This lesson could not be loaded. Check your connection and try again.</p>';
            }
        }
    }

    // Tell phone users when a table continues off-screen
    function markWideTables(container) {
        container.querySelectorAll('.overflow-x-auto').forEach(box => {
            if (box.scrollWidth > box.clientWidth + 4 && !box.nextElementSibling?.classList.contains('swipe-hint')) {
                box.insertAdjacentHTML('afterend', '<p class="swipe-hint text-xs text-slate-400 text-right">Swipe sideways to see more →</p>');
            }
        });
    }

    // ---------- The clock lesson's widget ----------
    function bindClockModuleEvents(container) {
        const hourInput = container.querySelector("#fc-hour");
        const minInput = container.querySelector("#fc-min");
        const outputCurrent = container.querySelector("#fc-out-current");

        if (!hourInput || !minInput || !outputCurrent) return;

        function updateClock() {
            let h = parseInt(hourInput.value, 10);
            let m = parseInt(minInput.value, 10);
            if (isNaN(h)) h = 0;
            if (isNaN(m)) m = 0;
            h = Math.max(0, Math.min(23, h));
            m = Math.max(0, Math.min(59, m));
            // The French comes from js/clock.js (midi / minuit, et demie, moins le quart, du matin / du soir)
            outputCurrent.textContent = window.FrenchClock ? FrenchClock.say(h, m).everyday : `${h}:${String(m).padStart(2, '0')}`;
            currentPracticeTarget = outputCurrent.textContent;
        }

        ['input', 'change', 'keyup'].forEach(evt => {
            hourInput.addEventListener(evt, updateClock);
            minInput.addEventListener(evt, updateClock);
        });

        updateClock();
    }

    // ---------- Clicks inside any lesson browser ----------
    document.addEventListener('click', (e) => {
        const say = e.target.closest('.lk-root [data-say]');
        if (say) { speakText(say.dataset.say); return; }
    });

    // ---------- Level colours (full class names so the CSS build keeps them) ----------
    const LEVEL_STYLE = {
        A1: { solid: 'bg-emerald-500', soft: 'bg-emerald-50', text: 'text-emerald-700', border: 'border-emerald-400', ring: 'ring-emerald-200', grad: 'from-emerald-400 to-teal-500', bar: 'bg-emerald-500', stroke: '#10b981' },
        A2: { solid: 'bg-teal-500', soft: 'bg-teal-50', text: 'text-teal-700', border: 'border-teal-400', ring: 'ring-teal-200', grad: 'from-teal-400 to-cyan-500', bar: 'bg-teal-500', stroke: '#14b8a6' },
        B1: { solid: 'bg-sky-500', soft: 'bg-sky-50', text: 'text-sky-700', border: 'border-sky-400', ring: 'ring-sky-200', grad: 'from-sky-400 to-blue-500', bar: 'bg-sky-500', stroke: '#0ea5e9' },
        B2: { solid: 'bg-indigo-500', soft: 'bg-indigo-50', text: 'text-indigo-700', border: 'border-indigo-400', ring: 'ring-indigo-200', grad: 'from-indigo-400 to-violet-500', bar: 'bg-indigo-500', stroke: '#6366f1' },
        C1: { solid: 'bg-purple-500', soft: 'bg-purple-50', text: 'text-purple-700', border: 'border-purple-400', ring: 'ring-purple-200', grad: 'from-purple-400 to-fuchsia-500', bar: 'bg-purple-500', stroke: '#a855f7' },
        C2: { solid: 'bg-rose-500', soft: 'bg-rose-50', text: 'text-rose-700', border: 'border-rose-400', ring: 'ring-rose-200', grad: 'from-rose-400 to-orange-400', bar: 'bg-rose-500', stroke: '#f43f5e' }
    };
    const styleOf = (code) => LEVEL_STYLE[code] || LEVEL_STYLE.A1;

    // ---------- The lesson browser: a learning path, one level at a time ----------
    function mount(root, opts) {
        const section = opts.section;
        const sec = SECTIONS[section];
        const param = opts.param;
        const keep = opts.keepParams || {};
        const pageTitle = document.title;
        const LEVEL_KEY = 'lk_level_' + section;
        let current = null;
        let level = store.get(LEVEL_KEY, null);

        root.classList.add('lk-root');
        root.innerHTML = `
            <div class="lk-list space-y-4">
                ${opts.intro || ''}
                <div class="flex flex-col md:flex-row md:items-center gap-3">
                    <div class="lk-levels flex flex-wrap gap-1 p-1 bg-slate-200/70 rounded-xl" role="tablist" aria-label="Level"></div>
                    <input type="search" class="lk-search md:ml-auto w-full md:w-72 text-base md:text-sm px-3 py-2.5 bg-white border border-slate-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-indigo-500" placeholder="${escapeHtml(opts.searchPlaceholder || 'Search, e.g. subjonctif')}">
                </div>
                <div class="lk-results hidden space-y-5"></div>
                <div class="lk-pathview flex flex-col gap-4 sm:block sm:space-y-4">
                    <div class="lk-banner order-last sm:order-none"></div>
                    <div class="lk-grid grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3"></div>
                </div>
            </div>
            <article class="lk-view hidden">
                <!-- Same layout as a Vocab topic: full width, the other lessons in a drop-down from « Topic 28 ▾ » -->
                <div class="space-y-4 min-w-0">
                    <div class="flex items-center justify-between gap-2">
                        <div class="flex items-center gap-3 min-w-0">
                            <button type="button" class="lk-back min-h-[44px] px-1 text-sm font-semibold text-slate-600 hover:text-indigo-600 whitespace-nowrap">← <span class="hidden sm:inline">All lessons</span><span class="sm:hidden">Lessons</span></button>
                            <span class="lk-crumb text-xs font-bold px-2 py-1 rounded-full"></span>
                        </div>
                        <div class="relative">
                            <div class="lk-navtop flex items-center gap-1"></div>
                            <div class="lk-side absolute right-0 top-full mt-2 z-40 w-80 max-w-[calc(100vw-2rem)] shadow-xl rounded-2xl" hidden data-scroll-ok></div>
                        </div>
                    </div>
                    <header class="space-y-1">
                        <span class="lk-crumb2 text-xs font-bold px-2 py-1 rounded-full"></span>
                        <h1 class="lk-title text-2xl lg:text-3xl font-black text-slate-900 leading-tight"></h1>
                        <p class="lk-blurb text-base text-slate-600"></p>
                    </header>
                    <div class="lk-body space-y-4"></div>
                    <button type="button" class="lk-done min-h-[48px] px-5 rounded-xl font-bold"></button>
                    <div class="grid grid-cols-2 gap-2">
                        <button type="button" class="lk-prev min-h-[56px] text-left px-3 py-2 bg-white border border-slate-200 hover:border-indigo-300 rounded-xl text-sm disabled:opacity-40"></button>
                        <button type="button" class="lk-next min-h-[56px] text-right px-3 py-2 bg-white border border-slate-200 hover:border-indigo-300 rounded-xl text-sm disabled:opacity-40"></button>
                    </div>
                </div>
            </article>`;
        const q = (cls) => root.querySelector('.lk-' + cls);
        const levels = () => sec.levels();
        const ids = () => levels().flatMap(([, list]) => list);
        const toId = courseIdOf;
        const levelEntry = (id) => levels().find(([, list]) => list.includes(id));
        const levelOf = (id) => { const lv = levelEntry(id); return lv ? levelCode(lv[0]) : ''; };
        const url = (id) => {
            const p = new URLSearchParams(keep);
            if (id !== undefined) p.set(param, id);
            const s = p.toString();
            return opts.pagePath + (s ? '?' + s : '');
        };
        const scrollTop = () => { const sc = root.closest('.overflow-y-auto'); if (sc) sc.scrollTop = 0; else window.scrollTo(0, 0); };
        const nodeLabel = (id, t) => (t && t.n) || id;

        // Default level: the one you picked here, else your level, else the first with unfinished lessons
        function currentLevel() {
            const all = levels();
            const found = all.find(([name]) => levelCode(name) === level);
            if (found) return found;
            const mine = ((typeof LocalStore !== 'undefined' && LocalStore.get('fs_profile', {})) || {}).level;
            const atMine = all.find(([name]) => levelCode(name) === mine);
            if (atMine) return atMine;
            return all.find(([, list]) => list.some(id => !isDone(section, id))) || all[0];
        }

        function renderLevels(activeName) {
            const single = levels().length < 2;   // one level: nothing to choose
            q('levels').classList.toggle('hidden', single);
            q('search').classList.toggle('md:ml-auto', !single);
            q('levels').innerHTML = levels().map(([name, list]) => {
                const code = levelCode(name);
                const n = list.filter(id => isDone(section, id)).length;
                const on = name === activeName;
                return `<button type="button" role="tab" aria-selected="${on}" data-level="${code}" class="shrink-0 px-3.5 py-1.5 rounded-lg text-sm font-bold transition ${on ? 'bg-white text-slate-900 shadow-sm' : 'text-slate-500 hover:text-slate-800'}">
                    ${code}<span class="ml-1.5 text-xs font-semibold ${on ? styleOf(code).text : 'text-slate-400'}">${n}/${list.length}</span>
                </button>`;
            }).join('');
        }

        function nextUp(list) { return list.find(id => !isDone(section, id)); }

        function renderPath() {
            done = store.get('lessons_done', {});
            const [name, list] = currentLevel();
            const code = levelCode(name);
            const st = styleOf(code);
            renderLevels(name);
            const n = list.filter(id => isDone(section, id)).length;
            const nxt = nextUp(list);
            const pct = list.length ? Math.round(n / list.length * 100) : 0;
            const levelTitle = String(name).split(':').slice(1).join(':').trim();

            // Continue banner: progress for this level and the next lesson
            q('banner').innerHTML = `
                <div class="bg-white border border-slate-200 rounded-2xl p-4 flex flex-col sm:flex-row sm:items-center gap-4">
                    <div class="sm:w-72 shrink-0">
                        <div class="text-xs font-bold uppercase tracking-wide ${st.text}">${escapeHtml(sec.name)} · ${code}${levelTitle ? ' · ' + escapeHtml(levelTitle) : ''}</div>
                        <div class="mt-2 h-2 bg-slate-100 rounded-full overflow-hidden"><div class="h-full ${st.bar} rounded-full" style="width:${pct}%"></div></div>
                        <div class="mt-1 text-xs font-semibold text-slate-500">${n} of ${list.length} done</div>
                    </div>
                    ${nxt !== undefined ? `
                    <div class="flex-1 min-w-0 sm:border-l sm:border-slate-100 sm:pl-4">
                        <div class="text-xs font-bold text-slate-500">Continue with</div>
                        <div class="font-bold text-slate-900 truncate">${escapeHtml(sec.get(nxt).title)}</div>
                    </div>
                    <a href="${url(nxt)}" data-open="${escapeHtml(String(nxt))}" class="lk-start shrink-0 inline-flex items-center justify-center min-h-[44px] px-5 rounded-xl ${st.solid} text-white font-bold hover:opacity-90">Start →</a>`
                    : `<div class="flex-1 font-bold text-emerald-700">Level ${code} complete! 🎉</div>`}
                </div>`;

            // Lesson cards
            q('grid').innerHTML = list.map(id => {
                const t = sec.get(id);
                const d = isDone(section, id);
                const isNext = id === nxt;
                const status = d ? '<span class="text-xs font-bold text-emerald-700 bg-emerald-50 px-2 py-0.5 rounded-full">✓ Done</span>'
                    : isNext ? `<span class="text-xs font-bold ${st.text} ${st.soft} px-2 py-0.5 rounded-full">Next</span>` : '';
                return `<a href="${url(id)}" data-open="${escapeHtml(String(id))}" class="lk-card group flex gap-3 bg-white border ${isNext ? st.border + ' ring-2 ' + st.ring : 'border-slate-200'} hover:border-indigo-400 hover:shadow-md transition rounded-2xl p-4">
                    <span class="shrink-0 w-10 h-10 rounded-xl flex items-center justify-center font-black ${d ? 'bg-emerald-50 text-emerald-700' : st.soft + ' ' + st.text}">${escapeHtml(String(nodeLabel(id, t)))}</span>
                    <span class="min-w-0 flex-1">
                        <span class="flex items-start justify-between gap-2"><span class="font-bold text-slate-900 leading-snug group-hover:text-indigo-700">${escapeHtml(t.title)}</span>${status}</span>
                        <span class="block text-sm text-slate-500 leading-snug mt-0.5 line-clamp-2">${escapeHtml(t.blurb || '')}</span>
                        ${t.verbs ? `<span class="inline-block mt-2 text-xs font-bold uppercase tracking-wide text-violet-700 bg-violet-50 px-2 py-0.5 rounded-full">${t.forms.length ? '+ verb forms' : 'Verbs'}</span>` : ''}
                    </span>
                </a>`;
            }).join('');
        }

        // Search: a plain list of matches across all levels
        function renderResults(words) {
            const html = levels().map(([levelName, list]) => {
                const items = list.map(id => ({ id, t: sec.get(id) }))
                    .filter(({ t }) => t && matches([t.title, t.blurb || '', ...(t.forms || []).map(f => f.title)].join(' '), words));
                if (!items.length) return '';
                return `<section class="space-y-2">
                    <h2 class="text-base font-black text-slate-900">${escapeHtml(levelName)}</h2>
                    <div class="bg-white border border-slate-200 rounded-2xl divide-y divide-slate-100 overflow-hidden lg:grid lg:grid-cols-2 lg:divide-y-0 lg:gap-px lg:bg-slate-100">
                        ${items.map(({ id, t }) => {
                            const d = isDone(section, id);
                            return `<a href="${url(id)}" data-open="${escapeHtml(String(id))}" class="flex items-start gap-3 p-3 bg-white hover:bg-indigo-50/60 min-h-[56px]">
                                <span class="shrink-0 w-8 h-8 rounded-full flex items-center justify-center text-xs font-bold ${d ? 'bg-emerald-500 text-white' : 'bg-slate-100 text-slate-600'}">${d ? '✓' : escapeHtml(String(nodeLabel(id, t)))}</span>
                                <span class="min-w-0"><span class="block font-bold text-slate-900">${escapeHtml(t.title)}</span>
                                <span class="block text-sm text-slate-500">${escapeHtml(t.blurb || '')}</span></span></a>`;
                        }).join('')}
                    </div></section>`;
            }).join('');
            q('results').innerHTML = html || '<p class="text-sm text-slate-500">No lessons match your search.</p>';
        }

        function renderList() {
            done = store.get('lessons_done', {});
            const words = queryWords(q('search').value.trim());
            q('results').classList.toggle('hidden', !words.length);
            q('pathview').classList.toggle('hidden', !!words.length);
            if (words.length) renderResults(words); else renderPath();
        }

        function renderSide(id) {
            const [name, list] = levelEntry(id);
            const st = styleOf(levelCode(name));
            q('side').innerHTML = `
                <div class="bg-white border border-slate-200 rounded-2xl p-3">
                    <div class="text-xs font-bold uppercase tracking-wide ${st.text} px-1 pb-2">${escapeHtml(name)}</div>
                    <div class="max-h-[70vh] overflow-y-auto divide-y divide-slate-100">
                        ${list.map(x => `<a href="${url(x)}" data-open="${escapeHtml(String(x))}" ${x === id ? 'aria-current="page"' : ''} class="flex items-center gap-2 px-1 py-2 text-sm rounded-lg ${x === id ? `${st.soft} font-bold text-slate-900` : 'text-slate-700 hover:bg-slate-50'}">
                            <span class="shrink-0 w-6 h-6 rounded-full text-xs font-bold flex items-center justify-center ${isDone(section, x) ? 'bg-emerald-500 text-white' : x === id ? `${st.solid} text-white` : 'bg-slate-100 text-slate-600'}">${isDone(section, x) ? '✓' : escapeHtml(String(nodeLabel(x, sec.get(x))))}</span>
                            <span class="truncate">${escapeHtml(sec.get(x).title)}</span></a>`).join('')}
                    </div>
                </div>`;
        }

        async function open(rawId, push) {
            const id = toId(rawId);
            const t = sec.get(id);
            if (!t) { showList(false); return; }
            current = id;
            // remember it for Reading's « My lessons »: the title and the rule in one line
            if (section === 'grammar' && typeof RecentLessons !== 'undefined') {
                const gp = window.GRAMMAR_PAGES && window.GRAMMAR_PAGES[String(id)];
                const tmp = document.createElement('div'); tmp.innerHTML = gp ? gp.line : (Array.isArray(t.rule) ? t.rule[0] : t.rule) || '';
                RecentLessons.add({ k: 'grammar', id: String(id), title: t.title, level: levelOf(id), rule: tmp.textContent.trim().slice(0, 240) });
            }
            level = levelOf(id);
            store.set(LEVEL_KEY, level);
            if (push) history.pushState({}, '', url(id));
            q('list').classList.add('hidden');
            q('view').classList.remove('hidden');
            if (opts.onViewChange) opts.onViewChange(true);
            scrollTop();
            const st = styleOf(level);
            // the level badge: next to the back link on a computer, above the title on a phone (like a Vocab topic)
            q('crumb').className = `lk-crumb hidden md:inline text-xs font-bold px-2 py-1 rounded-full whitespace-nowrap ${st.soft} ${st.text}`;
            q('crumb').textContent = `${sec.name} · ${level}`;
            q('crumb2').className = `lk-crumb2 md:hidden inline-block text-xs font-bold px-2 py-1 rounded-full ${st.soft} ${st.text}`;
            q('crumb2').textContent = `${sec.name} · ${level}`;
            q('title').textContent = `${t.n}. ${t.title}`;
            q('blurb').textContent = t.blurb || '';
            document.title = `${t.title} - ${sec.name}`;
            q('body').innerHTML = topicBody(section, id, t);
            markWideTables(q('body'));
            wireTabs(q('body'));
            renderFooter();
            await loadInteractive(q('body'));
            await mountExplore(q('body'));
        }

        function renderFooter() {
            const d = isDone(section, current);
            const btn = q('done');
            btn.textContent = d ? '✓ Done (tap to undo)' : 'Mark as done';
            btn.className = 'lk-done min-h-[48px] px-5 rounded-xl font-bold ' + (d ? 'bg-emerald-100 text-emerald-800' : 'bg-emerald-600 hover:bg-emerald-700 text-white');
            const list = ids();
            const i = list.indexOf(current);
            const prev = list[i - 1], next = list[i + 1];
            const label = (x) => escapeHtml(sec.get(x).title);
            q('prev').disabled = prev === undefined;
            q('prev').innerHTML = prev === undefined ? '' : `<span class="block text-xs text-slate-400">← Previous</span><span class="block font-semibold text-slate-800">${label(prev)}</span>`;
            q('next').disabled = next === undefined;
            q('next').innerHTML = next === undefined ? '' : `<span class="block text-xs text-slate-400">Next →</span><span class="block font-semibold text-slate-800">${label(next)}</span>`;
            q('prev').classList.toggle('invisible', prev === undefined);   // first lesson: no empty box
            q('next').classList.toggle('invisible', next === undefined);
            const small = (x, label) => x !== undefined
                ? `<button type="button" data-open="${escapeHtml(String(x))}" title="${label(x)}" class="min-h-[40px] px-3 inline-flex items-center text-sm font-semibold text-slate-700 bg-white border border-slate-200 hover:border-indigo-300 rounded-xl">${x === prev ? '‹<span class="hidden sm:inline">&nbsp;Prev</span>' : '<span class="hidden sm:inline">Next&nbsp;</span>›'}</button>`
                : `<span class="min-h-[40px] px-3 inline-flex items-center text-sm font-semibold text-slate-300 bg-white border border-slate-100 rounded-xl" aria-hidden="true">${list.indexOf(current) === 0 ? '‹<span class="hidden sm:inline">&nbsp;Prev</span>' : '<span class="hidden sm:inline">Next&nbsp;</span>›'}</span>`;
            const here = sec.get(current);
            q('navtop').innerHTML = `${small(prev, label)}<button type="button" class="lk-menu min-h-[40px] px-3 inline-flex items-center gap-1.5 text-sm font-semibold text-slate-700 bg-white border border-slate-200 hover:border-indigo-300 rounded-xl" aria-expanded="false" title="All lessons of this level"><span class="whitespace-nowrap">Topic ${escapeHtml(String(nodeLabel(current, here)))}</span><span class="text-slate-400" aria-hidden="true">▾</span></button>${small(next, label)}`;
            q('side').hidden = true;
            q('prev').onclick = () => prev !== undefined && open(prev, true);
            q('next').onclick = () => next !== undefined && open(next, true);
            renderSide(current);
        }

        function showList(push) {
            current = null;
            if (push) history.pushState({}, '', url());
            q('view').classList.add('hidden');
            q('list').classList.remove('hidden');
            if (opts.onViewChange) opts.onViewChange(false);
            document.title = pageTitle;
            renderList();
        }

        function route(params) {
            const raw = params.get(param);
            if (raw && sec.get(toId(raw))) open(raw, false);
            else showList(false);
        }

        q('search').addEventListener('input', renderList);
        q('back').addEventListener('click', () => showList(true));
        q('done').addEventListener('click', async () => { await setDone(section, current, !isDone(section, current)); renderFooter(); });

        // ---------- Practice: check answers, score, and mark the lesson done when you pass ----------
        const PASS = 0.75;   // 3 of 4, 4 of 5, 5 of 6…
        let lastInput = null;
        function drillScore() {
            const items = [...q('body').querySelectorAll('[data-drill]')];
            if (!items.length) return;
            const answered = items.filter(li => li.dataset.result);
            const right = answered.filter(li => li.dataset.result === 'right').length;
            let box = q('body').querySelector('.lk-drill-score');
            if (!box) {
                box = document.createElement('div');
                box.className = 'lk-drill-score rounded-2xl p-4 text-center space-y-2';
                box.setAttribute('role', 'status');
                items[items.length - 1].closest('section, .lk-card, div').after(box);
            }
            if (answered.length < items.length) {
                box.className = 'lk-drill-score rounded-2xl p-3 text-center text-sm font-semibold text-slate-600 bg-slate-100';
                box.textContent = `${right} right so far · ${items.length - answered.length} to go`;
                return;
            }
            const passed = right / items.length >= PASS;
            box.className = `lk-drill-score rounded-2xl p-4 text-center space-y-2 ${passed ? 'bg-emerald-50 text-emerald-900' : 'bg-amber-50 text-amber-900'}`;
            box.innerHTML = `<div class="text-lg font-black">${passed ? '🎉' : '💪'} ${right} out of ${items.length} right</div>
                <div class="text-sm">${passed ? 'Lesson complete: it is marked as done.' : `Get ${Math.ceil(items.length * PASS)} right and the lesson is marked as done for you, or tap "Mark as done" below.`}</div>
                ${right < items.length ? '<button type="button" data-drill-retry class="min-h-[44px] px-4 text-sm font-bold bg-white border border-slate-200 hover:border-indigo-400 rounded-xl text-slate-800">Try the ones I missed again</button>' : ''}`;
            if (passed && !isDone(section, current)) setDone(section, current, true).then(renderFooter);
        }
        root.addEventListener('submit', (e) => {
            const form = e.target.closest('[data-drill-form]');
            if (!form) return;
            e.preventDefault();
            const li = form.closest('[data-drill]');
            const input = form.querySelector('input');
            const verdict = judgeAnswer(input.value, li.querySelector('template[data-question]').innerHTML, li.querySelector('template[data-answer]').innerHTML);
            if (verdict === 'empty') { input.focus(); return; }
            if (verdict === 'wrong' && !li.dataset.tries) { drillHint(li); drillScore(); return; }
            drillResult(li, verdict === 'right' && li.dataset.tries ? 'hint' : verdict);
            drillScore();
            const next = [...q('body').querySelectorAll('[data-drill]')].find(x => !x.dataset.result);
            if (next && li.dataset.result === 'right') next.querySelector('input').focus({ preventScroll: false });
        });
        root.addEventListener('focusin', (e) => { if (e.target.classList && e.target.classList.contains('lk-drill-input')) lastInput = e.target; });
        root.addEventListener('mousedown', (e) => { if (e.target.closest('[data-accent]')) e.preventDefault(); });   // keep the cursor in the box
        root.addEventListener('click', (e) => {
            const acc = e.target.closest('[data-accent]');
            if (acc) {
                const input = (lastInput && !lastInput.readOnly && root.contains(lastInput)) ? lastInput
                    : [...acc.closest('.lk-view, body').querySelectorAll('.lk-drill-input')].find(x => !x.readOnly);
                if (!input) return;
                const a = input.selectionStart ?? input.value.length, z = input.selectionEnd ?? a;
                input.value = input.value.slice(0, a) + acc.dataset.accent + input.value.slice(z);
                input.focus(); input.setSelectionRange(a + 1, a + 1);
                return;
            }
            const show = e.target.closest('[data-drill-show]');
            if (show) { drillResult(show.closest('[data-drill]'), 'shown'); drillScore(); return; }
            const retry = e.target.closest('[data-drill-retry]');
            if (retry) {
                const missed = [...q('body').querySelectorAll('[data-drill][data-result="wrong"]')];
                missed.forEach(li => {
                    delete li.dataset.result; delete li.dataset.tries;
                    li.className = 'border border-slate-200 rounded-xl p-3 space-y-2';
                    const input = li.querySelector('input'); input.readOnly = false; input.value = '';
                    li.querySelectorAll('form button').forEach(b => b.classList.remove('hidden'));
                    li.querySelector('[data-drill-result]').classList.add('hidden');
                });
                drillScore();
                if (missed[0]) { missed[0].scrollIntoView({ block: 'center' }); missed[0].querySelector('input').focus({ preventScroll: true }); }
            }
        });
        // « Topic 28 ▾ »: the other lessons of this level as a drop-down, like a Vocab topic
        const setMenu = (on) => {
            const side = q('side'), btn = root.querySelector('.lk-menu');
            side.hidden = !on; if (btn) btn.setAttribute('aria-expanded', on);
            const cur = on && side.querySelector('[aria-current="page"]');
            if (cur) { const box = cur.parentElement; box.scrollTop = Math.max(0, cur.offsetTop - box.offsetTop - box.clientHeight / 2); }
        };
        document.addEventListener('click', (e) => {
            if (e.target.closest('.lk-menu')) { setMenu(q('side').hidden); return; }
            if (!q('side').hidden && !e.target.closest('.lk-side')) setMenu(false);
        });
        document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && !q('side').hidden) { setMenu(false); root.querySelector('.lk-menu')?.focus(); } });
        root.addEventListener('click', (e) => {
            const lv = e.target.closest('[data-level]');
            if (lv) { level = lv.dataset.level; store.set(LEVEL_KEY, level); renderPath(); return; }
            const item = e.target.closest('[data-open]');
            if (item) { e.preventDefault(); open(item.dataset.open, true); return; }
            // Links to another lesson of this same section open in place
            const a = e.target.closest('.lk-body a[href]');
            if (a) {
                const href = a.getAttribute('href');
                const [path, query] = href.split('?');
                if (path === opts.pagePath && query) {
                    const p = new URLSearchParams(query);
                    if (p.get(param) && sec.get(toId(p.get(param)))) { e.preventDefault(); open(p.get(param), true); }
                }
            }
        });

        return { open, showList, route, renderList, search: (text) => { q('search').value = text; renderList(); } };
    }

    return { mount, judgeAnswer, INTERACTIVE, VOCAB_LESSONS, URLS, plain, loadInteractive, CONJ_HOME, COURSE_LEVELS, courseGet, isDone: (id) => { done = store.get('lessons_done', {}); return isDone('grammar', id); } };
})();
