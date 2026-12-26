// mistakes.js - every correction the AI made in your speaking and writing, grouped by rule, to practise again (mistakes.html).
// Where they come from: the answers kept in the account (speaking_attempts, writing_attempts) and on this device
// (speak_attempts, writing_attempts, speak_results, writing_results). Nothing new is saved in the database.
//   Mistakes.RULES                  key -> [name, Grammar lesson id or '', one-line reminder]
//   Mistakes.PROMPT                 the line that asks the AI for the rule of each correction
//   Mistakes.load()                 -> Promise of the list [{ key, wrong, right, why, rule, sentence, skill, times, last }]
//   Mistakes.local()                the same from this device only, at once
//   Mistakes.state(key)             { box, due, hidden } (spaced repetition: 0, 1, 3, 7, 21 days, like Vocabulary)
//   Mistakes.answer(key, ok)        right: comes back later; wrong: comes back today
//   Mistakes.hide(key)              "this correction is wrong": never shown again
//   Mistakes.due(list)              the ones to practise now: the rules you break most often first
// The boxes are in mistake_box, synced with the account (ProgressSync in config.js).
(function () {
    const DAY = 864e5, WAIT = { 1: 0, 2: 1, 3: 3, 4: 7, 5: 21 };
    const RULES = {
        quantity: ['beaucoup de, trop de, assez de', 30, 'After a quantity, use de (d’): never des, du or de la.'],
        article: ['le, la, un, une, du, des', 2, 'Check the little word before every noun.'],
        gender: ['Masculine or feminine', 1, 'Learn each noun with le or la.'],
        agreement: ['Adjective endings', 8, 'The adjective follows its noun: feminine -e, plural -s.'],
        place: ['à, en, dans, chez…', 10, 'à + city, en + feminine country, au + masculine country, chez + person.'],
        verbprep: ['Verbs with à or de', 45, 'Learn the verb with its little word: penser à, avoir besoin de.'],
        time: ['depuis, pendant, il y a', 28, 'depuis + still true now; pendant + finished; il y a = ago.'],
        present: ['Verb endings, present', 5, 'je -e, tu -es, nous -ons, vous -ez, ils -ent.'],
        pasttense: ['Passé composé', 15, 'avoir or être + past participle.'],
        imperfect: ['Passé composé or imparfait', 17, 'One event: passé composé. Description or habit: imparfait.'],
        participle: ['Past participle endings', 36, 'With être, the participle agrees with the subject.'],
        future: ['Futur', 23, 'Infinitive + -ai, -as, -a, -ons, -ez, -ont.'],
        conditional: ['Conditionnel', 33, 'Future stem + -ais, -ais, -ait, -ions, -iez, -aient.'],
        si: ['Si…', 34, 'Si + imparfait, then conditionnel. Never si + -rais.'],
        subjunctive: ['Subjonctif', 35, 'After il faut que, bien que, pour que, avant que.'],
        infinitive: ['Infinitive after a verb', 24, 'After pouvoir, vouloir, devoir, aller, pour, sans: the infinitive.'],
        pronoun: ['le, la, lui, leur, y, en', 19, 'The pronoun goes before the verb.'],
        reflexive: ['Reflexive verbs', 18, 'je me, tu te, il se, nous nous, vous vous, ils se.'],
        relative: ['qui, que, dont, où', 38, 'qui + verb; que + subject; dont = de + noun.'],
        negation: ['ne … pas', 6, 'ne before the verb, pas after it. After pas: de.'],
        question: ['Asking questions', 7, 'Est-ce que… ? or Pourriez-vous… ?'],
        compare: ['plus, moins, mieux', 21, 'bon → meilleur, bien → mieux.'],
        elision: ['que → qu’, je → j’', '', 'Before a vowel sound: qu’, j’, l’, d’, n’, s’il.'],
        order: ['Word order', 22, 'Most adverbs go right after the verb.'],
        tuvous: ['tu or vous', 4, 'Choose one and keep it in the whole answer.'],
        connector: ['Linking words', 46, 'Join your ideas: car, donc, en revanche, bien que.'],
        word: ['The right word', 76, 'Learn the word in its sentence, not alone.'],
        spelling: ['Spelling and accents', '', 'Read your text once only for accents.'],
        style: ['More natural French', 69, 'Correct, but a French person would say it another way.'],
        other: ['Other grammar', '', 'Read why, then say the right sentence out loud.']
    };
    const PROMPT = ` In each correction also add "rule": the one key that fits best among ${Object.keys(RULES).join(', ')} (quantity = beaucoup de; place = prepositions of place; verbprep = a verb with à or de; word = wrong word or false friend; tuvous = tu and vous mixed).`;
    const get = (k, d) => { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch (e) { return d; } };
    const set = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} };
    const tidy = (s) => String(s || '').replace(/[’‘]/g, "'").replace(/\s+/g, ' ').trim();
    const low = (s) => tidy(s).toLowerCase().replace(/^[«"“\s]+|[\s.,;:!?»"”…]+$/g, '');
    const bare = (s) => low(s).normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, ' ').trim();

    // Older corrections have no rule: work it out from the words and the explanation
    function ruleOf(c) {
        if (RULES[c.rule]) return c.rule;
        const w = low(c.wrong), r = low(c.right), y = String(c.why || '').toLowerCase(), t = String(c.type || '').toLowerCase(), has = (re) => re.test(y);
        if (/\b(beaucoup|trop|assez|peu|plus|moins|tant|autant|combien|plupart)\b.*\b(de|d')/.test(r) && /\b(des|du|de la|de l'|de les)\b/.test(w)) return 'quantity';
        if (bare(w) === bare(r) || t === 'spelling' || has(/spelling|accent mark|missing accent/)) return /\b(que|je|le|la|de|ne|se|si|me|te) [aeiouyhéèê]/.test(w) && /'/.test(r) ? 'elision' : 'spelling';
        if (has(/elision|vowel sound|before a vowel/) || (/\b(que|je|le|la|de|ne|se|si|me|te) [aeiouyhéèê]/.test(w) && w.replace(/\b(\w+?)[aei] /g, '$1') === r.replace(/'/g, ''))) return 'elision';
        if (has(/subjunctive|subjonctif/)) return 'subjunctive';
        if (/\bsi\b|\bs'il/.test(w + ' ' + r) && has(/\bsi\b|imparfait|condition/)) return 'si';
        if (has(/conditional|conditionnel/)) return 'conditional';
        if (has(/depuis|pendant|il y a/)) return 'time';
        if (has(/imparfait|imperfect/)) return 'imperfect';
        if (has(/past participle|participe passé/) && has(/agree|accord/)) return 'participle';
        if (has(/passé composé|auxiliary|past participle/)) return 'pasttense';
        if (has(/\bfutur/)) return 'future';
        if (has(/preposition/) && has(/countr|city|cities|masculine|feminine|place/)) return 'place';
        if (has(/pronoun/) && !has(/relative|reflexive|pronominal/)) return 'pronoun';
        if (has(/infinitive/)) return 'infinitive';
        if (has(/reflexive|pronominal/)) return 'reflexive';
        if (has(/relative|\bdont\b/)) return 'relative';
        if (has(/negation|negative|ne\s*(\.\.\.|…)\s*pas|\bne\b.*\bpas\b/)) return 'negation';
        if (has(/tu and vous|tu or vous|vous.*\btu\b|\btu\b.*vous/)) return 'tuvous';
        if (has(/masculine|feminine|gender/)) return t === 'agreement' || has(/adjective/) ? 'agreement' : 'gender';
        if (has(/comparative|superlative|meilleur|mieux/)) return 'compare';
        if (has(/question/)) return 'question';
        if (has(/pronoun/)) return 'pronoun';
        if (has(/preposition/)) return has(/verb|takes|followed by|needs/) ? 'verbprep' : 'place';
        if (has(/article|partitive/)) return 'article';
        if (has(/word order|position|placed|goes (before|after)/)) return 'order';
        if (has(/connector|linking/)) return 'connector';
        if (t === 'agreement' || has(/agree|plural|singular/)) return has(/verb|subject/) ? 'present' : 'agreement';
        if (t === 'conjugation' || has(/conjugat|present tense|verb ending|verb form/)) return 'present';
        if (t === 'vocabulary' || has(/false friend|wrong word|means/)) return 'word';
        if (t === 'style' || has(/natural|formal|informal/)) return 'style';
        return 'other';
    }
    function sentenceOf(text, wrong) {
        const part = String(text || '').split(/(?<=[.!?…])\s+|\n+/).find(s => tidy(s).includes(tidy(wrong)));
        const s = part ? tidy(part).replace(/^(Candidat[e]?|Vous|Moi|You|Me|Candidate)\s*:\s*/i, '') : '';
        return s.length > 260 ? '' : s;
    }
    // rows: [{ skill, id, at, text, feedback }]
    function build(rows) {
        const M = new Map(), seen = new Set();
        rows.sort((a, b) => b.at - a.at).forEach(a => {
            const list = a.feedback && Array.isArray(a.feedback.corrections) ? a.feedback.corrections : [];
            const stamp = a.skill + a.id + '|' + tidy(a.text).slice(0, 80);   // the same answer can be both in the account and on the device
            if (!list.length || seen.has(stamp)) return;
            seen.add(stamp);
            list.forEach(c => {
                const w = low(c && c.wrong), r = low(c && c.right);
                if (!w || !r || w === r || w.length > 160) return;
                if (a.skill === 'speaking' && bare(w) === bare(r)) return;   // the microphone writes the accents and commas, not you
                const key = w + ' > ' + r, m = M.get(key);
                if (m) { m.times++; if (!m.sentence) m.sentence = sentenceOf(a.text, c.wrong); return; }
                M.set(key, { key, wrong: tidy(c.wrong), right: tidy(c.right), why: tidy(c.why), rule: ruleOf(c), sentence: sentenceOf(a.text, c.wrong), skill: a.skill, times: 1, last: a.at, href: `${a.skill}.html?task=${encodeURIComponent(a.id)}` });
            });
        });
        const box = get('mistake_box', {});
        return [...M.values()].filter(m => !(box[m.key] && box[m.key].hidden));
    }
    function localRows() {
        const out = [], skills = [['speaking', 'speak_attempts', 'speak_results'], ['writing', 'writing_attempts', 'writing_results']];
        skills.forEach(([skill, A, R]) => {
            Object.entries(get(A, {})).forEach(([id, v]) => (Array.isArray(v) ? v : []).forEach(a => out.push({ skill, id, at: a.at || 0, text: a.said || a.text || '', feedback: a.feedback })));
            Object.entries(get(R, {})).forEach(([id, r]) => { if (r && r.feedback) out.push({ skill, id, at: r.at || 0, text: r.text || '', feedback: r.feedback }); });
        });
        return out;
    }
    const local = () => build(localRows());
    async function load() {
        const rows = localRows(), db = window.mySupabase;
        try {
            const session = await Account.session();
            if (session && db) await Promise.all([['speaking', 'speaking_attempts', 'said'], ['writing', 'writing_attempts', 'text']].map(async ([skill, table, col]) => {
                const { data, error } = await db.from(table).select(`question_id, ${col}, feedback, created_at`).order('created_at', { ascending: false }).limit(300);
                if (!error) (data || []).forEach(a => rows.push({ skill, id: a.question_id, at: Date.parse(a.created_at) || 0, text: a[col] || '', feedback: a.feedback }));
            }));
        } catch (e) { /* offline: this device's answers are enough */ }
        const list = build(rows);
        set('mistake_count', { due: due(list).length, at: Date.now() });
        return list;
    }
    const state = (key) => get('mistake_box', {})[key] || { box: 0, due: 0 };
    function write(key, v) { const B = get('mistake_box', {}); B[key] = Object.assign({ at: Date.now() }, v); set('mistake_box', B); }
    function answer(key, ok) {
        const box = ok ? Math.min(5, Math.max(1, state(key).box || 0) + 1) : 1;
        write(key, { box, due: Date.now() + WAIT[box] * DAY });
        if (typeof Activity !== 'undefined') Activity.record();
    }
    const hide = (key) => write(key, { box: 0, due: 0, hidden: true });
    const fixed = (m) => state(m.key).box >= 4;
    function groups(list) {
        const G = {};
        list.forEach(m => { const g = G[m.rule] = G[m.rule] || { rule: m.rule, items: [], times: 0, fixed: 0 }; g.items.push(m); g.times += m.times; if (fixed(m)) g.fixed++; });
        // style and spelling go last: the grammar rules raise the mark most
        const late = (g) => g.rule === 'style' || g.rule === 'spelling' ? 1 : 0;
        return Object.values(G).sort((a, b) => late(a) - late(b) || (b.times - a.times) || b.items.length - a.items.length);
    }
    function due(list) {
        const now = Date.now(), order = {}; groups(list).forEach((g, i) => { order[g.rule] = i; });
        return list.filter(m => state(m.key).due <= now).sort((a, b) => order[a.rule] - order[b.rule] || b.times - a.times || b.last - a.last);
    }
    // 'ok' the same words, 'accent' only the accents differ, 'no' something else
    function compare(typed, right) {
        const a = low(typed), b = low(right);
        if (a === b) return 'ok';
        return bare(a) === bare(b) && bare(a) ? 'accent' : 'no';
    }
    window.Mistakes = { RULES, PROMPT, load, local, state, answer, hide, fixed, groups, due, compare, ruleOf };
})();
