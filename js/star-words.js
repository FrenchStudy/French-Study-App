// star-words.js - ⭐ a word from the sample answers to learn it with Vocab's Review (spaced repetition).
// Uses the shared word bank (js/word-bank.js): ⭐ puts the word in Review today; it then comes back at growing
// intervals until it is known. Starred words are also listed in star_words (key -> { on, at }, synced to the account),
// which is Vocab's "⭐ My exam words" deck. Tap ⭐ again to take it out of the deck (and out of Review if never practised).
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
    const getS = () => { try { return JSON.parse(localStorage.getItem('star_words')) || {}; } catch (e) { return {}; } };
    const setS = (v) => { try { localStorage.setItem('star_words', JSON.stringify(v)); } catch (e) {} };
    function refresh(root) {
        if (!window.WordBank) return;
        const r = WordBank.reader(), S = getS();
        (root || document).querySelectorAll('[data-star-fr]').forEach(b => {
            const on = (S[WordBank.key(b.dataset.starFr)] || {}).on;
            paint(b, on ? 'learning' : r(b.dataset.starFr) === 'known' ? 'known' : 'new');
        });
    }
    function counts() {
        let P = {}; try { P = JSON.parse(localStorage.getItem('vocab_progress')) || {}; } catch (e) {}
        const now = Date.now(); let due = 0, learning = 0; const mine = Object.values(getS()).filter(v => v && v.on).length;
        Object.values(P).forEach(p => { if (p && p.box && p.box < 4) { learning++; if ((p.due || 0) <= now) due++; } else if (p && p.box && (p.due || 0) <= now) due++; });
        return { due, learning, mine };
    }
    document.addEventListener('click', (e) => {
        const b = e.target.closest('[data-star-fr]');
        if (!b || !window.WordBank) return;
        e.preventDefault();
        const w = { fr: b.dataset.starFr, en: b.dataset.starEn, ex: b.dataset.starEx };
        const k = WordBank.key(w.fr), S = getS(), on = (S[k] || {}).on;
        let P = {}; try { P = JSON.parse(localStorage.getItem('vocab_progress')) || {}; } catch (e) {}
        const box = (P[k] || {}).box || 0;
        S[k] = { on: !on, at: Date.now() }; setS(S);
        if (!on && !box) WordBank.review(w);                 // new word: into Review today
        else if (!on) WordBank.cacheOnly(w);                  // already in Review: just make sure it has a card
        else if (box === 1) WordBank.setKnown(w, false);      // unstarred before any practice: out of Review too
        refresh();
        try { window.dispatchEvent(new CustomEvent('starwords')); } catch (e) {}
    });
    window.addEventListener('wordbank', () => refresh());
    // Buttons drawn later (tabs, panels) get their state when they appear
    new MutationObserver((ms) => { if (ms.some(m => [...m.addedNodes].some(n => n.nodeType === 1 && (n.matches?.('[data-star-fr]') || n.querySelector?.('[data-star-fr]'))))) refresh(); })
        .observe(document.documentElement, { childList: true, subtree: true });
    // A short line above a word list: what ☆ does, and a link to Review with today's count
    function helpHtml() {
        const c = counts();
        return `<p class="text-sm text-slate-600 pb-1">Tap <b>☆</b> on the words you want to use yourself: they go to <b>Vocab → ⭐ My words</b>, which shows each word again just before you forget it. ${c.mine ? `<a href="vocab.html?topic=mine&amp;step=practise" class="font-semibold text-indigo-700 hover:underline whitespace-nowrap">⭐ Practise my words${c.mine ? ` (${c.mine})` : ''}</a>` : ''}</p>`;
    }
    window.StarWords = { btn, refresh, counts, helpHtml };
})();
