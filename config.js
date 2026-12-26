// config.js - shared configuration for every page.
// Load it right after the Supabase SDK:
//   <script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2"></script>
//   <script src="config.js"></script>

// The Supabase address and public key are not stored in GitHub. They are kept as repository
// secrets and written in here when the site is published (.github/workflows/pages.yml runs
// tools/build-site.sh). The key is still public by design: every visitor's browser receives it,
// and Row Level Security protects the data.
const SUPABASE_URL = '__SUPABASE_URL__';
const SUPABASE_ANON_KEY = '__SUPABASE_ANON_KEY__';
const SUPABASE_SCHEMA = 'French-schema';

if (!window.mySupabase && window.supabase) {
    if (/^https:\/\//.test(SUPABASE_URL)) {
        window.mySupabase = window.supabase.createClient(SUPABASE_URL, SUPABASE_ANON_KEY, {
            db: { schema: SUPABASE_SCHEMA }
        });
    } else {
        console.warn('Supabase is not set up in this copy of config.js. Build the site with tools/build-site.sh.');
    }
}

// AI settings saved from admin.html
const CONFIG = {
    // Blocked storage (some private modes) throws: then nothing is saved here
    read(k) { try { return localStorage.getItem(k) || ''; } catch (e) { return ''; } },
    getApiKey() { return this.read('ai_api_key'); },
    getModelName() { return this.read('ai_model_name') || 'openai/gpt-oss-120b'; },
    getApiUrl() { return this.read('ai_api_url') || 'https://api.groq.com/openai/v1/chat/completions'; }
};

// ---------- AI through the server ----------
// Every AI request goes to the AI Edge Function, which holds the Groq key and counts each
// student's free uses (supabase/functions/ai). Until that function is deployed, the key saved
// on the Admin page in this browser is used directly, as before.
// Supabase keeps a function's address from when it was first created, so the app tries each of
// these names and remembers the one that answers ("smooth-handler" was an earlier deployment).
const AI_FUNCTION_NAMES = ['ai', 'smooth-handler'];
const AIServer = {
    missing: false,     // true once no function name answered (not deployed yet)
    problem: '',        // why, for the Admin page
    async request(body) {
        if (this.missing) return { notDeployed: true };
        let session = null;
        try { ({ data: { session } } = await window.mySupabase.auth.getSession()); } catch (e) {}
        if (!session) {
            if (CONFIG.getApiKey()) return { notDeployed: true };   // not signed in, but this browser has the Admin key
            return { status: 401, data: { error: 'Please sign in to use the AI features.', code: 'signin' } };
        }
        let known = '';
        try { known = sessionStorage.getItem('fs_ai_fn') || ''; } catch (e) {}
        const names = known ? [known, ...AI_FUNCTION_NAMES.filter(n => n !== known)] : AI_FUNCTION_NAMES;
        const problems = [];
        for (const name of names) {
            let res;
            try {
                res = await (AIServer._fetch || fetch)(SUPABASE_URL + '/functions/v1/' + name, {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json', 'Authorization': 'Bearer ' + session.access_token, 'apikey': SUPABASE_ANON_KEY },
                    body: JSON.stringify(body)
                });
            } catch (err) {
                problems.push(`${name}: could not be reached (not deployed, or blocked before it started; check "Enforce JWT verification" is off)`);
                continue;
            }
            if (res.status === 404) { problems.push(`${name}: not found`); continue; }
            try { sessionStorage.setItem('fs_ai_fn', name); } catch (e) {}
            let data = {};
            try { data = await res.json(); } catch (e) {}
            if (!res.ok && data && !data.error) data.error = data.msg || data.message || `The AI service returned an error (${res.status}).`;
            if (!res.ok) this.problem = `${name} answered with ${res.status}: ${data.error}`;
            if (data && data.quota) LocalStore.set('ai_quota', { ...data.quota, at: Date.now() });
            return { ok: res.ok, status: res.status, data, fn: name };
        }
        this.problem = problems.join(' · ');
        if (CONFIG.getApiKey()) { this.missing = true; return { notDeployed: true }; }
        if (problems.every(p => p.endsWith('not found'))) return { status: 404, data: { error: 'AI is not set up yet. Please try again later.', code: 'setup' } };
        return { status: 0, data: { error: 'Could not reach the AI service. Check your connection and try again in a moment.' } };
    },
    // Free uses left, or null when unknown (not signed in, function not deployed)
    async quota() {
        const r = await this.request({ quota: true });
        return r.ok && r.data.quota ? r.data.quota : null;
    }
};
// Logout: signs the user out of Supabase, then returns to the login page.
async function logout() {
    try { sessionStorage.removeItem('fs_role'); localStorage.removeItem('fs_profile'); } catch (e) {}
    try {
        if (window.mySupabase) await window.mySupabase.auth.signOut();
    } catch (err) {
        console.error('Logout error:', err);
    }
    window.location.href = 'login.html';
}

