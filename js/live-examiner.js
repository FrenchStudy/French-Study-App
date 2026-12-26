// js/live-examiner.js - Tâche 2 with a live examiner (speaking.html).
// The learner talks hands-free; after a pause the AI answers in role and an animated partner (js/examiner.js) says it.
// LiveExam.mount({ listen, stopListening, hasMic, onStart, onFinish(dialogue, candidateText, seconds), onSolo(on) })
// LiveExam.open(task)  - called by openExam; shows the switch for Tâche 2 only
// LiveExam.stop()      - leaving the page or the question
(function () {
    'use strict';
    const $ = (id) => document.getElementById(id);
    const esc = (s) => (typeof escapeHtml === 'function' ? escapeHtml(s) : String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c])));
    const store = {
        get(k, d) { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch (e) { return d; } },
        set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
    };
    const LIMIT = 210;          // 3:30
    const PAUSE_MS = 1500;      // this long without new words = your turn is over
    const fmt = (s) => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`;

    // Who plays the other person, from the task text
    function cast(task) {
        const t = ` ${task.fr || ''} ${task.title || ''} `.toLowerCase();
        const friend = /je suis (?:votre|ton|ta|un\(e\)|une?|l'une?\(e\) de (?:vos|tes))\s*(?:meilleur\(e\)\s*|nouvel(?:le)?\s*)?(?:ami|amie|ami\(e\)|copain|copine|colocataire)\b|nous sommes ami|entre amis|demandez à votre ami/.test(t);
        let id = 'camille';
        if (friend) id = 'lea';
        else if (/(école|ecole|\bcours\b|\bclub|biblioth|\bformation|inscri|atelier|association|bénévol|benevol|université|universite|professeur|directrice|directeur d'école|garderie|crèche|creche)/.test(t)) id = 'sophie';
        else if (/(hôtel|hotel|réception|reception|accueil|agence de voyage|office de tourisme|camping|auberge|vendeu|boutique|magasin|banque|assurance|location de|loue des|restaurant|serveu|cinéma|cinema|musée|musee|théâtre|billet)/.test(t)) id = 'karim';
        else if (/(propriétaire|proprietaire|loyer|appartement|logement|agence immobili|mairie|urbanist|promoteur|consultation|je vends|annonce)/.test(t)) id = 'bernard';
        const tu = friend || /je suis (ton|ta)\b/.test(t);
        const colleague = !tu && /\b(collègue|collegue)/.test(t);
        return { id, reg: tu ? 'tu' : 'vous', either: colleague };
    }
    // "Vous parlez avec le bibliothécaire." / "Je travaille dans une agence de voyages." / "Je suis votre collègue."
    function roleOf(task) {
        const fr = String(task.fr || '');
        let m = fr.match(/(?:parlez|discutez|téléphonez|appelez)\s+(?:avec\s+)?(?:le|la|l'|un|une|votre|vos|les)\s*([^.,;]+)/i)
            || fr.match(/Je suis (?:votre|ton|ta|un|une|le|la)\s*([^.,;]+)/i)
            || fr.match(/Je travaille (?:dans|à|au|chez)\s+([^.,;]+)/i);
        if (!m) return '';
        return m[1].split(/\s+(?:pour|avant|afin|qui|et|car|depuis)\s+/)[0].replace(/\s*\((?:e|ne|se|ère|ve|le|s)\)/gi, '').trim().replace(/\s+/g, ' ').slice(0, 40);
    }
    const QUESTION = /\?|\b(est-ce que|est-ce qu|qu'est-ce|quel|quelle|quels|quelles|quand|où|comment|combien|pourquoi|qui|quoi|lequel|laquelle)\b|-(je|tu|il|elle|on|nous|vous|ils|elles)\b|\b(pouvez|peux|puis)[- ]/i;

    let O = null, ex = null, task = null, live = store.get('speak_s2_live', true);
    let phase = 'off';          // off | ready | listening | thinking | speaking | paused | done
    let gen = 0;   // each start of the microphone; older ones are ignored
    let turns = [], buf = '', interim = '', lastHeard = 0, lastNod = 0, seconds = 0, tick = null, poll = null, session = '', who = null, closing = false;

    function html() {
        return `
        <div id="lv-switch" class="lv-switch" role="tablist" aria-label="How to practise">
            <button type="button" role="tab" data-lv-mode="solo">Solo</button>
            <button type="button" role="tab" data-lv-mode="live">With a live examiner</button>
        </div>
        <section id="lv" class="lv hidden">
            <div class="lv-call" id="lv-call">
                <div class="lv-frame"><div id="lv-stage" class="lv-stage"></div>
                    <span class="lv-chip lv-st"><i></i><span id="lv-st">Ready</span></span>
                    <span class="lv-chip lv-who"><span id="lv-name"></span> <small id="lv-role"></small></span>
                </div>
                <p id="lv-sub" class="lv-sub" lang="fr"></p>
            </div>
            <div class="lv-cast" id="lv-cast" aria-label="Change your partner"></div>
            <div class="lv-time"><b id="lv-timer">0:00</b><span class="lv-bar"><i id="lv-bar"></i></span><span id="lv-count" class="lv-count"></span></div>
            <div id="lv-log" class="lv-log" aria-live="polite"></div>
            <div class="lv-ctrl">
                <button type="button" id="lv-mic" class="lv-mic" aria-label="Start"><svg class="nx-i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg></button>
                <div class="lv-ctrl-text"><b id="lv-mic-label">Start the role-play</b><span id="lv-hint">She greets you, then you ask your questions. Just talk: when you pause, she answers.</span></div>
                <button type="button" id="lv-send" class="lv-btn hidden">I'm done ➤</button>
            </div>
            <form id="lv-type" class="lv-type hidden"><input id="lv-input" type="text" lang="fr" autocomplete="off" placeholder="…or type your question" aria-label="Type your question"><button type="submit" class="lv-btn">Send</button></form>
            <p id="lv-err" class="lv-err hidden"></p>
            <div class="lv-actions">
                <button type="button" id="lv-finish" class="lv-btn lv-primary" disabled>Finish &amp; get feedback</button>
                <button type="button" id="lv-restart" class="lv-btn">↺ Start again</button>
                <button type="button" id="lv-typebtn" class="lv-link">Type instead</button>
            </div>
        </section>`;
    }

    function setPhase(p) {
        phase = p;
        const call = $('lv-call');
        if (call) call.className = 'lv-call ' + (p === 'speaking' ? 'speaking' : p === 'listening' ? 'listening' : p === 'thinking' ? 'thinking' : 'idle');
        const ST = { ready: 'Ready', listening: 'Listening…', thinking: 'Thinking…', speaking: 'Speaking…', paused: 'Paused', done: 'Finished', off: '' };
        if ($('lv-st')) $('lv-st').textContent = ST[p] || '';
        const mic = $('lv-mic'), label = $('lv-mic-label'), hint = $('lv-hint');
        if (!mic) return;
        mic.classList.toggle('on', p === 'listening');
        const L = {
            ready: ['<svg class="nx-i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg>', 'Start the role-play', 'She greets you, then you ask your questions. Just talk: when you pause, she answers.'],
            listening: ['⏸', 'Listening… just talk', 'Pause when you have finished your question. Tap to pause.'],
            thinking: ['⏳', 'She is thinking…', ''],
            speaking: ['✋', 'Tap to interrupt', 'Then ask your next question.'],
            paused: ['<svg class="nx-i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg>', 'Paused: tap to go on', 'The timer is stopped.'],
            done: ['↺', 'Role-play finished', 'Get your feedback, or start again.']
        }[p] || ['<svg class="nx-i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg>', '', ''];
        mic.innerHTML = L[0]; label.textContent = L[1]; hint.textContent = L[2];
        mic.disabled = p === 'thinking';
        $('lv-send').classList.toggle('hidden', p !== 'listening');
        $('lv-finish').disabled = !(turns.filter(x => x.who === 'me').length >= 2) || p === 'thinking';
    }

    function render() {
        const me = turns.filter(x => x.who === 'me');
        const q = me.filter(x => QUESTION.test(x.text)).length;
        $('lv-count').textContent = `Questions: ${q} · aim for 8–10`;
        $('lv-log').innerHTML = turns.map((x, i) => x.who === 'me'
            ? `<div class="lv-msg me" lang="fr">${esc(x.text)}</div>`
            : `<div class="lv-msg ex"><span lang="fr">${esc(x.text)}</span>
                <span class="lv-tools"><button type="button" data-lv-say="${i}" aria-label="Hear it again"><svg class="nx-i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9.500v5h3.500L12 18.500v-13L7.500 9.500z" fill="currentColor"/><path d="M15.500 9a4 4 0 0 1 0 6M18 6.500a8 8 0 0 1 0 11"/></svg></button>${x.en ? `<button type="button" data-lv-en="${i}">EN</button>` : ''}</span>
                ${x.en ? `<span class="lv-en hidden" data-lv-en-text="${i}">${esc(x.en)}</span>` : ''}</div>`).join('') +
            (phase === 'listening' && (buf || interim) ? `<div class="lv-msg me live" lang="fr">${esc((buf + ' ' + interim).trim())}…</div>` : '') +
            (phase === 'thinking' ? '<div class="lv-msg ex typing"><i></i><i></i><i></i></div>' : '');
        const log = $('lv-log');
        log.scrollTop = log.scrollHeight;
    }
    function timerUi() {
        $('lv-timer').textContent = fmt(seconds);
        const bar = $('lv-bar');
        bar.style.width = Math.min(100, seconds / LIMIT * 100) + '%';
        bar.className = seconds >= LIMIT ? 'over' : seconds >= 180 ? 'near' : '';
    }
    function err(m) { const e = $('lv-err'); e.textContent = m || ''; e.classList.toggle('hidden', !m); }

    function pickCharacter(id) {
        who = id;
        ex.setCharacter(id);
        const c = Examiner.characters[id];
        $('lv-name').textContent = c.name;
        const role = roleOf(task);
        $('lv-role').textContent = role ? '· ' + role : '· ' + c.role;
        $('lv-cast').innerHTML = '<span>Partner:</span>' + Object.keys(Examiner.characters).map(k =>
            `<button type="button" data-lv-who="${k}" aria-pressed="${k === id}" aria-label="${esc(Examiner.characters[k].name)}" title="${esc(Examiner.characters[k].name)}">${Examiner.portrait(k)}</button>`).join('');
    }

    function reset() {
        stopAll();
        turns = []; buf = ''; interim = ''; seconds = 0; closing = false;
        session = 'live-' + Date.now().toString(36) + Math.random().toString(36).slice(2, 6);
        err(''); timerUi(); render();
        $('lv-sub').textContent = '';
        if (ex) ex.idle();
        setPhase('ready');
    }
    function stopAll() {
        gen++;
        clearInterval(tick); tick = null; clearInterval(poll); poll = null;
        if (O) O.stopListening();
        if (ex) ex.stop();
    }
    function startClock() {
        if (tick) return;
        tick = setInterval(() => {
            if (phase === 'paused' || phase === 'done' || phase === 'ready') return;
            seconds++; timerUi();
        }, 1000);
    }

    // ---------- listening ----------
    function hear() {
        if (!O.hasMic()) { setPhase('listening'); ex.listen(); showType(true); return; }
        buf = ''; interim = ''; lastHeard = Date.now();
        setPhase('listening');
        ex.listen();
        const my = ++gen;
        const ok = O.listen({
            continuous: true,
            onText: (fin, int) => {
                if (phase !== 'listening' || my !== gen) return;
                const now = Date.now();
                if (now - lastHeard > 700 && now - lastNod > 2500 && (buf || fin)) { ex.react('nod'); lastNod = now; }
                if (fin) buf = (buf + ' ' + fin).trim();
                interim = int;
                if (/\b(euh|heu|hum|bah)\s*$/i.test(int || fin)) ex.react('hmm');
                lastHeard = now;
                render();
            },
            onEnd: () => { if (my === gen && phase === 'listening') setTimeout(() => { if (my === gen && phase === 'listening') hearAgain(); }, 150); }
        });
        if (!ok) { showType(true); return; }
        clearInterval(poll);
        poll = setInterval(() => {
            if (phase === 'listening' && (buf || interim) && Date.now() - lastHeard > PAUSE_MS) commit();
        }, 200);
    }
    function hearAgain() {   // the browser stopped listening by itself: start again, keep what was heard
        const keep = (buf + ' ' + interim).trim();
        const my = ++gen;
        buf = keep; interim = '';
        O.listen({
            continuous: true,
            onText: (fin, int) => {
                if (phase !== 'listening' || my !== gen) return;
                if (fin) buf = (buf + ' ' + fin).trim();
                interim = int; lastHeard = Date.now(); render();
            },
            onEnd: () => { if (my === gen && phase === 'listening') setTimeout(() => { if (my === gen && phase === 'listening') hearAgain(); }, 300); }
        });
    }
    function commit(typed) {
        const text = (typed || (buf + ' ' + interim)).trim().replace(/\s+/g, ' ');
        if (!text) return;
        clearInterval(poll); poll = null;
        gen++;
        O.stopListening();
        buf = ''; interim = '';
        turns.push({ who: 'me', text });
        answer();
    }

    // ---------- the examiner answers ----------
    function prompt() {
        const c = cast(task);
        const tu = c.reg === 'tu';
        return `${window.FRANCE_FR || ''} You are the examiner in TCF Canada speaking task 2 (an interactive role-play). You play the other person in this situation, and the candidate asks you questions.
