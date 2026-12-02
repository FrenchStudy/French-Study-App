// js/connector-page.js - Vocab Topic 3 (Connectors), first step: Groups · Traps · Verb + (Practice is in scale-tool.js).
//   Groups: what the second idea does (16 jobs). Learn the big word of each job first; the small ones do the same job.
//   Traps:  words that don't mean what they look like.  Verb +: the connectors followed by the subjonctif (hook BAPAAD).
// Meanings and examples come from window.CONNECTORS (js/connectors-data.js) when it has the word.
// ConnectorPage.explore(type, body, ctx) is called by scale-tool.js; ctx = { speak }.
window.ConnectorPage = (function () {
const esc = (s) => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

// [emoji, job, big word, its English, example (fr, en), colour, the other words of the same job]
const GROUPS = [
    ['➕', 'Add', 'de plus', 'moreover', ["J'aime Paris. De plus, la vie y est belle.", 'I like Paris. Moreover, life is good there.'], '#059669',
        ['et', 'aussi', 'en outre', 'par ailleurs', 'non seulement… mais aussi', 'de la même façon', 'quant à']],
    ['🔍', 'Explain / example', 'par exemple', 'for example', ["J'adore les fruits, par exemple les fraises.", 'I love fruit, for example strawberries.'], '#0891b2',
        ["c'est-à-dire", 'autrement dit', "en d'autres termes", 'en fait', 'en réalité', 'en effet', 'effectivement', 'notamment', 'en particulier', 'entre autres', "c'est le cas de", "c'est ainsi que"]],
    ['↔️', 'Contrast', 'cependant', 'however', ['Il pleut. Cependant, nous sortons.', "It's raining. However, we go out."], '#1d4ed8',
        ['mais', 'pourtant', 'toutefois', 'néanmoins', 'en revanche', 'au contraire', "à l'inverse", 'contrairement à', 'tandis que', 'alors que', 'au lieu de', 'or', "d'un autre côté"]],
    ['🤝', 'Yes, but…', 'même si', 'even if', ["Même si c'est cher, j'y vais.", "Even if it's expensive, I'm going."], '#4338ca',
        ['bien que', 'quoique', 'certes', 'malgré', 'en dépit de']],
    ['🔀', 'Choose', 'ou', 'or', ['Tu veux du thé ou du café ?', 'Do you want tea or coffee?'], '#7c3aed',
        ['soit… soit', "l'un ou l'autre", "d'un côté… de l'autre"]],
    ['❓', 'Cause', 'parce que', 'because', ['Je reste parce que je suis malade.', "I'm staying because I'm ill."], '#d97706',
        ['car', 'comme', 'puisque', 'étant donné que', 'vu que', 'attendu que', 'du fait que', 'dans la mesure où', 'sous prétexte que', 'grâce à', 'à cause de', 'en raison de', 'par suite de', 'sous la pression de', 'par']],
    ['➡️', 'Result', 'donc', 'so', ['Je suis fatigué, donc je dors.', "I'm tired, so I sleep."], '#be123c',
        ['alors', 'ainsi', 'par conséquent', 'en conséquence', 'conséquemment', 'de ce fait', 'si bien que', "c'est pourquoi", "c'est pour cette raison que", "d'où"]],
    ['🎯', 'Goal', 'pour que', 'so that', ['Je parle lentement pour que tu comprennes.', 'I speak slowly so that you understand.'], '#c026d3',
        ['pour', 'afin que', 'de peur que', 'de crainte que', 'en vue de']],
    ['🚧', 'Condition', 'si', 'if', ['Si tu viens, on ira au cinéma.', "If you come, we'll go to the cinema."], '#0f766e',
        ['au cas où', 'dans le cas où', "dans l'hypothèse où", 'à condition que', 'à moins que', 'en admettant que', 'en supposant que', 'à supposer que']],
    ['🤔', 'Maybe', 'peut-être', 'maybe', ['Il viendra peut-être demain.', "Maybe he'll come tomorrow."], '#a16207',
        ['probablement', 'sans doute', 'apparemment']],
    ['⏱️', 'Time', 'quand', 'when', ['Quand il arrive, on mange.', 'When he arrives, we eat.'], '#475569',
        ['lorsque', 'dès que', 'aussitôt que', 'pendant que', 'au moment où', 'avant que', 'après que', 'après', 'depuis', 'depuis que', 'dès lors que', 'en même temps que']],
    ['🔢', 'Order', "d'abord", 'first', ["D'abord je lis, ensuite j'écris.", 'First I read, then I write.'], '#0d9488',
        ["tout d'abord", 'ensuite', 'puis', 'enfin', 'premièrement / deuxièmement', 'en premier lieu / en second lieu', 'en dernier lieu', "d'une part… d'autre part"]],
    ['🏁', 'Conclude', 'en conclusion', 'in conclusion', ['En conclusion, je suis pour.', "In conclusion, I'm for it."], '#9f1239',
        ['pour conclure', 'en résumé', 'en définitive', 'en un mot', 'finalement']],
    ['🚫', 'Except', 'sauf', 'except', ['Tout le monde est venu, sauf Paul.', 'Everyone came except Paul.'], '#57534e',
        ['à part', 'mis à part', 'hormis', 'excepté', 'en dehors de', 'à défaut de']],
    ['📍', 'Where / with', 'avec', 'with', ['Je vais au cinéma avec Marie.', "I'm going to the cinema with Marie."], '#2563eb',
        ['sans', 'chez', 'sur', 'sous', 'dans']],
    ['📏', 'How much', 'très', 'very', ['Ce film est très long.', 'This film is very long.'], '#ea580c',
        ['trop', 'beaucoup', 'peu', 'assez', 'plus', 'moins', 'vraiment', 'seulement']],
];
// English for words CONNECTORS may not have
const EN = {
    'et': 'and', 'aussi': 'also, too', 'en outre': 'furthermore', 'par ailleurs': 'besides, also', 'non seulement… mais aussi': 'not only… but also', 'de la même façon': 'in the same way', 'quant à': 'as for',
    "c'est-à-dire": 'that is to say', 'autrement dit': 'in other words', "en d'autres termes": 'in other words', 'en fait': 'actually, in fact', 'en réalité': 'in reality', 'en effet': 'indeed', 'effectivement': 'indeed, actually',
    'notamment': 'in particular, notably', 'en particulier': 'in particular', 'entre autres': 'among other things', "c'est le cas de": 'this is the case for', "c'est ainsi que": 'this is how',
    'mais': 'but', 'pourtant': 'yet, even so', 'toutefois': 'however', 'néanmoins': 'nevertheless', 'en revanche': 'on the other hand', 'au contraire': 'on the contrary', "à l'inverse": 'conversely',
    'contrairement à': 'unlike', 'tandis que': 'while, whereas', 'alors que': 'while, whereas', 'au lieu de': 'instead of', 'or': 'now, yet (in an argument)', "d'un autre côté": 'on the other hand',
    'bien que': 'although', 'quoique': 'although', 'certes': 'admittedly', 'malgré': 'despite', 'en dépit de': 'in spite of',
    'soit… soit': 'either… or', "l'un ou l'autre": 'one or the other', "d'un côté… de l'autre": 'on one side… on the other',
    'car': 'because, for', 'comme': 'as, since', 'puisque': 'since', 'étant donné que': 'given that', 'vu que': 'seeing that', 'attendu que': 'considering that', 'du fait que': 'due to the fact that',
    'dans la mesure où': 'insofar as', 'sous prétexte que': 'on the pretext that', 'grâce à': 'thanks to', 'à cause de': 'because of', 'en raison de': 'due to', 'par suite de': 'as a result of',
    'sous la pression de': 'under pressure from', 'par': 'by, through',
    'alors': 'so, then', 'ainsi': 'thus', 'par conséquent': 'consequently', 'en conséquence': 'as a result', 'conséquemment': 'consequently', 'de ce fait': 'as a result', 'si bien que': 'so much so that',
    "c'est pourquoi": "that's why", "c'est pour cette raison que": "that's the reason why", "d'où": 'hence',
    'pour': 'for, in order to', 'afin que': 'so that', 'de peur que': 'for fear that', 'de crainte que': 'for fear that', 'en vue de': 'with a view to',
    'au cas où': 'in case', 'dans le cas où': 'in the event that', "dans l'hypothèse où": 'assuming that', 'à condition que': 'provided that', 'à moins que': 'unless', 'en admettant que': 'assuming that',
    'en supposant que': 'supposing that', 'à supposer que': 'supposing that',
    'probablement': 'probably', 'sans doute': 'probably, no doubt', 'apparemment': 'apparently',
    'lorsque': 'when', 'dès que': 'as soon as', 'aussitôt que': 'as soon as', 'pendant que': 'while', 'au moment où': 'at the moment when', 'avant que': 'before', 'après que': 'after', 'après': 'after',
    'depuis': 'since, for', 'depuis que': 'since', 'dès lors que': 'from the moment that', 'en même temps que': 'at the same time as',
    "tout d'abord": 'first of all', 'ensuite': 'then, next', 'puis': 'then', 'enfin': 'finally', 'premièrement / deuxièmement': 'firstly / secondly', 'en premier lieu / en second lieu': 'in the first place / secondly',
    'en dernier lieu': 'lastly', "d'une part… d'autre part": 'on the one hand… on the other',
    'pour conclure': 'to conclude', 'en résumé': 'to sum up', 'en définitive': 'ultimately', 'en un mot': 'in a word', 'finalement': 'finally, in the end',
    'à part': 'apart from', 'mis à part': 'apart from', 'hormis': 'except for', 'excepté': 'except', 'en dehors de': 'apart from, outside', 'à défaut de': 'for lack of',
    'sans': 'without', 'chez': 'at the home of', 'sur': 'on, about', 'sous': 'under', 'dans': 'in, inside',
    'trop': 'too, too much', 'beaucoup': 'a lot', 'peu': 'little, not much', 'assez': 'enough, quite', 'plus': 'more, no longer', 'moins': 'less', 'vraiment': 'really', 'seulement': 'only'
};
const TRAPS = [
    ['or', 'looks like "or"', 'yet / now (in an argument)', ['Il voulait partir. Or, il devait travailler.', 'He wanted to leave. Yet he had to work.']],
    ['car', 'looks like a car', 'because', ['Je reste, car il pleut.', "I'm staying, because it's raining."]],
    ['alors que', 'looks like "then"', 'while / whereas', ['Il travaille alors que je dors.', 'He works while I sleep.']],
    ['en effet', 'looks like "in effect"', 'indeed', ["C'est difficile. En effet, c'est long.", "It's hard. Indeed, it's long."]],
    ['sauf', 'looks like "safe"', 'except (think "save for")', ['Tous, sauf moi.', 'Everyone except me.']],
    ['ne… plus', 'plus = more', 'no longer', ['Je ne fume plus.', 'I no longer smoke.']],
    ['peu / un peu', 'both look like "little"', 'peu = not much · un peu = a bit', ['Il mange peu. / Il mange un peu.', "He doesn't eat much. / He eats a bit."]],
];
const SUBJ = [['B', 'bien que · quoique', 'although'], ['A', 'afin que', 'so that'], ['P', 'pour que', 'so that'], ['A', 'à condition que', 'provided that'],
    ['A', 'à moins que', 'unless'], ['D', 'de peur que · de crainte que', 'for fear that'], ['+', 'avant que', 'before']];
const FRAME = ["D'une part", ', le document 1 affirme que… ', "D'autre part", ', le document 2 soutient que… ', 'Certes', ', …, ', 'mais', '… ', 'En revanche', ', … ', 'Par conséquent', ', … ', 'En conclusion', ', je pense que…'];

const info = (fr) => {
    for (const r of ((window.CONNECTORS || {}).roles || [])) { const w = r.words.find(x => x.fr === fr || x.key === fr); if (w) return { en: EN[fr] || w.en, ex: w.ex, note: w.note }; }
    return { en: EN[fr] || '', ex: null, note: '' };
};

const CSS = `
.cp{display:grid;gap:12px}
.cp-lead{font-size:var(--fs-base);color:#334155;line-height:1.5;margin:0}
.cp-grid{display:grid;gap:10px}
.cp-card{width:100%;text-align:left;background:#fff;border:1px solid #e2e8f0;border-radius:16px;padding:12px 14px;display:flex;flex-direction:column;gap:6px;cursor:pointer;font:inherit;color:#0f172a}
.cp-card:hover{border-color:#a5b4fc}
.cp-card[aria-expanded="true"]{border:2px solid var(--c);padding:11px 13px}
.cp-head{display:flex;align-items:center;gap:12px}
.cp-dot{width:44px;height:44px;flex:none;border-radius:12px;display:grid;place-items:center;font-size:22px;background:color-mix(in srgb,var(--c) 14%,#fff)}
.cp-job{font-size:var(--fs-xs);font-weight:700;letter-spacing:.04em;text-transform:uppercase;color:#64748b}
.cp-key{font-size:var(--fs-xl);font-weight:900;line-height:1.2}.cp-en{font-size:var(--fs-sm);color:#64748b}
.cp-body{display:grid;gap:8px;border-top:1px solid #e2e8f0;padding-top:10px;margin-top:2px;cursor:default}
.cp-ex{font-size:var(--fs-base);font-style:italic;color:#1e293b;background:#f8fafc;border-radius:12px;padding:10px 12px;cursor:pointer}
.cp-ex div{font-style:normal;font-size:var(--fs-sm);color:#64748b}
.cp-words{display:flex;flex-wrap:wrap;gap:6px}
.cp-w{min-height:40px;padding:0 12px;border-radius:999px;border:1px solid #cbd5e1;background:#fff;font:inherit;font-size:var(--fs-sm);font-weight:700;color:#334155;cursor:pointer}
.cp-w[aria-pressed="true"]{background:var(--c);border-color:var(--c);color:#fff}
.cp-det{font-size:var(--fs-sm);color:#334155;background:#f8fafc;border:1px solid #e2e8f0;border-radius:12px;padding:10px 12px;display:grid;gap:4px}
.cp-det b{font-size:var(--fs-base)}.cp-det .n{color:#be123c;font-weight:700}
.cp-panel{display:none}
.cp-trap{background:#fff;border:1px solid #e2e8f0;border-radius:16px;padding:14px 16px;display:grid;gap:6px;cursor:pointer}
.cp-trap .fr{font-size:var(--fs-xl);font-weight:900}.cp-trap s{font-size:var(--fs-sm);color:#b91c1c}
.cp-trap .ok{font-size:var(--fs-base);font-weight:800;color:#047857}.cp-trap .ex{font-size:var(--fs-sm);font-style:italic;color:#475569}
.cp-hook{font-size:var(--fs-xl);letter-spacing:.1em;color:#e11d48;font-weight:900}
.cp-list{background:#fff;border:1px solid #e2e8f0;border-radius:16px;padding:6px 14px}
.cp-row{display:flex;align-items:center;gap:12px;min-height:48px;border-bottom:1px solid #f1f5f9;cursor:pointer}.cp-row:last-child{border-bottom:0}
.cp-row .l{width:32px;height:32px;border-radius:8px;background:#ffe4e6;color:#e11d48;font-weight:900;display:grid;place-items:center;flex:none}
.cp-row .fr{font-size:var(--fs-base);font-weight:800;flex:1}.cp-row .en{font-size:var(--fs-sm);color:#64748b}
.cp-two{display:grid;gap:10px}
.cp-box{border-radius:16px;padding:14px;font-size:var(--fs-base);cursor:pointer}
.cp-box small{display:block;font-size:var(--fs-xs);font-weight:800;letter-spacing:.04em}
.cp-red{background:#fff1f2;border:1px solid #fecdd3}.cp-red small{color:#be123c}
.cp-green{background:#ecfdf5;border:1px solid #a7f3d0}.cp-green small{color:#047857}
@media (min-width:1024px){
 .cp-split{display:grid;grid-template-columns:minmax(0,1fr) 22rem;gap:20px;align-items:start}
 .cp-grid.g3{grid-template-columns:repeat(3,minmax(0,1fr))}
 .cp-split .cp-card{flex-direction:row;align-items:center}
 .cp-split .cp-card[aria-expanded="true"]{background:color-mix(in srgb,var(--c) 6%,#fff)}
 .cp-split .cp-body{display:none}
 .cp-panel{display:grid;gap:10px;position:sticky;top:16px;background:#fff;border:2px solid var(--c);border-radius:18px;padding:18px}
 .cp-panel .cp-key{font-size:var(--fs-3xl,32px)}
 .cp-two.wide{grid-template-columns:repeat(2,minmax(0,1fr));align-items:start}
}`;
function css() { if (!document.getElementById('cp-css')) { const s = document.createElement('style'); s.id = 'cp-css'; s.textContent = CSS; document.head.appendChild(s); } }

function detail(fr, c) {
    const w = info(fr);
    return `<div class="cp-det" style="--c:${c}"><b lang="fr">${esc(fr)}</b>${w.en ? `<span>= ${esc(w.en)}</span>` : ''}
        ${w.ex ? `<span class="cp-ex" data-say="${esc(w.ex[0])}" lang="fr">« ${esc(w.ex[0])} »<div>${esc(w.ex[1])}</div></span>` : ''}${w.note ? `<span class="n">${esc(w.note)}</span>` : ''}</div>`;
}
function groupBody(g, open) {
    const [e, job, key, en, ex, c, more] = g;
    return `<span class="cp-ex" data-say="${esc(ex[0])}" lang="fr">« ${esc(ex[0])} »<div>${esc(ex[1])}</div></span>
        <span class="cp-job">Same job</span>
        <span class="cp-words">${more.map(w => `<button type="button" class="cp-w" data-w="${esc(w)}" aria-pressed="${w === open}" lang="fr">${esc(w)}</button>`).join('')}</span>
        ${open ? detail(open, c) : '<span class="cp-job" style="text-transform:none;letter-spacing:0;font-weight:600">Tap a word for its meaning and an example.</span>'}`;
}

function groups(body, ctx) {
    let cur = 2, word = null;
    const draw = () => {
        const g = GROUPS[cur];
        body.innerHTML = `<div class="cp"><p class="cp-lead">Ask yourself <b>what the second idea does</b>. Learn the <b>big word</b> of each job first: the small ones do the same job.</p>
          <div class="cp-split"><div class="cp-grid g3">${GROUPS.map((x, i) => `<div class="cp-card" style="--c:${x[5]}" aria-expanded="${i === cur}" data-g="${i}" role="button" tabindex="0">
            <span class="cp-head"><span class="cp-dot" aria-hidden="true">${x[0]}</span><span style="display:flex;flex-direction:column;min-width:0"><span class="cp-job">${esc(x[1])}</span><span class="cp-key" lang="fr">${esc(x[2])}</span><span class="cp-en">= ${esc(x[3])}</span></span></span>
            ${i === cur ? `<span class="cp-body">${groupBody(x, word)}</span>` : ''}</div>`).join('')}</div>
          <aside class="cp-panel" style="--c:${g[5]}"><span class="cp-job">${g[0]} ${esc(g[1])}</span><span class="cp-key" lang="fr">${esc(g[2])}</span><span>= ${esc(g[3])}</span>${groupBody(g, word)}</aside></div></div>`;
    };
    body.onclick = (ev) => {
        const s = ev.target.closest('[data-say]'); if (s) { ctx.speak(s.dataset.say); return; }
        const w = ev.target.closest('[data-w]'); if (w) { word = w.dataset.w; ctx.speak(word); draw(); return; }
        const c = ev.target.closest('[data-g]'); if (c && !ev.target.closest('.cp-body')) { const i = Number(c.dataset.g); if (i === cur && innerWidth < 1024) cur = -1; else { cur = i; ctx.speak(GROUPS[i][2]); } word = null; draw(); }
    };
    body.onkeydown = (ev) => { const c = ev.target.closest('[data-g]'); if (c && (ev.key === 'Enter' || ev.key === ' ')) { ev.preventDefault(); c.click(); } };
    draw();
}
function traps(body, ctx) {
    body.innerHTML = `<div class="cp"><p class="cp-lead">These look easy but <b>don't mean what you think</b>. Tap one to hear it.</p>
      <div class="cp-grid g3">${TRAPS.map(([fr, looks, means, ex]) => `<div class="cp-trap" data-say="${esc(ex[0])}" role="button" tabindex="0">
        <span class="fr" lang="fr">${esc(fr)}</span><s>${esc(looks)}</s><span class="ok">✓ ${esc(means)}</span><span class="ex" lang="fr">« ${esc(ex[0])} »<br><span style="font-style:normal">${esc(ex[1])}</span></span></div>`).join('')}</div></div>`;
    body.onclick = (ev) => { const s = ev.target.closest('[data-say]'); if (s) ctx.speak(s.dataset.say); };
    body.onkeydown = null;
}
function verbs(body, ctx) {
    body.innerHTML = `<div class="cp"><p class="cp-lead">After these words the verb changes: it takes the <b>subjonctif</b>. Hook: <span class="cp-hook">BAPAAD</span> + avant que.</p>
      <div class="cp-two wide"><div class="cp-list">${SUBJ.map(([l, fr, en]) => `<div class="cp-row" data-say="${esc(fr.replace(' · ', ', '))}"><span class="l">${l}</span><span class="fr" lang="fr">${esc(fr)}</span><span class="en">${esc(en)}</span></div>`).join('')}</div>
      <div class="cp-two"><div class="cp-box cp-red" data-say="Bien qu'il pleuve, je sors."><small>VERB CHANGES</small><span lang="fr">Bien qu'il <b>pleuve</b>, je sors.</span></div>
        <div class="cp-box cp-green" data-say="Même s'il pleut, je sors."><small>NORMAL VERB</small><span lang="fr">Même s'il <b>pleut</b>, je sors.</span></div>
        <p class="cp-lead">The normal verb after <b lang="fr">parce que, même si, après que, quand</b>. Same subject? Use the infinitive: <i lang="fr">je travaille pour réussir</i>.</p></div></div></div>`;
    body.onclick = (ev) => { const s = ev.target.closest('[data-say]'); if (s) ctx.speak(s.dataset.say); };
    body.onkeydown = null;
}

// The trap quiz (Practice): questions for scale-tool.js check()
function trapQuestions() {
    const means = TRAPS.map(t => t[2]);
    return TRAPS.map(([fr, , m, ex]) => ({ q: `What does « ${fr} » really mean?`, opts: [m, ...means.filter(x => x !== m).sort(() => Math.random() - .5).slice(0, 2)].sort(() => Math.random() - .5), a: m, key: fr, why: `${ex[0]} = ${ex[1]}`, say: ex[0] }))
        .sort(() => Math.random() - .5);
}
const frameHtml = () => FRAME.map((p, i) => i % 2 ? esc(p) : `<b>${esc(p)}</b>`).join('');

const EXPLORE = { cgroups: groups, ctraps: traps, cverbs: verbs };
return {
    types: Object.keys(EXPLORE),
    explore(type, body, ctx) { css(); EXPLORE[type](body, ctx); },
    trapQuestions, frameHtml, css,
    GROUPS, TRAPS, SUBJ
};
})();
