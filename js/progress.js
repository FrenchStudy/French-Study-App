// progress.js - « Your progress » (this device): words known, words to review, grammar lessons, exam questions,
// the streak, and topics / lessons done per level. Shown on progress.html.
// Needs config.js (LocalStore, Activity), js/lessons-index.js (LESSON_INDEX) and js/tcf.js (optional).
// window.Progress.render(el, level)
(function () {
const LEVELS = ['A1', 'A2', 'B1', 'B2', 'C1', 'C2'];
const LEVEL_NAMES = { A1: 'Beginner', A2: 'Elementary', B1: 'Intermediate', B2: 'Upper intermediate', C1: 'Advanced', C2: 'Mastery' };
const esc = (s) => { const d = document.createElement('div'); d.textContent = String(s ?? ''); return d.innerHTML; };

function render(el, level) {
    const IX = window.LESSON_INDEX;
    if (!el || !IX) return;
    const done = LocalStore.get('lessons_done', {});
    const lessonKey = (id) => typeof id === 'string' ? 'c:' + id.slice(1) : 'g:' + id;
    const course = Object.fromEntries(IX.course);
    const lessonsTotal = IX.course.reduce((a, [, items]) => a + items.length, 0);
    const lessonsDone = IX.course.reduce((a, [, items]) => a + items.filter(([id]) => done[lessonKey(id)]).length, 0);
    const stats = LocalStore.get('vocab_topic_stats', {});
    const finished = (n) => { const s = stats['theme:' + n]; return s && s.total && s.known >= s.total; };
    const vocab = LocalStore.get('vocab_progress', {});
    const known = Object.values(vocab).filter(p => p && p.box >= 4).length;
    const due = Object.values(LocalStore.get('vocab_words', {})).filter(w => vocab[w.key] && vocab[w.key].box && vocab[w.key].due <= Date.now()).length;
    const examN = window.TCF ? TCF.practised().size : 0;
    const streak = Activity.streak(), todayN = Activity.today();
    const row = (href, art, value, total, label, color) => `<a href="${href}" class="nx-line-row"><span class="nx-ic nx-t-${art}"><img src="icons/art/${art}.svg" alt="" width="32" height="32"></span>
        <span class="min-w-0"><b>${label}</b><small>${value.toLocaleString('en')}${total ? ` of ${total.toLocaleString('en')}` : ''}</small>${total ? `<span class="nx-meter"><span style="width:${Math.min(100, Math.round(value / total * 100))}%;background:${color}"></span></span>` : ''}</span></a>`;
    const bar = (n, total, color) => `<span class="nx-meter"><span style="width:${total ? Math.round(n / total * 100) : 0}%;background:${color}"></span></span>`;
    const topicsTotal = Object.keys(IX.themeLevels).length, topicsDone = Object.keys(IX.themeLevels).filter(finished).length;
    el.innerHTML = `
        <div><h2 id="prog-h" class="text-2xl">What you have learned</h2>
            <p class="text-slate-600">${[streak ? `${streak}-day streak` : '', todayN ? `${todayN} done today` : ''].filter(Boolean).join(', ')}</p></div>
        <div>${row('vocab.html', 'vocabulary', topicsDone, topicsTotal, 'Vocabulary topics', '#e8573f')}
            ${row('stories.html', 'stories', (LocalStore.get('story_stats', null) || {}).done || 0, 96, 'Stories where you know every word', '#2f6fe0')}
            ${row('lesson.html', 'grammar', lessonsDone, lessonsTotal, 'Grammar lessons', '#1f8a5b')}
            ${row('exam.html', 'exam', examN, 1440, 'Exam questions', '#2f6fe0')}</div>
        <p><b>${known.toLocaleString('en')}</b> ${known === 1 ? 'word' : 'words'} known. ${due ? `<a href="vocab.html?topic=review&step=practise" class="font-semibold underline">${due} ${due === 1 ? 'word' : 'words'} to review now</a>` : 'Nothing to review.'}</p>
        <div class="space-y-2"><h3 class="text-lg">By level</h3>
            <div class="nx-bylevel">${LEVELS.map(lv => {
                const topics = Object.keys(IX.themeLevels).filter(n => IX.themeLevels[n] === lv), tDone = topics.filter(finished).length;
                const lessons = course[lv] || [], lDone = lessons.filter(([id]) => done[lessonKey(id)]).length, mine = lv === level;
                return `<div${mine ? ' class="nx-mine"' : ''} title="${lv} · ${LEVEL_NAMES[lv]}"><b>${lv}${mine ? ', you' : ''}</b>
                    <a href="vocab.html">${bar(tDone, topics.length, '#e8573f')}${tDone}/${topics.length} topics</a>
                    <a href="lesson.html">${bar(lDone, lessons.length, '#1f8a5b')}${lDone}/${lessons.length} lessons</a></div>`;
            }).join('')}</div></div>`;
}
window.Progress = { render };
})();
