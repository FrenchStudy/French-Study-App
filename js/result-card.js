// result-card.js - the results of a corrected answer, the same on Speaking and Writing (styles: css/look.css, nx-…):
//   score and NCLC blocks, marks per part, your text with each mistake to tap, things to work on, stronger French.
//   ResultCard.render(box, {
//     fb,            the AI's JSON: score, summary, strengths, corrections [{ wrong, right, why, type }], better?, corrected?,
//                    next_time?, level?, parts? { task, vocabulary, grammar, organisation } /5, work_on? [{ title, tip, before, after }]
//     text,          what the student said or wrote
//     tcf,           true for exam-style questions (shows the NCLC blocks)
//     skill,         'speaking' | 'writing' (the colour)
//     said,          the heading over the student's text
//     note,          a small line at the end (HTML)
//     again, next    { label, go } for the two buttons (no next: no button)
//   })
//   ResultCard.JSON_PARTS  the lines to add to the AI's JSON for the marks per part and the things to work on
(function () {
    const esc = (s) => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
    const SAY = '<svg class="nx-i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9.500v5h3.500L12 18.500v-13L7.500 9.500z" fill="currentColor"/><path d="M15.500 9a4 4 0 0 1 0 6M18 6.500a8 8 0 0 1 0 11"/></svg>';
    const COLOR = { speaking: '#f4876e', writing: '#f5b82e' };
    const PARTS = [['task', 'Task'], ['vocabulary', 'Vocabulary'], ['grammar', 'Grammar'], ['organisation', 'Organisation']];
    const JSON_PARTS = ` "parts": {"task": 0-5, "vocabulary": 0-5, "grammar": 0-5, "organisation": 0-5} (whole numbers, consistent with the score),
 "work_on": [{"title": "short name in simple English, e.g. Use si with the imparfait", "tip": "one short sentence in simple English: why it helps", "before": "a few of the learner's own words, or empty if it is missing", "after": "the same idea in better French"}] (the 3 changes that would raise the score most)`;
    // Each mistake is a yellow button; its correction shows beside the text
    function marked(text, corrections) {
        let html = '', pos = 0;
        const spots = corrections.map((c, i) => ({ i, wrong: String(c.wrong || ''), at: c.wrong ? text.indexOf(String(c.wrong)) : -1 })).filter(x => x.at >= 0).sort((a, b) => a.at - b.at);
        spots.forEach(({ i, wrong, at }) => {
            if (at < pos) at = text.indexOf(wrong, pos);
            if (at < 0) return;
            html += esc(text.slice(pos, at)) + `<button type="button" class="nx-mark" data-fix="${i}" aria-pressed="false">${esc(wrong)}</button>`;
            pos = at + wrong.length;
        });
        return html + esc(text.slice(pos));
    }
    const french = (title, text) => `<section class="nx-card space-y-2">
        <div class="nx-split"><h2 class="text-xl">${title}</h2><button type="button" data-rc-say="${esc(text)}" class="nx-btn nx-line">${SAY} Listen</button></div>
        <p lang="fr" class="text-lg leading-relaxed whitespace-pre-line">${esc(text)}</p></section>`;
    function render(box, o) {
        const fb = o.fb, text = String(o.text || ''), score = fb.score, now = NCLC.from20(score), C = COLOR[o.skill];
        const goal = Number(LocalStore.get('nclc_goal', 9)) || 9;
        const corr = Array.isArray(fb.corrections) ? fb.corrections.slice(0, 12) : [];
        const spot = (c) => { const i = text.indexOf(String(c.wrong || ' ')); return i < 0 ? 1e9 : i; };
        corr.sort((x, y) => spot(x) - spot(y));   // in the order of the text
        const parts = fb.parts && typeof fb.parts === 'object' ? PARTS.map(([k, n]) => [n, Math.round(Number(fb.parts[k]))]).filter(([, v]) => v >= 0 && v <= 5) : [];
        const work = (Array.isArray(fb.work_on) ? fb.work_on : []).filter(w => w && w.title).slice(0, 3);
        const good = Array.isArray(fb.strengths) ? fb.strengths : [];
        const texts = (fb.corrected ? french('Your text, corrected', fb.corrected) : '') + (fb.better ? french('Your ideas, in stronger French', fb.better) : '');
        const side = good.length || fb.next_time ? `<section class="nx-good">${good.length ? `<h2 class="text-xl">You did this well</h2><ul>${good.map(x => `<li><span>${esc(x)}</span></li>`).join('')}</ul>` : ''}
            ${fb.next_time ? `<h2 class="text-xl ${good.length ? 'mt-4' : ''}">Next time</h2><p class="mt-1">${esc(fb.next_time)}</p>` : ''}</section>` : '';
        box.innerHTML = `
            <section class="nx-score nx-t-${o.skill}" aria-label="Your feedback">
                <div class="nx-score-n"><span>Your score</span><b>${score}<small> / 20</small></b>${o.tcf ? `<span class="font-semibold">${NCLC.about(now)}</span>` : ''}</div>
                <div class="min-w-0">
                    <h2>${esc(fb.summary || 'Your feedback')}</h2>
                    ${o.tcf ? `<div class="nx-scale" aria-hidden="true">${[4, 5, 6, 7, 8, 9, 10].map(n => `<span class="${n === goal ? 'nx-goal' : ''}${n === now ? ' nx-now' : ''}"><i${n <= now ? ` style="background:${C}"` : ''}></i>${n}</span>`).join('')}</div>
                    <p class="mt-2">The green box is your goal. You need ${NCLC.need('writing', goal) || 14}/20 for ${NCLC.label(goal)}.</p>` : ''}
                    ${fb.level ? `<p class="mt-2">Your French here is at about <b>${esc(fb.level)}</b> level.</p>` : ''}
                </div>
            </section>
            ${parts.length ? `<section class="nx-card nx-parts" aria-label="Marks">${parts.map(([n, v]) => `<div><span><b>${n}</b>${v}/5</span><p aria-hidden="true">${[1, 2, 3, 4, 5].map(i => `<i${i <= v ? ` style="background:${C}"` : ''}></i>`).join('')}</p></div>`).join('')}</section>` : ''}
            <section class="space-y-3">
                <div><h2 class="text-2xl">${o.said}</h2>${corr.length ? '<p class="text-slate-600">Tap a yellow part to see the correction.</p>' : ''}</div>
                <div class="nx-fixes"><div class="nx-card nx-said" lang="fr">${marked(text, corr)}</div>
                ${corr.length ? '<div data-rc-fix class="nx-card nx-fix" aria-live="polite"></div>' : '<div class="nx-good font-semibold">No mistakes found. Bravo !</div>'}</div>
            </section>
            ${work.length ? `<section class="space-y-3"><h2 class="text-2xl">${['', 'One thing', 'Two things', 'Three things'][work.length]} to work on</h2>
                <div class="nx-three">${work.map(w => `<div class="nx-card"><h3 class="text-xl">${esc(w.title)}</h3><p class="text-slate-600">${esc(w.tip || '')}</p>
                    ${w.after ? `<div class="nx-ba" lang="fr">${w.before ? `<p>${esc(w.before)}</p>` : ''}<p>${esc(w.after)}</p></div>` : ''}</div>`).join('')}</div></section>` : ''}
            ${texts || side ? `<div class="nx-fixes">${texts ? `<div class="space-y-4 min-w-0">${texts}</div>` : ''}${side}</div>` : ''}
            ${o.note ? `<p class="text-sm text-slate-500">${o.note}</p>` : ''}
            <div class="flex flex-wrap gap-2"><button type="button" data-rc-again class="nx-btn nx-yellow">${esc(o.again.label)}</button>${o.next ? `<button type="button" data-rc-next class="nx-btn nx-line">${esc(o.next.label)}</button>` : ''}${corr.length ? '<a href="mistakes.html" class="nx-btn nx-line">Practise my mistakes</a>' : ''}</div>`;
        box.classList.remove('hidden');
        const showFix = (i, tapped) => {
            i = (i + corr.length) % corr.length;
            const c = corr[i], p = box.querySelector('[data-rc-fix]');
            p.innerHTML = `<p class="text-slate-600">Correction ${i + 1} of ${corr.length}${c.type ? ', ' + esc(c.type) : ''}</p><s lang="fr">${esc(c.wrong || '')}</s><strong lang="fr">${esc(c.right || '')}</strong>
                <p class="mt-2">${esc(c.why || '')}</p>
                <div class="flex flex-wrap gap-2 mt-4">${corr.length > 1 ? `<button type="button" class="nx-btn nx-line" data-fix="${i - 1}">Previous</button><button type="button" class="nx-btn nx-solid" style="min-height:48px" data-fix="${i + 1}">Next</button>` : ''}
                <button type="button" class="nx-btn nx-line" data-rc-say="${esc(c.right || '')}">${SAY} Listen</button></div>`;
            box.querySelectorAll('.nx-mark').forEach(b => b.setAttribute('aria-pressed', String(Number(b.dataset.fix) === i)));
            if (tapped) p.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
        };
        if (corr.length) showFix(0);
        box.onclick = (e) => {
            const b = e.target.closest('button'); if (!b) return;
            if (b.dataset.fix !== undefined) showFix(Number(b.dataset.fix), b.classList.contains('nx-mark'));
            else if (b.dataset.rcSay !== undefined) speakFrench(b.dataset.rcSay);
            else if (b.dataset.rcAgain !== undefined) o.again.go();
            else if (b.dataset.rcNext !== undefined && o.next) o.next.go();
        };
    }
    window.ResultCard = { render, JSON_PARTS };
})();
