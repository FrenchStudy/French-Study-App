// w-models.js - the writing page's help for the TCF Canada writing tasks:
//   the plan of each task (🧱 Structure), useful phrases you can tap into your text (💬 Phrases),
//   and the written model answers of the past-exam questions (content/tcf/w-models.json, made by
//   tools/exam-bank/w_models.py) with their words to reuse (🔤 Words, each with ☆ for Vocab).
//   WModels.load()                 the model answers (cached)
//   WModels.of(task)               the model for a writing task object ({ task: 'W1', examNo: 3 }), or null
//   WModels.planHtml(tk)           the plan of Tâche tk ('W1' | 'W2' | 'W3')
//   WModels.phrasesHtml(tk)        tap-to-insert phrases (buttons with data-insert)
//   WModels.modelHtml(m, tk)       the model answer, part by part, with 🔊 on each part
//   WModels.wordsHtml(m)           the model's words, with 🔊 and ☆
(function () {
    const esc = (s) => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
    let cache = null;
    async function load() {
        if (cache) return cache;
        try { const r = await fetch('content/tcf/w-models.json'); cache = r.ok ? await r.json() : {}; } catch (e) { cache = {}; }
        return cache;
    }
    const keyOf = (t) => t && /^W[123]$/.test(t.task || '') && t.examNo ? `${t.task}.${t.examNo}` : '';
    const of = (t) => (cache && cache[keyOf(t)]) || null;
    const has = (task, n) => !!(cache && cache[`${task}.${n}`]);

    // The parts of each task, in the order of the model answers' paragraphs: [label, what to write, words]
    const PLAN = {
        W1: [
            ['Salutation', 'Greet the reader named in the task: « Salut Ali, » for a friend, « Madame, Monsieur, » for someone you do not know.', ''],
            ['Pourquoi j\'écris', 'One or two sentences: why you are writing (invite, answer, describe, ask).', ''],
            ['Les détails', 'Answer every point in brackets in the task (lieu, date, prix…), with precise details: names, times, prices.', '50–70'],
            ['Ce que je demande', 'Ask for an answer, propose something or offer help.', ''],
            ['Formule de fin', 'Close and sign: « À bientôt, » / « Bises, » for a friend, « Cordialement, » for someone you do not know.', '']
        ],
        W2: [
            ['Introduction', 'Say what you are going to talk about, and when/where it happened.', '20–30'],
            ['Mon expérience', 'Tell the story in the past: passé composé for the events, imparfait for the description. Add details.', '50–60'],
            ['Mon avis', 'Your opinion and feelings, with a reason or an example. Include a « mais » (a limit, a difficulty).', '30–40'],
            ['Conclusion', 'One or two sentences: what you learned, or advice to the readers.', '15–20']
        ],
        W3: [
            ['Partie 1 · Synthèse', 'Sum up BOTH documents neutrally, in your own words (do not copy sentences), with a contrast word: « en revanche », « au contraire ». No « je » here.', '40–60'],
            ['Partie 2 · Mon avis + argument 1', 'Give your opinion clearly, then a first argument with an example.', '30–40'],
            ['Argument 2', 'A second argument (« De plus », « Ensuite »), or a concession (« Certes… mais… »).', '30–40'],
            ['Conclusion', 'Sum up your position in one or two sentences, with a nuance.', '15–25']
        ]
    };
    const TOTAL = { W1: '60–120 words', W2: '120–150 words', W3: '120–180 words (part 1: 40–60, part 2: 80–120)' };
    const TIPS = {
        W1: ['Use « tu » for a friend, « vous » for anyone else, and keep it the same everywhere.', 'Answer each point in brackets: the examiner checks them one by one.', 'About 90–110 words is a safe target.'],
        W2: ['Give your article a short title.', 'Mix tenses correctly: « Je suis allé(e)… Il faisait beau… »', 'Write about 140 words: the examiner wants an opinion, not only a story.'],
        W3: ['Part 1 is a summary: no personal opinion, no « je ».', 'Reformulate: « réduire les dépenses » → « faire des économies ».', 'Part 2: a clear opinion, two arguments, one example, a conclusion.']
    };
    function planHtml(tk) {
        const P = PLAN[tk]; if (!P) return '';
        return `<div class="space-y-2">
            <p class="text-sm text-slate-600"><b class="text-slate-900">${tk === 'W1' ? 'Tâche 1 · Message' : tk === 'W2' ? 'Tâche 2 · Article' : 'Tâche 3 · Two documents'}</b> · ${TOTAL[tk]}</p>
            <ol class="space-y-2">${P.map(([l, d, n], i) => `<li class="flex gap-2"><span class="shrink-0 w-6 h-6 rounded-full bg-indigo-600 text-white text-xs font-black flex items-center justify-center">${i + 1}</span>
                <span class="min-w-0"><b lang="fr" class="text-slate-900">${esc(l)}</b>${n ? ` <span class="text-xs text-slate-500">· ${n} words</span>` : ''}<span class="block text-sm text-slate-600">${esc(d)}</span></span></li>`).join('')}</ol>
            <ul class="text-sm text-slate-700 bg-amber-50 border border-amber-200 rounded-xl p-3 space-y-1">${TIPS[tk].map(x => `<li>${esc(x)}</li>`).join('')}</ul>
        </div>`.replace(/« /g, '«\u00a0').replace(/ »/g, '\u00a0»');   // the French quotes stay with their words
    }

    // Phrases by part of the text: [group, [[fr, en], …]]
    const PHRASES = {
        W1: [
            ['Commencer', [['Salut Ali,', 'Hi Ali,'], ['Chers amis,', 'Dear friends,'], ['Madame, Monsieur,', 'Dear Sir or Madam,'], ['Merci pour ton message !', 'Thanks for your message!'], ['Je t\'écris pour…', 'I am writing to…'], ['J\'ai une bonne nouvelle à t\'annoncer :', 'I have some good news:'], ['Suite à votre annonce,', 'Following your advert,']]],
            ['Inviter, proposer', [['Je voudrais t\'inviter à…', 'I would like to invite you to…'], ['Ça te dirait de… ?', 'Would you like to…?'], ['Je te propose de…', 'I suggest that we…'], ['Rendez-vous le samedi 5 à 19 h', 'Let\'s meet on Saturday the 5th at 7 pm'], ['La fête aura lieu chez moi', 'The party will take place at my place']]],
            ['Décrire, informer', [['Il se trouve à dix minutes de…', 'It is ten minutes from…'], ['Il y a… / On peut…', 'There is… / You can…'], ['Ça coûte… par personne', 'It costs… per person'], ['C\'est ouvert de 9 h à 18 h', 'It is open from 9 am to 6 pm'], ['Le plus pratique, c\'est…', 'The most practical is…'], ['Je te conseille de…', 'I advise you to…']]],
            ['Demander, finir', [['Peux-tu me confirmer avant… ?', 'Can you confirm before…?'], ['Dis-moi si tu es partant(e)', 'Tell me if you\'re in'], ['N\'hésite pas à m\'appeler', 'Don\'t hesitate to call me'], ['Pourriez-vous m\'indiquer… ?', 'Could you tell me…?'], ['J\'ai hâte de te voir !', 'I can\'t wait to see you!'], ['À très bientôt,', 'See you very soon,'], ['Bises,', 'Love,'], ['Cordialement,', 'Kind regards,']]]
        ],
        W2: [
            ['Commencer', [['Je voudrais vous raconter…', 'I would like to tell you about…'], ['Il y a deux ans,', 'Two years ago,'], ['L\'été dernier,', 'Last summer,'], ['Je n\'oublierai jamais…', 'I will never forget…']]],
            ['Raconter', [['Au début,', 'At first,'], ['Ensuite, / Puis,', 'Then,'], ['Tout à coup,', 'Suddenly,'], ['Pendant que…', 'While…'], ['Finalement,', 'In the end,'], ['C\'était la première fois que…', 'It was the first time that…']]],
            ['Donner son avis', [['Ce que j\'ai le plus aimé, c\'est…', 'What I liked most was…'], ['Selon moi, / À mon avis,', 'In my opinion,'], ['J\'ai trouvé cette expérience…', 'I found this experience…'], ['Cela m\'a permis de…', 'It allowed me to…'], ['Bien sûr, tout n\'était pas parfait :', 'Of course, not everything was perfect:'], ['En revanche,', 'On the other hand,']]],
            ['Conclure', [['Bref,', 'In short,'], ['Je vous conseille vivement de…', 'I strongly recommend…'], ['Si c\'était à refaire, je…', 'If I had to do it again, I would…'], ['Je ne regrette rien.', 'I have no regrets.']]]
        ],
        W3: [
            ['Partie 1 · résumer', [['Les deux documents traitent de…', 'Both documents deal with…'], ['Selon le premier document,', 'According to the first document,'], ['L\'auteur du premier texte affirme que…', 'The author of the first text claims that…'], ['Le second, en revanche, souligne que…', 'The second, on the other hand, stresses that…'], ['Au contraire,', 'On the contrary,'], ['Les deux auteurs s\'accordent sur…', 'Both authors agree on…']]],
            ['Partie 2 · donner son avis', [['Pour ma part, je pense que…', 'For my part, I think that…'], ['Je partage l\'avis du…', 'I share the view of…'], ['À mon sens,', 'In my view,'], ['Je suis convaincu(e) que…', 'I am convinced that…']]],
            ['Argumenter', [['D\'abord, / Tout d\'abord,', 'First,'], ['De plus, / En outre,', 'Moreover,'], ['Par exemple,', 'For example,'], ['En effet,', 'Indeed,'], ['C\'est pourquoi…', 'That is why…'], ['Certes…, mais…', 'Admittedly…, but…'], ['Toutefois, / Néanmoins,', 'However, / Nevertheless,']]],
            ['Conclure', [['En conclusion,', 'In conclusion,'], ['En somme,', 'All in all,'], ['Finalement,', 'Ultimately,'], ['L\'essentiel est de…', 'The main thing is to…']]]
        ]
    };
    function phrasesHtml(tk) {
        const G = PHRASES[tk]; if (!G) return '';
        return `<p class="text-xs text-slate-500">Tap a phrase to add it to your text.</p>${G.map(([g, list]) => `<div class="space-y-1.5">
            <h3 class="text-xs font-bold uppercase tracking-wide text-slate-500 pt-1">${esc(g)}</h3>
            ${list.map(([fr, en]) => `<button type="button" data-insert="${esc(fr)}" class="w-full text-left px-3 py-2 rounded-xl bg-slate-50 hover:bg-indigo-50 border border-slate-100"><span lang="fr" class="block text-sm font-semibold text-slate-900">${esc(fr)}</span><span class="block text-xs text-slate-500">${esc(en)}</span></button>`).join('')}
        </div>`).join('')}`;
    }

    const sayBtn = (text, label) => `<button type="button" data-w-say="${esc(text)}" class="shrink-0 w-9 h-9 rounded-full bg-indigo-50 hover:bg-indigo-100 text-indigo-700" aria-label="${esc(label)}"><svg class="nx-i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9.500v5h3.500L12 18.500v-13L7.500 9.500z" fill="currentColor"/><path d="M15.500 9a4 4 0 0 1 0 6M18 6.500a8 8 0 0 1 0 11"/></svg></button>`;
    function modelHtml(m, tk) {
        const P = PLAN[tk] || [];
        return `${m.t ? `<p lang="fr" class="text-lg font-black text-slate-900">${esc(m.t)}</p>` : ''}
            <div class="space-y-2">${m.a.map((p, i) => `<div class="flex gap-2 items-start bg-white border border-amber-200 rounded-xl p-3">${sayBtn(p, 'Listen to this part')}
                <div class="min-w-0">${P[i] ? `<span class="block text-xs font-bold text-rose-700">${i + 1}. ${esc(P[i][0])}</span>` : ''}<p lang="fr" class="text-base text-slate-900 leading-relaxed whitespace-pre-line">${esc(p)}</p></div></div>`).join('')}</div>`;
    }
    function wordsHtml(m) {
        if (!m || !(m.w || []).length) return '';
        return `${window.StarWords ? StarWords.helpHtml() : ''}<ul class="divide-y divide-slate-100">${m.w.map(w => `<li class="py-2 flex gap-2 items-center">${sayBtn(w[0], 'Listen to ' + w[0])}
            <span class="flex-1 min-w-0"><b lang="fr" class="text-slate-900">${esc(w[0])}</b> <span class="text-slate-500">· ${esc(w[1])}</span></span>${window.StarWords ? StarWords.btn(w[0], w[1]) : ''}</li>`).join('')}</ul>`;
    }
    window.WModels = { load, of, has, keyOf, PLAN, planHtml, phrasesHtml, modelHtml, wordsHtml };
})();
