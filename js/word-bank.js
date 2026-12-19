// word-bank.js - one "do I know this word?" for the whole app.
// Vocab topics, the 5,000-word sets, Review, Reading's "add to review", Words by ear, Mon lexique TCF and the
// Verbs list all read and write the same store: vocab_progress (key -> { box, due }, Leitner boxes 1-5) and
// vocab_words (key -> the word, so Review can show it). Both are synced to the student's account by ProgressSync
// in config.js, so a tick on the phone shows on the laptop.
//   WordBank.key(fr)            the shared key: lower case, no article ("le livre" -> "livre")
//   WordBank.reader()           a fast lookup for drawing a list: r(fr) -> 'new' | 'learning' | 'known'
//   WordBank.setKnown(word, on) tick or untick a word as known (word = { fr, en, ex?, exe?, pos? })
//   WordBank.review(word)       put a word in Review now (box 1, due today)
//   WordBank.forget(words)      take words out of Review (and unstar them); ticked (known) words stay known
// A word taken out is saved as { box: 0, due: 0, at: time } rather than deleted, so the account copy can't bring it
// back when syncing (config.js keeps the newer of the two).
//   WordBank.migrate(flag, words) one-time move of an old per-list tick list into the shared store
// Every change fires a "wordbank" event on window, so a page holding its own copy can reload it.
(function () {
    const DAY = 86400000;
    const INTERVAL_DAYS = { 1: 0, 2: 1, 3: 3, 4: 7, 5: 21 };   // same as vocab.html
    const ARTICLE = /^(le |la |les |l['’]|un |une )/i;          // same as vocab.html's wordKey()
    const get = (k, d) => { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch (e) { return d; } };
    const set = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} };

    function key(fr) {
        let s = String(fr || '').replace(/^\d[\d\s]*\s·\s/, '').replace(/^le\/la /i, '').trim();   // "4 · quatre", "le/la comptable"
        if (/ \/ /.test(s) && !/[.?!…]$/.test(s)) s = s.split(' / ')[0];                          // "bleu / bleue" -> "bleu"
        return s.toLowerCase().replace(/[’]/g, "'").replace(ARTICLE, '').replace(/\s+/g, ' ').trim();
    }
    const stateOf = (p) => (!p || !p.box) ? 'new' : p.box >= 4 ? 'known' : 'learning';
    function reader() { const P = get('vocab_progress', {}); return (fr) => stateOf(P[key(fr)]); }
    const changed = () => { try { window.dispatchEvent(new CustomEvent('wordbank')); } catch (e) {} };

    function cache(k, w, C) {
        if (C[k]) return;
        C[k] = { key: k, fr: String(w.fr), en: String(w.en || ''), pron: '', note: '', ipa: '', gender: '', pos: w.pos || '', register: '', exFr: w.ex || '', exEn: w.exe || '' };
    }
    function write(words, fn) {
        const P = get('vocab_progress', {}), C = get('vocab_words', {});
        words.forEach(w => { const k = key(w.fr); if (k) fn(k, w, P, C); });
        set('vocab_progress', P); set('vocab_words', C); changed();
    }
    const cleared = () => ({ box: 0, due: 0, at: Date.now() });
    function setKnown(w, on) {
        write([w], (k, w, P, C) => {
            if (on) { P[k] = { box: 5, due: Date.now() + INTERVAL_DAYS[5] * DAY }; cache(k, w, C); }
            else P[k] = cleared();
        });
    }
    function forget(words) {
        write(words, (k, w, P) => { if (P[k] && P[k].box && P[k].box < 4) P[k] = cleared(); });
        const S = get('star_words', {}), at = Date.now(); let n = 0;
        words.forEach(w => { const k = key(w.fr); if (S[k] && S[k].on) { S[k] = { on: false, at }; n++; } });
        if (n) { set('star_words', S); try { window.dispatchEvent(new CustomEvent('starwords')); } catch (e) {} }
    }
    function review(w) { write([w], (k, w, P, C) => { P[k] = { box: 1, due: Date.now() }; cache(k, w, C); }); }
    // Old lists kept their own ticks on this device only: move them once, never untick anything
    function migrate(flag, words) {
        if (get(flag, false) || !words.length) { if (!get(flag, false)) set(flag, true); return; }
        write(words, (k, w, P, C) => { if (!(P[k] && P[k].box >= 4)) P[k] = { box: 5, due: Date.now() + INTERVAL_DAYS[5] * DAY }; cache(k, w, C); });
        set(flag, true);
    }
    // Keep the word's card (for Review and ⭐ My exam words) without changing its progress
    function cacheOnly(w) { write([w], (k, w, P, C) => cache(k, w, C)); }
    window.WordBank = { key, reader, setKnown, review, forget, migrate, cacheOnly };
})();