// Small storage helpers that never throw (private windows can block storage)
const LocalStore = {
    get(key, fallback) { try { return JSON.parse(localStorage.getItem(key)) ?? fallback; } catch (e) { return fallback; } },
    set(key, value) { try { localStorage.setItem(key, JSON.stringify(value)); } catch (e) {} }
};

// The lessons you opened last (Vocab topics and Grammar lessons), newest first: Reading's « My lessons » uses them
// { k: 'vocab' | 'grammar', id, title, level, words?: [French words], rule?: 'the rule in one line' }
const RecentLessons = {
    KEY: 'recent_lessons',
    list(kind) { const all = LocalStore.get(this.KEY, []); return Array.isArray(all) ? all.filter(x => x && (!kind || x.k === kind)) : []; },
    add(item) {
        if (!item || !item.k || item.id === undefined || !item.title) return;
        const same = (x) => x.k === item.k && String(x.id) === String(item.id);
        LocalStore.set(this.KEY, [{ ...item, at: Date.now() }, ...this.list().filter(x => !same(x))].slice(0, 12));
    }
};

// The signed-in student and their profile (level, goal, name).
// Saved in the profiles table, with a copy on this device so pages work before the SQL is run.
const Account = {
    EDITABLE: ['display_name', 'level', 'goal', 'onboarded_at'],
    // Level tabs each page remembers: forgotten when your level changes, so every page opens at the new level
    LEVEL_TABS: ['vocab_level', 'reading_level', 'listening_level', 'writing_level', 'lk_level_grammar'],
    levelChanged(from, to) {
        if (!to || from === to) return;
        try { this.LEVEL_TABS.forEach(k => localStorage.removeItem(k)); } catch (e) {}
    },
    local() { return LocalStore.get('fs_profile', {}); },
    async session() {
        try {
            const { data } = await window.mySupabase.auth.getSession();
            return data ? data.session : null;
        } catch (e) { return null; }
    },
    async profile() {
        const local = this.local();
        const session = await this.session();
        if (!session) return { user: null, profile: local };
        let profile = { ...local };
        try {
            const { data, error } = await window.mySupabase.from('profiles').select('*').eq('id', session.user.id).maybeSingle();
            if (!error && data) {
                Object.keys(data).forEach(k => { if (data[k] !== null && data[k] !== undefined) profile[k] = data[k]; });
                try { sessionStorage.setItem('fs_role', data.role || ''); } catch (e) {}
            }
        } catch (e) { /* profiles not reachable: use the device copy */ }
        if (!profile.display_name && session.user.user_metadata) profile.display_name = session.user.user_metadata.display_name || session.user.user_metadata.full_name || '';
        const keep = {};
        this.EDITABLE.forEach(k => { if (profile[k]) keep[k] = profile[k]; });
        if (local.level) this.levelChanged(local.level, keep.level);   // changed on another device
        LocalStore.set('fs_profile', { ...local, ...keep });
        return { user: session.user, profile };
    },
    async save(fields) {
        const clean = {};
        this.EDITABLE.forEach(k => { if (fields[k] !== undefined) clean[k] = fields[k]; });
        this.levelChanged(this.local().level, clean.level);
        LocalStore.set('fs_profile', { ...this.local(), ...clean });
        const session = await this.session();
        if (!session) return;
        const db = window.mySupabase;
        const row = { ...clean, updated_at: new Date().toISOString() };
        try {
            const { data, error } = await db.from('profiles').update(row).eq('id', session.user.id).select('id');
            if (error) throw error;
            if (!data || !data.length) {
                const ins = await db.from('profiles').insert({ id: session.user.id, email: session.user.email, ...row });
                if (ins.error) throw ins.error;
            }
        } catch (e) {
            console.warn('Profile saved on this device only (run supabase/accounts/01_profiles.sql).', e.message || e);
        }
    },
    isOnboarded(profile) { return !!(profile && profile.level); }
};