The situation, as the candidate read it: "${task.fr}"
Rules:
- Speak only French. ${tu ? 'You are their friend or someone close: use "tu".' : 'Use "vous".'} Stay in your role all the time.
- Answer like a real person in a conversation: 1 or 2 short sentences, at most 30 words, natural spoken French at about B2 level.
- Answer only what was asked. Invent realistic, concrete details (times, prices, places, names) and keep them consistent.
- Do not lead the conversation and do not give information that was not asked for: the candidate must ask the questions. You may sometimes ask one short natural question back.
- The candidate's words come from speech recognition: there is no punctuation and there can be wrong words. If you really cannot understand, kindly ask them to repeat or rephrase.
- If the candidate is stuck or uses English, answer simply in French and wait for their question.
- When the candidate thanks you and says goodbye, close the conversation politely.
Reply with JSON only:
{"reply": "your answer in French", "en": "its English translation", "mood": "neutral" | "happy" | "surprised" | "sorry" | "laugh", "gesture": true if you explain or describe something, "end": true only if the candidate has closed the conversation}`;
    }
    async function answer() {
        setPhase('thinking'); ex.think(); render();
        const messages = [{ role: 'system', content: prompt() }];
        turns.forEach(x => messages.push({ role: x.who === 'me' ? 'user' : 'assistant', content: x.text }));
        let r;
        try {
            r = await askAI(messages, { json: true, temperature: 0.7, session, feature: 'speaking-live' });
        } catch (e) {
            if (phase !== 'thinking') return;
            err(e.message); ex.idle();
            setPhase('paused'); render();
            return;
        }
        if (phase !== 'thinking') return;   // stopped meanwhile
        err('');
        const reply = String(r.reply || '').trim() || 'Pardon, vous pouvez répéter ?';
        await speak(reply, String(r.en || ''), { mood: r.mood, gesture: !!r.gesture, wave: !!r.end });
        if (phase !== 'speaking') return;
        if (r.end) return finishTalk(false);
        if (seconds >= LIMIT && !closing) return timeUp();
        hear();
    }
    async function speak(text, en, o) {
        turns.push({ who: 'ex', text, en });
        setPhase('speaking'); render();
        $('lv-sub').textContent = '« ' + text + ' »';
        await ex.say(text, o);
    }
    async function timeUp() {
        closing = true;
        const tu = cast(task).reg === 'tu';
        await speak(tu ? "D'accord, on s'arrête là. Merci, c'était sympa !" : "Très bien, l'épreuve est terminée. Merci beaucoup !", tu ? "OK, let's stop there. Thanks, that was nice!" : 'Very good, the test is over. Thank you very much!', { mood: 'happy', wave: true });
        finishTalk(false);
    }
    function finishTalk() {
        stopAll();
        setPhase('done'); ex.idle(); render();
        $('lv-finish').disabled = turns.filter(x => x.who === 'me').length < 2;
    }

    async function start() {
        if (O.onStart) O.onStart();
        reset();
        startClock();
        const tu = cast(task).reg === 'tu';
        await speak(tu ? 'Salut ! Vas-y, je t\'écoute.' : 'Bonjour ! Je vous écoute.', tu ? 'Hi! Go ahead, I\'m listening.' : 'Hello! I\'m listening.', { mood: 'happy', wave: true });
        if (phase === 'speaking') hear();
    }

    function micTap() {
        if (phase === 'ready' || phase === 'done') { start(); return; }
        if (phase === 'listening') { clearInterval(poll); poll = null; O.stopListening(); setPhase('paused'); ex.idle(); render(); return; }
        if (phase === 'paused') { startClock(); hear(); return; }
        if (phase === 'speaking') { ex.stop(); hear(); return; }
    }
    function showType(on) { $('lv-type').classList.toggle('hidden', !on); if (on) $('lv-input').focus(); }

    function feedback() {
        stopAll();
        if (phase !== 'done') { setPhase('done'); ex.idle(); }
        const name = who ? Examiner.characters[who].name : 'Examiner';
        const dialogue = turns.map(x => `${x.who === 'me' ? 'Candidate' : 'Examiner'}: ${x.text}`).join('\n');
        const mine = turns.filter(x => x.who === 'me').map(x => x.text).join('\n');
        O.onFinish(dialogue, mine, seconds, name);
    }

    function setLive(on) {
        live = !!on; store.set('speak_s2_live', live);
        document.querySelectorAll('[data-lv-mode]').forEach(b => b.setAttribute('aria-selected', String((b.dataset.lvMode === 'live') === live)));
        $('lv').classList.toggle('hidden', !live);
        if (O.onSolo) O.onSolo(!live);
        if (!live) { stopAll(); if (phase !== 'off') setPhase('ready'); }
        else ensureExaminer();
    }
    function ensureExaminer() {
        if (!ex && window.Examiner) ex = new Examiner($('lv-stage'), { character: who || 'camille' });
        if (ex && task) pickCharacter(who || cast(task).id);
    }

    const LiveExam = {
        mount(opts) {
            O = opts;
            const host = $('lv-host');
            if (!host) return;
            host.innerHTML = html();
            host.addEventListener('click', (e) => {
                const m = e.target.closest('[data-lv-mode]'); if (m) { setLive(m.dataset.lvMode === 'live'); return; }
                const w = e.target.closest('[data-lv-who]');
                if (w) { pickCharacter(w.dataset.lvWho); return; }
                const s = e.target.closest('[data-lv-say]');
                if (s) {
                    const x = turns[Number(s.dataset.lvSay)]; if (!x) return;
                    if (phase === 'thinking') return;
                    const prev = phase;
                    if (prev === 'listening') { clearInterval(poll); O.stopListening(); }
                    setPhase('speaking');
                    ex.say(x.text, { mood: 'neutral' }).then(() => {
                        if (phase !== 'speaking') return;
                        if (prev === 'listening' || prev === 'speaking') hear(); else { setPhase(prev); ex.idle(); }
                    });
                    return;
                }
                const en = e.target.closest('[data-lv-en]');
                if (en) { const p = host.querySelector(`[data-lv-en-text="${en.dataset.lvEn}"]`); if (p) p.classList.toggle('hidden'); return; }
            });
            $('lv-mic').addEventListener('click', micTap);
            $('lv-send').addEventListener('click', () => commit());
            $('lv-restart').addEventListener('click', () => { reset(); });
            $('lv-finish').addEventListener('click', feedback);
            $('lv-typebtn').addEventListener('click', () => showType($('lv-type').classList.contains('hidden')));
            $('lv-type').addEventListener('submit', (e) => {
                e.preventDefault();
                const v = $('lv-input').value.trim(); if (!v) return;
                $('lv-input').value = '';
                if (phase === 'ready' || phase === 'done') { if (O.onStart) O.onStart(); reset(); startClock(); }
                if (phase === 'speaking') ex.stop();
                if (phase === 'thinking') return;
                commit(v);
            });
        },
        open(t) {
            if (!O) return;
            task = t;
            const s2 = !!t && (t.task === 'S2' || (t.tcf && /^S2/.test(t.tcf.prompt || '')));
            const host = $('lv-host');
            if (!host || !window.Examiner) return;
            host.classList.toggle('hidden', !s2);
            stopAll();
            if (!s2) { if (O.onSolo) O.onSolo(true); phase = 'off'; return; }
            who = null;
            setLive(live);
            reset();
        },
        stop() { if (phase !== 'off') { stopAll(); if (ex) ex.idle(); if (phase !== 'done' && phase !== 'ready') setPhase('paused'); } },
        isLive() { return live && phase !== 'off'; },
        // Which form the candidate should use with the person the examiner plays: 'tu', 'vous' or 'either'
        register(t) { const c = cast(t || {}); return c.either ? 'either' : c.reg; }
    };
    window.LiveExam = LiveExam;
})();
