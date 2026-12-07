// star-words.js - ⭐ a word from the sample answers to learn it with Vocab's Review (spaced repetition).
// Uses the shared word bank (js/word-bank.js): ⭐ puts the word in Review today; it then comes back at growing
// intervals until it is known. Tap again to take it out.
//   StarWords.btn(fr, en, ex)  the button's HTML (ex: an example sentence shown on the review card)
//   StarWords.refresh(root)    redraw the buttons' state (done automatically on "wordbank" events)
//   StarWords.counts()         { due, learning } for the "Review my words" link
(function () {
    const esc = (s) => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
    const LOOK = {
        new: ['☆', 'Add to my review words', 'bg-white text-slate-400 border-slate-200 hover:text-amber-500 hover:border-amber-300'],
        learning: ['⭐', 'In my review words (tap to remove)', 'bg-amber-50 text-amber-600 border-amber-300'],
        known: ['✓', 'Known', 'bg-emerald-50 text-emerald-700 border-emerald-200']
    };
    const cls = 'shrink-0 w-9 h-9 rounded-full border text-base leading-none';
    function paint(b, st) {
        const [icon, label, look] = LOOK[st];
        b.textContent = icon; b.title = label; b.setAttribute('aria-label', label + ': ' + b.dataset.starFr);
        b.setAttribute('aria-pressed', String(st !== 'new'));
        b.className = `${cls} ${look}`;
    }
    function btn(fr, en, ex) {
        return `<button type="button" data-star-fr="${esc(fr)}" data-star-en="${esc(en || '')}" data-star-ex="${esc(ex || '')}" class="${cls} ${LOOK.new[2]}" aria-pressed="false" title="${LOOK.new[1]}">${LOOK.new[0]}</button>`;
    }
    function refresh(root) {
        if (!window.WordBank) return;
        const r = WordBank.reader();
        (root || document).querySelectorAll('[data-star-fr]').forEach(b => paint(b, r(b.dataset.starFr)));
    }
    function counts() {
        let P = {}; try { P = JSON.parse(localStorage.getItem('vocab_progress')) || {}; } catch (e) {}
        const now = Date.now(); let due = 0, learning = 0;
        Object.values(P).forEach(p => { if (p && p.box && p.box < 4) { learning++; if ((p.due || 0) <= now) due++; } else if (p && p.box && (p.due || 0) <= now) due++; });
        return { due, learning };
    }
    document.addEventListener('click', (e) => {
        const b = e.target.closest('[data-star-fr]');
        if (!b || !window.WordBank) return;
        e.preventDefault();
        const w = { fr: b.dataset.starFr, en: b.dataset.starEn, ex: b.dataset.starEx };
        const st = WordBank.reader()(w.fr);
        if (st === 'learning') WordBank.setKnown(w, false); else if (st === 'new') WordBank.review(w);
        else return;   // known: nothing to do
    });
    window.addEventListener('wordbank', () => refresh());
    // Buttons drawn later (tabs, panels) get their state when they appear
    new MutationObserver((ms) => { if (ms.some(m => [...m.addedNodes].some(n => n.nodeType === 1 && (n.matches?.('[data-star-fr]') || n.querySelector?.('[data-star-fr]'))))) refresh(); })
        .observe(document.documentElement, { childList: true, subtree: true });
    // A short line above a word list: what ☆ does, and a link to Review with today's count
    function helpHtml() {
        const c = counts();
        return `<p class="text-sm text-slate-600 pb-1">Tap <b>☆</b> on the words you want to use yourself: they go to <b>Vocab → Review</b>, which shows each word again just before you forget it. ${c.due ? `<a href="vocab.html?review=1" class="font-semibold text-indigo-700 hover:underline whitespace-nowrap">🔁 Review now (${c.due} due)</a>` : ''}</p>`;
    }
    window.StarWords = { btn, refresh, counts, helpHtml };
})();