// The day of your exam (Settings): '2027-03-14', or '' when none. Kept with the time you chose it, so the newest choice wins on every device.
const ExamDate = {
    get() { const v = LocalStore.get('exam_date', null); return v && /^\d{4}-\d{2}-\d{2}$/.test(v.date || '') ? v.date : ''; },
    set(date) { LocalStore.set('exam_date', { date: date || '', at: Date.now() }); },
    // Days left: 0 on the day, below 0 once it has passed, null when there is no date
    days() {
        const d = this.get(); if (!d) return null;
        const [y, m, day] = d.split('-').map(Number), now = new Date();
        return Math.round((Date.UTC(y, m - 1, day) - Date.UTC(now.getFullYear(), now.getMonth(), now.getDate())) / 864e5);
    }
};

// Days you practised, for the streak on the Today screen (kept on this device for now)
const Activity = {
    key: 'fs_activity',
    day(d = new Date()) {
        return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
    },
    record() {
        const days = LocalStore.get(this.key, {});
        const today = this.day();
        days[today] = (days[today] || 0) + 1;
        const keys = Object.keys(days).sort();
        keys.slice(0, Math.max(0, keys.length - 400)).forEach(k => delete days[k]);
        LocalStore.set(this.key, days);
    },
    today() { return LocalStore.get(this.key, {})[this.day()] || 0; },
    streak() {
        const days = LocalStore.get(this.key, {});
        const d = new Date();
        if (!days[this.day(d)]) d.setDate(d.getDate() - 1);   // today not started yet: count up to yesterday
        let n = 0;
        while (days[this.day(d)]) { n += 1; d.setDate(d.getDate() - 1); }
        return n;
    }
};

