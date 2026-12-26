// Tâche 2 (role-play) model answers for the past-exam questions in Speaking → Questions.
// content/tcf/s2-models.json (tools/exam-bank/s2_models.py), keyed by the past-exam number:
// o opening, q [French, English, question form], r reactions, c closing, w [French, English] words.
// Each question names its form (est-ce que, inversion, conditionnel…) so the variety is visible.
(function () {
    const esc = (s) => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
    const say = (t, label) => `<button type="button" data-say="${esc(t)}" class="shrink-0 w-9 h-9 rounded-full bg-indigo-50 hover:bg-indigo-100 text-indigo-700 text-sm" aria-label="${esc(label || 'Listen')}"><svg class="nx-i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9.500v5h3.500L12 18.500v-13L7.500 9.500z" fill="currentColor"/><path d="M15.500 9a4 4 0 0 1 0 6M18 6.500a8 8 0 0 1 0 11"/></svg></button>`;
    const line = (t, label, extra) => `<div class="bg-white border border-amber-200 rounded-xl p-3 flex gap-2 items-start">${say(t)}<div class="min-w-0"><b class="block text-xs font-bold text-rose-700">${esc(label)}</b><p lang="fr" class="text-base text-slate-900 leading-relaxed">${esc(t)}</p>${extra || ''}</div></div>`;
    function modelHtml(m) {
        return `<p class="text-sm text-amber-900">You ask the questions. The red label names the question form: mix them to show variety. React briefly after each answer.</p>
            ${line(m.o, '1. Greet and explain why you are there')}
            <div class="space-y-2"><b class="block text-sm text-amber-900">2. Your questions (${m.q.length})</b>
            ${m.q.map((q, i) => line(q[0], `${i + 1}. ${q[2]}`, `<p class="text-sm text-slate-500">${esc(q[1])}</p>`)).join('')}</div>
            <div class="bg-white border border-amber-200 rounded-xl p-3 space-y-1"><b class="block text-sm text-slate-900">3. React to the answers</b>
            ${m.r.map(r => `<div class="flex gap-2 items-center">${say(r)}<span lang="fr" class="text-slate-800">${esc(r)}</span></div>`).join('')}</div>
            ${line(m.c, '4. Thank and close politely')}`;
    }
    const text = (m) => [m.o, ...m.q.map(q => q[0]), m.c].join(' ');
    function wordsHtml(m) {
        return `${window.StarWords ? StarWords.helpHtml() : ''}<ul class="divide-y divide-slate-100">${m.w.map(w => `<li class="py-2 flex gap-2 items-center">${say(w[0], 'Listen to ' + w[0])}<span class="flex-1 min-w-0"><b lang="fr" class="text-slate-900">${esc(w[0])}</b> <span class="text-slate-500">· ${esc(w[1])}</span></span>${(window.StarWords ? StarWords.btn(w[0], w[1], '') : '')}</li>`).join('')}</ul>`;
    }
    let p = null;
    const models = () => p || (p = fetch('content/tcf/s2-models.json').then(r => r.ok ? r.json() : {}).catch(() => { p = null; return {}; }));
    window.S2Models = { models, modelHtml, wordsHtml, text };
})();