// One header for every page: <header id="app-header"></header>. Styles: css/look.css (nx-…), pictures: icons/art
// Practise and Learn open a list of pages; on a phone or tablet, one Menu button shows everything.
const NAV_GROUPS = [
    ['Practise', [
        ['speaking.html', 'Speaking', 'Record an answer and get it corrected', 'speaking'], ['writing.html', 'Writing', 'Messages, articles and opinions', 'writing'],
        ['listening.html', 'Listening', 'Audio with questions and transcripts', 'listening'], ['reading.html', 'Reading', 'Texts: tap a word to translate it', 'reading'],
        ['mistakes.html', 'My mistakes', 'Practise your own corrections', 'mistakes']]],
    ['Learn', [
        ['vocab.html', 'Vocabulary', 'Topics from A1 to C2', 'vocabulary'], ['stories.html', 'Histoires en images', '96 picture stories', 'stories'],
        ['lesson.html', 'Grammar', 'Lessons from A1 to C2', 'grammar'],
        ['conjugations.html', 'Conjugations', '2,062 verbs in every tense', 'conjugations']]]
];
const NAV_LINKS = [['exam.html', 'Mock exams'], ['progress.html', 'My progress'], ['translator.html', 'Translate']];
const escapeHeader = (t) => t.replace(/[&<>"]/g, (c) => `&#${c.charCodeAt(0)};`);
function renderAppHeader() {
    const header = document.getElementById('app-header');
    if (!header) return;
    const page = location.pathname.split('/').pop() || 'index.html';
    const inExam = page === 'exam.html' || page === 'exam-test.html';
    const isOn = (href) => href === 'exam.html' ? inExam : href === page;
    const cur = (href) => isOn(href) ? ' aria-current="page"' : '';
    const item = ([href, label, note, art]) => `<a href="${href}" class="nx-item"${cur(href)}><span class="nx-ic nx-t-${art}"><img src="icons/art/${art}.svg" alt="" width="36" height="36"></span><span><b>${label}</b><small>${note}</small></span></a>`;
    const chevron = '<svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M3.5 6L8 10.500 12.500 6" stroke="currentColor" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round"/></svg>';
    const letter = ((Account.local().display_name || '').trim()[0] || '').toUpperCase();
    const person = '<svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor" aria-hidden="true"><circle cx="12" cy="8" r="4.500"/><path d="M3.500 21a8.500 8.500 0 0 1 17 0z"/></svg>';
    const row = (href, label) => `<a href="${href}" class="nx-row"${cur(href)}>${label}</a>`;
    header.className = 'nx-bar bg-white border-b border-slate-200 sticky top-0 z-50 shrink-0';
    header.innerHTML = `
        <div class="nx-bar-in">
            <a href="index.html" class="nx-brand"><img src="icons/art/logo.svg" alt="" width="36" height="36">Apprendre le Français</a>
            <nav class="nx-nav" aria-label="Main">
                <a href="index.html" class="nx-link"${cur('index.html')}>Home</a>
                ${NAV_GROUPS.map(([name, items], i) => `<div class="nx-drop"><button type="button" class="nx-link${items.some(([h]) => isOn(h)) ? ' nx-on' : ''}" aria-expanded="false" aria-controls="nx-pop-${i}">${name}${chevron}</button><div id="nx-pop-${i}" class="nx-pop nx-wide" hidden>${items.map(item).join('')}</div></div>`).join('')}
                ${NAV_LINKS.map(([href, label]) => `<a href="${href}" class="nx-link"${cur(href)}>${label}</a>`).join('')}
            </nav>
            <div class="nx-drop nx-acct" data-account>
                <button type="button" class="nx-me" aria-expanded="false" aria-controls="nx-pop-me" aria-label="Your account">${letter ? escapeHeader(letter) : person}</button>
                <div id="nx-pop-me" class="nx-pop nx-right" hidden>${row('settings.html', 'Settings')}${row('admin.html', 'Admin')}<button id="logoutBtn" type="button" class="nx-row">Log out</button></div>
            </div>
            <button id="nav-menu-btn" type="button" class="nx-burger" aria-expanded="false" aria-controls="nav-menu"><svg viewBox="0 0 18 18" fill="none" aria-hidden="true"><path d="M2 4h14M2 9h14M2 14h14" stroke="currentColor" stroke-width="2.400" stroke-linecap="round"/></svg>Menu</button>
        </div>
        <nav id="nav-menu" class="nx-sheet" aria-label="Menu" data-scroll-ok hidden>
            ${row('index.html', 'Home')}
            ${NAV_GROUPS.map(([name, items]) => `<h2>${name}</h2>${items.map(item).join('')}`).join('')}
            <hr>${NAV_LINKS.map(([href, label]) => row(href, label)).join('')}
            <div data-account><hr>${row('settings.html', 'Settings')}${row('admin.html', 'Admin')}<button type="button" class="nx-row" data-logout>Log out</button></div>
        </nav>`;
    // One open list at a time; a click outside, Escape or the same button closes it
    const buttons = [...header.querySelectorAll('button[aria-controls]')];
    const panel = (btn) => header.querySelector('#' + btn.getAttribute('aria-controls'));
    const setOpen = (btn, open) => { if (!panel(btn)) return;   // the account list is gone for visitors
        panel(btn).hidden = !open; btn.setAttribute('aria-expanded', open); };
    const closeAll = (but) => buttons.forEach(b => { if (b !== but) setOpen(b, false); });
    buttons.forEach(b => b.addEventListener('click', () => { closeAll(b); setOpen(b, panel(b).hidden); }));
    document.addEventListener('click', (e) => { if (!e.target.closest('#app-header button[aria-controls], .nx-pop, .nx-sheet')) closeAll(); });
    header.addEventListener('click', (e) => { if (e.target.closest('.nx-pop a, .nx-sheet a')) closeAll(); });
    document.addEventListener('keydown', (e) => { const b = e.key === 'Escape' && buttons.find(x => panel(x) && !panel(x).hidden); if (b) { setOpen(b, false); b.focus(); } });
    // Keyboard users: a "Skip to content" link, shown when it gets focus
    const main = document.querySelector('main');
    if (main && !document.getElementById('skip-link')) {
        if (!main.id) main.id = 'main-content';
        if (!main.hasAttribute('tabindex')) main.setAttribute('tabindex', '-1');
        main.classList.add('focus:outline-none');
        const skip = document.createElement('a');
        skip.id = 'skip-link'; skip.href = '#' + main.id; skip.textContent = 'Skip to content';
        skip.className = 'sr-only focus:not-sr-only focus:fixed focus:top-2 focus:left-2 focus:z-[60] focus:bg-white focus:text-indigo-700 focus:font-bold focus:px-4 focus:py-2 focus:rounded-lg focus:shadow-lg';
        header.before(skip);
    }
    // Tabs that scroll sideways: no scrollbar
    if (!document.getElementById('app-header-style')) {
        const st = document.createElement('style');
        st.id = 'app-header-style';
        st.textContent = '[role=tablist]{scrollbar-width:none}[role=tablist]::-webkit-scrollbar{display:none}#app-header nav::-webkit-scrollbar{display:none}';
        document.head.appendChild(st);
    }
}

// Admin-only parts of a page. Students see only the main course; some extra material
// (the 720 practice questions in Speaking, the 5,000 most common words, Words by ear,
// the Mon lexique TCF exam words and Vocab topics 66–70) is kept for admins.
// Mark an element with data-admin-only and it shows only to admins. In code, read
// Admin.on, and listen for the 'admin-change' event (detail: true/false), which fires
// once the profile has loaded. This only hides things: it is not a security check.
const Admin = {
    on: false,
    isRole(r) { return String(r || '').trim().toLowerCase() === 'admin'; },
    cached() { try { return this.isRole(sessionStorage.getItem('fs_role')); } catch (e) { return false; } },
    set(on) {
        on = !!on;
        const changed = on !== this.on;
        this.on = on;
        document.documentElement.classList.toggle('is-admin', on);
        if (changed) document.dispatchEvent(new CustomEvent('admin-change', { detail: on }));
    }
};
window.Admin = Admin;
(function () {
    const css = document.createElement('style');
    css.textContent = 'html:not(.is-admin) [data-admin-only]{display:none!important}';
    document.head.appendChild(css);
    Admin.on = Admin.cached();
    if (Admin.on) document.documentElement.classList.add('is-admin');
})();

// Wire every Logout button (id="logoutBtn" or data-logout) on page load,
// and show the Admin links only to admins.
document.addEventListener('DOMContentLoaded', () => {
    renderAppHeader();
    document.querySelectorAll('#logoutBtn, [data-logout]').forEach((btn) => {
        btn.addEventListener('click', logout);
    });
    const adminLinks = document.querySelectorAll('a[href="admin.html"]');
    const showAdmin = (on) => {
        adminLinks.forEach(a => { a.style.display = on ? '' : 'none'; });
        Admin.set(on);
    };
    showAdmin(Admin.cached());
    if (window.mySupabase) {
        Account.profile().then(({ profile }) => showAdmin(Admin.isRole(profile && profile.role)));
    }
    GuestBanner.show();
});

// ---------- Who runs the site: shown on the legal pages and in the footer ----------
// Leave email empty to use the contact form (contact.html) instead of showing an address.
const SITE = {
    brand: 'Apprendre le Français',
    email: '',                          // e.g. hello@your-domain.com (optional)
    updated: 'December 26, 2026'         // change when the Terms or Privacy policy change
};
const contactHref = (topic) => SITE.email ? 'mailto:' + SITE.email : 'contact.html' + (topic ? '?topic=' + topic : '');
const SiteInfo = {
    fill() {
        document.querySelectorAll('[data-site]').forEach(el => {
            const k = el.dataset.site;
            if (k === 'email-link') { el.textContent = SITE.email || 'our contact form'; el.href = contactHref(el.dataset.topic); }
            else if (SITE[k] !== undefined) el.textContent = SITE[k];
        });
    },
    // Terms · Privacy · Contact at the end of every page
    footer() {
        if (document.getElementById('site-footer')) return;
        const host = document.querySelector('.nx-login-form') || document.getElementById('scroller') || document.querySelector('main') || document.body;
        const f = document.createElement('footer');
        f.id = 'site-footer';
        f.className = 'max-w-6xl mx-auto w-full px-4 py-6 text-xs text-slate-500 flex flex-wrap items-center justify-center gap-x-4 gap-y-2';
        f.innerHTML = `<span>© ${new Date().getFullYear()} ${SITE.brand}</span>
            <a href="terms.html" class="inline-flex items-center min-h-[40px] px-1 hover:text-indigo-700 underline-offset-2 hover:underline">Terms</a>
            <a href="privacy.html" class="inline-flex items-center min-h-[40px] px-1 hover:text-indigo-700 underline-offset-2 hover:underline">Privacy</a>
            <a href="${contactHref()}" class="inline-flex items-center min-h-[40px] px-1 hover:text-indigo-700 underline-offset-2 hover:underline">Contact</a>`;
        host.appendChild(f);
    }
};
document.addEventListener('DOMContentLoaded', () => { SiteInfo.fill(); SiteInfo.footer(); });

// ---------- "Please sign in" messages get a Sign in link, wherever a page shows them ----------
const SignInLinks = {
    start() {
        if (!window.MutationObserver || !document.body) return;
        const fix = (root) => {
            const walk = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
            const hits = [];
            while (walk.nextNode()) if (/Please sign in to/.test(walk.currentNode.nodeValue)) hits.push(walk.currentNode.parentElement);
            hits.forEach(el => {
                if (!el || el.closest('a, button, textarea, [data-signin]') || el.querySelector('[data-signin]')) return;
                const a = document.createElement('a');
                a.href = 'login.html'; a.dataset.signin = '1'; a.textContent = 'Sign in';
                a.className = 'ml-1 font-bold underline';
                el.append(' ', a);
            });
        };
        new MutationObserver((list) => list.forEach(m => {
            const el = m.target.nodeType === 1 ? m.target : m.target.parentElement;
            if (el && !el.closest('[data-signin]')) fix(el);
        })).observe(document.body, { childList: true, characterData: true, subtree: true });
    }
};
document.addEventListener('DOMContentLoaded', () => SignInLinks.start());

// ---------- Visitors who are not signed in ----------
// Free pages work for everyone; a banner explains what signing in adds, and "Log out" becomes "Sign in".
const GuestBanner = {
    async show() {
        const page = location.pathname.split('/').pop() || 'index.html';
        if (['login.html', 'reset.html', 'welcome.html'].includes(page) || !window.mySupabase) return;
        if (await Account.session()) return;
        document.querySelectorAll('#app-header [data-account]').forEach((box, i) => {   // the bar, then the phone menu
            const a = document.createElement('a');
            a.href = 'login.html'; a.textContent = 'Sign in'; a.className = 'nx-signin';
            if (i === 1) a.style.cssText = 'display:flex;justify-content:center;margin:12px 12px 0;min-height:48px';
            box.replaceWith(a);
            if (i === 0) a.classList.add('nx-acct');
        });
        if (['terms.html', 'privacy.html', 'contact.html'].includes(page)) return;   // legal and contact pages: Sign in button, no banner
        let hidden = false;
        try { hidden = sessionStorage.getItem('fs_guest_banner') === 'hidden'; } catch (e) {}
        const header = document.getElementById('app-header');
        if (hidden || !header || document.getElementById('guest-banner')) return;
        const bar = document.createElement('div');
        bar.id = 'guest-banner';
        bar.setAttribute('role', 'status');
        bar.className = 'nx-guest shrink-0 text-sm';
        bar.innerHTML = `<div class="max-w-6xl mx-auto px-4 py-2 flex flex-wrap items-center gap-x-3 gap-y-1">
            <span class="flex-1 min-w-[14rem]">You're trying the app as a guest. Lessons, flashcards and verb tables are free. <b>Sign in to save your progress</b> and to get 5 free AI uses.</span>
            <a href="login.html?mode=signup" class="nx-signin">Create a free account</a>
            <a href="login.html" class="inline-flex items-center min-h-[40px] px-1 font-semibold underline">Sign in</a>
            <button type="button" class="w-10 h-10 rounded-lg" aria-label="Hide this message">✕</button></div>`;
        bar.querySelector('button').addEventListener('click', () => { bar.remove(); try { sessionStorage.setItem('fs_guest_banner', 'hidden'); } catch (e) {} });
        header.insertAdjacentElement('afterend', bar);
    }
};

// ---------- Progress that follows you to every device ----------
// Progress lives on this device (localStorage) so pages work offline. When you are signed in, each
// kind of progress is also kept in your account (user_progress, module_type 'state', column data),
// and on another device the two copies are combined so nothing is lost.
const ProgressSync = (function () {
    const byId = (cap) => (a, b) => {   // lists of items with an id: keep both, this device first
        const seen = new Set(), out = [];
        [...(Array.isArray(a) ? a : []), ...(Array.isArray(b) ? b : [])].forEach(x => { if (x && x.id && !seen.has(x.id)) { seen.add(x.id); out.push(x); } });
        return out.slice(0, cap);
    };
    const perKey = (pick) => (a, b) => {
        const out = { ...(b || {}) };
        Object.entries(a || {}).forEach(([k, v]) => { out[k] = k in out ? pick(v, out[k]) : v; });
        return out;
    };
    const latest = perKey((x, y) => ((x && x.at) || 0) >= ((y && y.at) || 0) ? x : y);
    // How to combine the copy on this device (a) with the copy in the account (b)
    const KEYS = {
        lessons_done: perKey((x, y) => x || y),
        // A word taken out of Review or unticked is { box: 0, at: time }: then the newer change wins (a practised word's
        // time is its due date minus its box's interval), so a removal sticks and later practice still counts.
        vocab_progress: perKey((x, y) => {
            if (!x.box || !y.box) { const t = (p) => p.at || ((p.due || 0) - (({ 1: 0, 2: 1, 3: 3, 4: 7, 5: 21 })[p.box] || 0) * 86400000); return t(x) >= t(y) ? x : y; }
            return ((x.box || 0) > (y.box || 0) || ((x.box || 0) === (y.box || 0) && (x.due || 0) >= (y.due || 0))) ? x : y;
        }),
        vocab_words: perKey((x) => x),
        star_words: perKey((x, y) => ((x && x.at) || 0) >= ((y && y.at) || 0) ? x : y),
        vocab_hooks: perKey((x) => x),
        vocab_topic_stats: perKey((x, y) => ((x.known || 0) >= (y.known || 0) ? x : y)),
        fs_activity: perKey((x, y) => Math.max(Number(x) || 0, Number(y) || 0)),
        conj_practice: (a, b) => ((a && a.total) || 0) >= ((b && b.total) || 0) ? a : b,
        writing_results: latest,
        writing_drafts: perKey((x) => x),
        writing_samples: perKey((x) => x),
        writing_own: byId(500),
        speak_results: latest,
        speak_samples: perKey((x) => x),
        speak_scenes: perKey((x, y) => String(x) >= String(y) ? x : y),
        speak_shadow: perKey((x, y) => ((x.best || 0) >= (y.best || 0) ? x : y)),
        speak_tasks: byId(1000),
        lib_results: latest,
        lib_mine: byId(40),
        lib_attempts: byId(500),
        lib_th: perKey((x) => x),
        nclc_goal: (a) => a,
        mistake_box: latest,
        story_stats: (a, b) => ((a && a.done) || 0) >= ((b && b.done) || 0) ? a : b,
        exam_date: (a, b) => ((a && a.at) || 0) >= ((b && b.at) || 0) ? a : b
    };
    const read = (k) => { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } };
    const nativeSet = Storage.prototype.setItem;
    let user = null, ready = false, dirty = new Set(), timer = null, applying = false;
    const table = () => window.mySupabase.from('user_progress');

    async function push() {
        timer = null;
        if (!user || !dirty.size) return;
        const keys = [...dirty]; dirty.clear();
        const rows = keys.map(k => ({ user_id: user.id, module_type: 'state', module_id: k, completed: true, data: read(k), updated_at: new Date() }))
            .filter(r => r.data !== null && JSON.stringify(r.data).length < 1400000);
        if (!rows.length) return;
        try {
            const { error } = await table().upsert(rows, { onConflict: 'user_id, module_type, module_id' });
            if (error) keys.forEach(k => dirty.add(k));   // try again on the next change
        } catch (e) { keys.forEach(k => dirty.add(k)); }
    }
    function markDirty(k) {
        if (applying || !(k in KEYS)) return;
        dirty.add(k);
        if (ready && user && !timer) timer = setTimeout(push, 2500);
    }
    // Every save on this device marks that kind of progress for upload
    Storage.prototype.setItem = function (k, v) {
        nativeSet.call(this, k, v);
        try { if (this === window.localStorage) markDirty(k); } catch (e) {}
    };
    document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'hidden' && timer) { clearTimeout(timer); push(); } });

    async function start() {
        const page = (location.pathname.split('/').pop() || 'index.html');
        if (['login.html', 'reset.html'].includes(page) || !window.mySupabase) return;
        try {
            const { data } = await window.mySupabase.auth.getUser();
            user = data && data.user;
        } catch (e) { user = null; }
        if (!user) return;
        // Someone else's progress on this shared device is not mixed into this account
        const owner = read('fs_progress_owner');
        applying = true;
        if (owner && owner !== user.id) Object.keys(KEYS).forEach(k => localStorage.removeItem(k));
        nativeSet.call(localStorage, 'fs_progress_owner', JSON.stringify(user.id));
        applying = false;
        let rows = [];
        try {
            const { data, error } = await table().select('module_id, data').eq('user_id', user.id).eq('module_type', 'state');
            if (error) { ready = true; return; }   // the table or its data column is not set up yet
            rows = data || [];
        } catch (e) { ready = true; return; }
        let changed = false;
        applying = true;
        const remote = {};
        rows.forEach(r => { if (r.module_id in KEYS) remote[r.module_id] = r.data; });
        Object.keys(KEYS).forEach(k => {
            const local = read(k), cloud = remote[k];
            if (cloud == null && local == null) return;
            const merged = cloud == null ? local : local == null ? cloud : KEYS[k](local, cloud);
            const m = JSON.stringify(merged);
            if (m !== JSON.stringify(local)) { nativeSet.call(localStorage, k, m); changed = true; }
            if (m !== JSON.stringify(cloud)) dirty.add(k);
        });
        applying = false;
        ready = true;
        if (dirty.size) push();
        // Progress arrived from another device: show it (once per visit)
        let shown = false;
        try { shown = sessionStorage.getItem('fs_synced') === '1'; sessionStorage.setItem('fs_synced', '1'); } catch (e) { shown = true; }
        if (changed && !shown) location.reload();
    }
    document.addEventListener('DOMContentLoaded', () => { start(); });
    return { push, start, KEYS };
})();

// ---------- A new version of the app ----------
// The published site writes its version into every page (<meta name="app-version">) and into version.json.
// A page left open while the app is updated would keep the old files: when you come back to it (or every
// few minutes) it compares the two and offers « Reload » for the new version. APP_VERSION also goes on the
// files a page loads later (?v=…), so the browser never reuses an old copy.
const APP_VERSION = (document.querySelector('meta[name="app-version"]') || {}).content || '';
(function () {
    if (!APP_VERSION || location.protocol === 'file:') return;
    let shown = false, last = 0;
    async function check() {
        if (shown || document.hidden || Date.now() - last < 60e3) return;
        last = Date.now();
        try {
            const r = await fetch('version.json?t=' + Date.now(), { cache: 'no-store' });
            const v = r.ok ? (await r.json()).v : '';
            if (!v || v === APP_VERSION) return;
            shown = true;
            const bar = document.createElement('div');
            bar.setAttribute('role', 'status');
            bar.style.cssText = 'position:fixed;left:50%;bottom:16px;transform:translateX(-50%);z-index:9999;display:flex;gap:12px;align-items:center;background:#14251f;color:#fff;padding:10px 12px 10px 16px;border-radius:14px;box-shadow:0 10px 30px rgba(0,0,0,.25);font:600 16px/1.3 inherit;max-width:calc(100vw - 32px)';
            bar.innerHTML = '<span>The app has been updated.</span><button type="button" style="min-height:40px;padding:0 14px;border-radius:10px;border:0;background:#f5b82e;color:#14251f;font:inherit;font-weight:800;cursor:pointer">Reload</button>';
            bar.querySelector('button').addEventListener('click', () => location.reload());
            document.body.appendChild(bar);
        } catch (e) {}
    }
    document.addEventListener('visibilitychange', check);
    window.addEventListener('focus', check);
    setInterval(check, 5 * 60e3);
})();

// ---------- Install as an app (phones and computers) ----------
// Registers sw.js (offline copies of the pages) and powers any [data-install] button:
// Android / Chrome / Edge show their install prompt; on iPhone we explain Share > Add to Home Screen.
const InstallApp = (function () {
    let prompt = null;
    const standalone = () => window.matchMedia('(display-mode: standalone)').matches || window.navigator.standalone === true;
    const ios = () => /iphone|ipad|ipod/i.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
    const show = () => document.querySelectorAll('[data-install]').forEach(b => b.classList.toggle('hidden', standalone() || !(prompt || ios())));
    if ('serviceWorker' in navigator && location.protocol !== 'file:') {
        window.addEventListener('load', () => navigator.serviceWorker.register('sw.js').catch(() => {}));
    }
    window.addEventListener('beforeinstallprompt', (e) => { e.preventDefault(); prompt = e; show(); });
    window.addEventListener('appinstalled', () => { prompt = null; show(); });
    document.addEventListener('click', async (e) => {
        const b = e.target.closest('[data-install]');
        if (!b) return;
        if (prompt) { prompt.prompt(); try { await prompt.userChoice; } catch (err) {} prompt = null; show(); return; }
        if (ios()) alert('To install on iPhone or iPad:\n\n1. Tap the Share button (the square with an arrow) at the bottom of Safari.\n2. Choose "Add to Home Screen".\n3. Tap "Add".\n\nThe app then opens from its own icon, full screen.');
    });
    document.addEventListener('DOMContentLoaded', show);
    return { show, standalone };
})();
