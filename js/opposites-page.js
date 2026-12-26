// opposites-page.js - step 1 of Vocab topic 16 (High-Frequency Opposites): the 31 pairs as pictures, in the same style
// as the picture pages (js/picture-page.js): a tab per chapter, then Explore, Point and Name it; a « À retenir » tab with the tips.
//   Explore  each pair side by side, a 3D picture for each word; tap one: hear it, see its example
//   Point    hear a word, tap its picture
//   Name it  one picture, pick its word from four
// Point and Name it count like the memory palace: right first time moves the pair up a box.
// Pictures: Microsoft Fluent Emoji 3D (MIT), already in media/palace and media/pictures.
(function () {
const esc = (s) => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const shuffle = (a) => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const GROUPS = [{"title": "Grand ou petit ?","sub": "Size and temperature","pairs": [{"key": "grand / petit","a": {"fr": "grand","en": "big, tall","ex": ["Paris est une grande ville.","Paris is a big city."],"img": "media/palace/office-building.webp"},"b": {"fr": "petit","en": "small, short","ex": ["Mon village est petit.","My village is small."],"img": "media/palace/house.webp"}},{"key": "long / court","a": {"fr": "long","en": "long","ex": ["Le film est très long.","The film is very long."],"img": "media/palace/pencil.webp"},"b": {"fr": "court","en": "short","ex": ["Elle a les cheveux courts.","She has short hair."],"img": "media/palace/crayon.webp"}},{"key": "large / étroit","a": {"fr": "large","en": "wide","ex": ["La rue est large.","The street is wide."],"img": "media/palace/motorway.webp"},"b": {"fr": "étroit","en": "narrow","ex": ["Le couloir est étroit.","The corridor is narrow."],"img": "media/palace/door.webp"},"note": "Large means wide, not large: « grand » is large."},{"key": "haut / bas","a": {"fr": "haut","en": "high","ex": ["Le mur est haut.","The wall is high."],"img": "media/palace/up-arrow.webp"},"b": {"fr": "bas","en": "low","ex": ["La table est basse.","The table is low."],"img": "media/palace/down-arrow.webp"}},{"key": "lourd / léger","a": {"fr": "lourd","en": "heavy","ex": ["Ma valise est lourde.","My suitcase is heavy."],"img": "media/pictures/fe-person-lifting-weights.webp"},"b": {"fr": "léger","en": "light","ex": ["Ce sac est léger.","This bag is light."],"img": "media/palace/feather.webp"}},{"key": "plein / vide","a": {"fr": "plein","en": "full","ex": ["Le verre est plein.","The glass is full."],"img": "media/pictures/fe-glass-of-milk.webp"},"b": {"fr": "vide","en": "empty","ex": ["La bouteille est vide.","The bottle is empty."],"img": "media/palace/low-battery.webp"}},{"key": "chaud / froid","a": {"fr": "chaud","en": "hot","ex": ["Le café est chaud.","The coffee is hot."],"img": "media/palace/fire.webp"},"b": {"fr": "froid","en": "cold","ex": ["L'eau est froide.","The water is cold."],"img": "media/palace/snowflake.webp"}},{"key": "chaud / frais","a": {"fr": "chaud","en": "warm","ex": ["Il fait chaud aujourd'hui.","It is warm today."],"img": "media/palace/sun.webp"},"b": {"fr": "frais","en": "cool, fresh","ex": ["Le soir, il fait frais.","In the evening it is cool."],"img": "media/palace/wind-face.webp"},"note": "Frais is cool, between chaud and froid. Also fresh: du pain frais."}]},{"title": "Bon ou mauvais ?","sub": "Good, bad, true, false","pairs": [{"key": "bon / mauvais","a": {"fr": "bon","en": "good","ex": ["Ce gâteau est bon.","This cake is good."],"img": "media/palace/thumbs-up.webp"},"b": {"fr": "mauvais","en": "bad","ex": ["Le temps est mauvais.","The weather is bad."],"img": "media/palace/thumbs-down.webp"}},{"key": "meilleur / pire","a": {"fr": "meilleur","en": "better, best","ex": ["C'est le meilleur restaurant du quartier.","It is the best restaurant in the area."],"img": "media/palace/chart-increasing.webp"},"b": {"fr": "pire","en": "worse, worst","ex": ["C'est la pire journée de la semaine.","It is the worst day of the week."],"img": "media/palace/chart-decreasing.webp"},"note": "Bon → meilleur (never « plus bon »). Mauvais → pire (or plus mauvais)."},{"key": "beau / laid","a": {"fr": "beau","en": "beautiful","ex": ["Quelle belle maison !","What a beautiful house!"],"img": "media/palace/rose.webp"},"b": {"fr": "laid","en": "ugly","ex": ["Ce bâtiment est laid.","This building is ugly."],"img": "media/palace/wastebasket.webp"}},{"key": "cher / bon marché","a": {"fr": "cher","en": "expensive","ex": ["Cet hôtel est cher.","This hotel is expensive."],"img": "media/palace/ring.webp"},"b": {"fr": "bon marché","en": "cheap","ex": ["Ces chaussures sont bon marché.","These shoes are cheap."],"img": "media/palace/label.webp"},"note": "Bon marché never changes: une robe bon marché."},{"key": "vrai / faux","a": {"fr": "vrai","en": "true","ex": ["C'est vrai !","It is true!"],"img": "media/palace/check-mark-button.webp"},"b": {"fr": "faux","en": "false, wrong","ex": ["Cette réponse est fausse.","This answer is wrong."],"img": "media/palace/cross-mark.webp"}},{"key": "intéressant / ennuyeux","a": {"fr": "intéressant","en": "interesting","ex": ["Ce livre est intéressant.","This book is interesting."],"img": "media/palace/light-bulb.webp"},"b": {"fr": "ennuyeux","en": "boring","ex": ["Le cours est ennuyeux.","The class is boring."],"img": "media/pictures/fe-yawning-face.webp"}},{"key": "propre / sale","a": {"fr": "propre","en": "clean","ex": ["La cuisine est propre.","The kitchen is clean."],"img": "media/palace/soap.webp"},"b": {"fr": "sale","en": "dirty","ex": ["Mes chaussures sont sales.","My shoes are dirty."],"img": "media/pictures/fe-pig.webp"}},{"key": "ouvert / fermé","a": {"fr": "ouvert","en": "open","ex": ["Le magasin est ouvert le dimanche.","The shop is open on Sundays."],"img": "media/palace/key.webp"},"b": {"fr": "fermé","en": "closed","ex": ["La banque est fermée.","The bank is closed."],"img": "media/palace/locked.webp"}}]},{"title": "Facile ou difficile ?","sub": "Things and people","pairs": [{"key": "facile / difficile","a": {"fr": "facile","en": "easy","ex": ["Cet exercice est facile.","This exercise is easy."],"img": "media/palace/slightly-smiling-face.webp"},"b": {"fr": "difficile","en": "difficult","ex": ["Le français est difficile ?","Is French difficult?"],"img": "media/palace/knocked-out-face.webp"}},{"key": "possible / impossible","a": {"fr": "possible","en": "possible","ex": ["C'est possible demain.","It is possible tomorrow."],"img": "media/palace/hollow-red-circle.webp"},"b": {"fr": "impossible","en": "impossible","ex": ["C'est impossible !","It is impossible!"],"img": "media/palace/prohibited.webp"}},{"key": "libre / occupé","a": {"fr": "libre","en": "free (not busy)","ex": ["Tu es libre ce soir ?","Are you free tonight?"],"img": "media/palace/chair.webp"},"b": {"fr": "occupé","en": "busy, taken","ex": ["Désolé, je suis occupé.","Sorry, I am busy."],"img": "media/palace/stop-sign.webp"},"note": "Libre is free as in not busy. Free of charge is gratuit."},{"key": "riche / pauvre","a": {"fr": "riche","en": "rich","ex": ["Il est très riche.","He is very rich."],"img": "media/palace/money-mouth-face.webp"},"b": {"fr": "pauvre","en": "poor","ex": ["C'est un pays pauvre.","It is a poor country."],"img": "media/palace/disappointed-face.webp"}},{"key": "rapide / lent","a": {"fr": "rapide","en": "fast","ex": ["Le TGV est rapide.","The TGV is fast."],"img": "media/palace/rocket.webp"},"b": {"fr": "lent","en": "slow","ex": ["Internet est lent ici.","The internet is slow here."],"img": "media/palace/turtle.webp"}},{"key": "fort / faible","a": {"fr": "fort","en": "strong","ex": ["Il est fort en maths.","He is good at maths."],"img": "media/pictures/fe-flexed-biceps.webp"},"b": {"fr": "faible","en": "weak","ex": ["Le signal est faible.","The signal is weak."],"img": "media/palace/fallen-leaf.webp"}},{"key": "calme / bruyant","a": {"fr": "calme","en": "quiet, calm","ex": ["La rue est calme.","The street is quiet."],"img": "media/palace/shushing-face.webp"},"b": {"fr": "bruyant","en": "noisy","ex": ["Ce café est bruyant.","This café is noisy."],"img": "media/palace/loudspeaker.webp"}},{"key": "jeune / vieux","a": {"fr": "jeune","en": "young","ex": ["Il est jeune.","He is young."],"img": "media/palace/child.webp"},"b": {"fr": "vieux","en": "old","ex": ["Mon grand-père est vieux.","My grandfather is old."],"img": "media/palace/old-man.webp"}}]},{"title": "Ici ou là-bas ?","sub": "Age, place, order, amount","pairs": [{"key": "neuf / vieux","a": {"fr": "neuf","en": "brand new","ex": ["Ma voiture est neuve.","My car is brand new."],"img": "media/palace/sparkles.webp"},"b": {"fr": "vieux","en": "old","ex": ["Ce vélo est vieux.","This bike is old."],"img": "media/palace/amphora.webp"},"note": "Neuf: just made, never used. Nouveau: new to me (it can be second-hand)."},{"key": "nouveau / ancien","a": {"fr": "nouveau","en": "new","ex": ["J'ai un nouveau travail.","I have a new job."],"img": "media/pictures/fe-mobile-phone.webp"},"b": {"fr": "ancien","en": "former; old","ex": ["C'est mon ancien bureau.","It is my old (former) office."],"img": "media/palace/classical-building.webp"},"note": "Before the noun, ancien means former: mon ancien patron."},{"key": "proche / loin","a": {"fr": "proche","en": "near, close","ex": ["La gare est proche.","The station is close."],"img": "media/palace/person-walking.webp"},"b": {"fr": "loin","en": "far","ex": ["L'aéroport est loin.","The airport is far."],"img": "media/palace/airplane.webp"},"note": "Près de / loin de + place: près de la gare."},{"key": "ici / là-bas","a": {"fr": "ici","en": "here","ex": ["Viens ici !","Come here!"],"img": "media/palace/round-pushpin.webp"},"b": {"fr": "là-bas","en": "over there","ex": ["Le bus est là-bas.","The bus is over there."],"img": "media/palace/backhand-index-pointing-right.webp"}},{"key": "devant / derrière","a": {"fr": "devant","en": "in front (of)","ex": ["Je t'attends devant le cinéma.","I will wait for you in front of the cinema."],"img": "media/palace/right-arrow.webp"},"b": {"fr": "derrière","en": "behind","ex": ["Le jardin est derrière la maison.","The garden is behind the house."],"img": "media/palace/left-arrow.webp"}},{"key": "premier / dernier","a": {"fr": "premier","en": "first","ex": ["C'est mon premier jour.","It is my first day."],"img": "media/pictures/fe-1st-place-medal.webp"},"b": {"fr": "dernier","en": "last","ex": ["C'est le dernier train.","It is the last train."],"img": "media/palace/chequered-flag.webp"}},{"key": "beaucoup / peu","a": {"fr": "beaucoup","en": "a lot","ex": ["J'ai beaucoup de travail.","I have a lot of work."],"img": "media/palace/money-bag.webp"},"b": {"fr": "peu","en": "little, not much","ex": ["J'ai peu de temps.","I have little time."],"img": "media/palace/coin.webp"}}]}];

const TIPS = `
<div class="op-tips">
  <div class="op-tip"><div class="op-th"><b>large</b> is a false friend</div><span>It means <i>wide</i>. For big, say <b>grand</b>: <i>une grande maison</i>.</span></div>
  <div class="op-tip"><div class="op-th"><b>chaud</b> has two opposites</div><span><b>froid</b> for hot and cold (<i>un café chaud, une bière froide</i>), <b>frais</b> for warm and cool (<i>une soirée fraîche</i>).</span></div>
  <div class="op-tip"><div class="op-th"><b>vieux</b> has two opposites</div><span><b>jeune</b> for people (<i>un vieux monsieur</i>), <b>neuf</b> for things (<i>de vieilles chaussures</i>).</span></div>
  <div class="op-tip"><div class="op-th"><b>neuf</b> or <b>nouveau</b>?</div><span><b>neuf</b> = brand new, never used. <b>nouveau</b> = new to you: <i>ma nouvelle voiture</i> can be second-hand.</span></div>
  <div class="op-tip"><div class="op-th"><b>Libre / Occupé</b> on signs</div><span>On a toilet door or a taxi: <i>Libre</i> (free), <i>Occupé</i> (taken). <i>Je suis occupé</i> = I'm busy.</span></div>
</div>
<h3 class="op-h">Feminine forms to watch</h3>
<div class="op-fem">${[['grand','grande'],['petit','petite'],['long','longue'],['bas','basse'],['frais','fraîche'],['bon','bonne'],['beau','belle','bel before a vowel'],['faux','fausse'],['ennuyeux','ennuyeuse'],['vieux','vieille','vieil before a vowel'],['nouveau','nouvelle','nouvel before a vowel'],['ancien','ancienne'],['premier','première'],['dernier','dernière'],['léger','légère'],['sale','sale','no change']]
  .map(([m, f, n]) => `<button type="button" class="op-fm" data-say="${esc(f)}"><span>${esc(m)}</span><b>${esc(f)}</b>${n ? `<small>${esc(n)}</small>` : ''}</button>`).join('')}</div>
<h3 class="op-h">Before or after the noun?</h3>
<p class="op-p">Most adjectives go <b>after</b> the noun: <i>un livre intéressant, une rue étroite</i>. A few short, common ones go <b>before</b> it. Remember <b>BAGS</b>: Beauty (<i>beau, joli</i>), Age (<i>jeune, vieux, nouveau</i>), Goodness (<i>bon, mauvais, meilleur</i>), Size (<i>grand, petit, long</i>). So: <i>une belle maison, un vieux pull, un bon film, un petit chien</i>. <i>Premier</i> and <i>dernier</i> go before too: <i>le premier jour</i>.</p>`;

const CSS = `
.op{display:grid;gap:10px}
.op [hidden]{display:none!important}
.op-row{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.op-btn{font-weight:700;font-size:var(--fs-base);border:1px solid #e2e8f0;background:#fff;color:#0f172a;border-radius:12px;padding:8px 14px;min-height:44px;cursor:pointer}
.op-btn[aria-pressed="true"]{background:#e6f2ec;border-color:#1f8a5b;color:#0b5d46}
.op-tab[aria-selected="true"]{background:#0b5d46;border-color:#0b5d46;color:#fff}
.op-btn:focus-visible,.op-side:focus-visible,.op-opt:focus-visible,.op-fm:focus-visible{outline:3px solid #1f8a5b;outline-offset:2px}
.op-en{margin-left:auto;display:flex;align-items:center;gap:8px;font-size:var(--fs-sm);color:#475569;cursor:pointer;min-height:44px}
.op-en input{width:18px;height:18px;accent-color:#0b5d46}
.op-leg{font-size:var(--fs-sm);color:#64748b;margin:0}
.op-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:10px}
@media (max-width:420px){.op-grid{grid-template-columns:1fr}}
.op-pair{display:grid;grid-template-columns:1fr auto 1fr;align-items:stretch;background:#fff;border:1px solid #e2e8f0;border-radius:16px}
.op-vs{align-self:center;color:#94a3b8;font-weight:900;font-size:var(--fs-lg)}
.op-side{display:flex;flex-direction:column;align-items:center;gap:6px;padding:14px 8px 12px;background:none;border:0;border-radius:16px;cursor:pointer;color:#0f172a;min-width:0}
.op-side:hover{background:#f8fafc}
.op-side img{width:76px;height:76px;object-fit:contain;pointer-events:none}
.op-side b{font-size:var(--fs-lg);font-weight:900;line-height:1.15;text-align:center}
.op-side span{font-size:var(--fs-sm);color:#64748b;text-align:center}
.op.no-en .op-side span{visibility:hidden}
.op-side.hl{background:#e6f2ec}.op-side.ok{background:#ecfdf5;box-shadow:inset 0 0 0 2px #059669}.op-side.no{background:#fff1f2;box-shadow:inset 0 0 0 2px #e11d48}
.op-panel{background:#fff;border:1px solid #e2e8f0;border-radius:16px;padding:12px 14px;min-height:56px;font-size:var(--fs-base);color:#1e293b}
.op-big{font-size:var(--fs-xl);font-weight:900}
.op-small{font-size:var(--fs-sm);color:#64748b}
.op-q{display:flex;align-items:center;gap:14px}.op-q img{width:96px;height:96px;object-fit:contain}
.op-opts{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:10px}
.op-opt{text-align:left;font-size:var(--fs-base);font-weight:700;border:1px solid #e2e8f0;background:#fff;border-radius:12px;padding:10px 14px;min-height:48px;cursor:pointer}
.op-opt.ok{background:#ecfdf5;border-color:#059669}.op-opt.no{background:#fff1f2;border-color:#e11d48}
.op-tips{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:10px}
.op-tip{background:#fff;border:1px solid #e2e8f0;border-radius:16px;padding:12px 14px;font-size:var(--fs-base);color:#0f172a;display:grid;gap:4px}
.op-th{font-weight:700}.op-tip span{font-size:var(--fs-sm);color:#475569;line-height:1.5}
.op-h{font-size:var(--fs-lg);font-weight:900;color:#0f172a;margin:10px 0 0}
.op-fem{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:8px}
.op-fm{display:grid;gap:2px;text-align:left;background:#fff;border:1px solid #e2e8f0;border-radius:12px;padding:10px 12px;cursor:pointer;font-size:var(--fs-base)}
.op-fm span{color:#64748b;font-size:var(--fs-sm)}.op-fm b{color:#be123c}.op-fm small{color:#64748b;font-size:var(--fs-xs)}
.op-p{background:#e6f2ec;border-radius:16px;padding:12px 14px;font-size:var(--fs-base);color:#0b3d2e;line-height:1.55;margin:0}`;
function css() { if (!document.getElementById('op-css')) { const s = document.createElement('style'); s.id = 'op-css'; s.textContent = CSS; document.head.appendChild(s); } }

function mount(root, opts) {
    css();
    const say = (t) => { try { (opts.say || window.speakFrench)(t); } catch (e) {} };
    const byKey = (k) => (opts.words || []).find(w => w.key === k);
    const grade = (pair, first) => { const w = byKey(pair.key); if (w && opts.grade) opts.grade(w, first); };
    let g = 0, mode = 'explore', en = true, q = null;
    const tabs = GROUPS.map((x, i) => `<button type="button" role="tab" class="op-btn op-tab" data-g="${i}" aria-selected="${i === 0}">${esc(x.title)}</button>`).join('')
        + `<button type="button" role="tab" class="op-btn op-tab" data-g="tips" aria-selected="false">À retenir</button>`;
    root.innerHTML = `<div class="op">
      <div class="op-row" role="tablist" aria-label="Groups of opposites">${tabs}</div>
      <div class="op-row op-modes">
        <button type="button" class="op-btn" data-m="explore" aria-pressed="true">Explore</button>
        <button type="button" class="op-btn" data-m="point" aria-pressed="false">Point</button>
        <button type="button" class="op-btn" data-m="name" aria-pressed="false">Name it</button>
        <label class="op-en"><input type="checkbox" checked> English</label>
      </div>
      <p class="op-leg"></p>
      <div class="op-body"></div>
      <div class="op-panel" aria-live="polite"></div>
    </div>`;
    const $ = (s) => root.querySelector(s), box = root.querySelector('.op');
    const sides = (p) => [p.a, p.b];
    const sideHtml = (s, id) => `<button type="button" class="op-side" data-id="${id}" aria-label="${esc(s.fr)}, ${esc(s.en)}"><img src="${esc(s.img)}" alt="" loading="lazy"><b lang="fr">${esc(s.fr)}</b><span>${esc(s.en)}</span></button>`;
    const grid = () => `<div class="op-grid">${GROUPS[g].pairs.map((p, i) => `<div class="op-pair">${sideHtml(p.a, i + 'a')}<span class="op-vs" aria-hidden="true">↔</span>${sideHtml(p.b, i + 'b')}</div>`).join('')}</div>`;
    const sideOf = (id) => { const p = GROUPS[g].pairs[parseInt(id, 10)]; return { p, s: id.endsWith('a') ? p.a : p.b }; };
    function explain(id) {
        const { p, s } = sideOf(id);
        $('.op-panel').innerHTML = `<div class="op-big" lang="fr">${esc(s.fr)} <span class="op-small">${esc(s.en)}</span></div>
          <div lang="fr">${esc(s.ex[0])}</div><div class="op-small">${esc(s.ex[1])}</div>${p.note ? `<div class="op-small" style="margin-top:6px">${esc(p.note)}</div>` : ''}`;
    }
    function newQ() {
        const all = GROUPS[g].pairs.flatMap((p, i) => [{ id: i + 'a', p, s: p.a }, { id: i + 'b', p, s: p.b }]);
        const t = all[Math.floor(Math.random() * all.length)];
        q = { ...t, tries: 0 };
        root.querySelectorAll('.op-side').forEach(b => b.classList.remove('ok', 'no', 'hl'));
        if (mode === 'point') {
            $('.op-panel').innerHTML = `<div class="op-row"><button type="button" class="op-btn" data-act="again"><svg class="nx-i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9.500v5h3.500L12 18.500v-13L7.500 9.500z" fill="currentColor"/><path d="M15.500 9a4 4 0 0 1 0 6M18 6.500a8 8 0 0 1 0 11"/></svg> Listen again</button><span class="op-small">Tap the picture for the word you hear.</span></div>`;
            say(t.s.fr);
        } else {
            const others = shuffle(all.filter(x => x.s.fr !== t.s.fr)).slice(0, 3);
            const opts4 = shuffle([t, ...others]);
            $('.op-panel').innerHTML = `<div class="op-q"><img src="${esc(t.s.img)}" alt="What is this?"><span class="op-small">Which word goes with this picture?</span></div>
              <div class="op-opts">${opts4.map(o => `<button type="button" class="op-opt" data-o="${esc(o.id)}" lang="fr">${esc(o.s.fr)}</button>`).join('')}</div>`;
        }
    }
    function show() {
        const tips = g === 'tips';
        $('.op-modes').hidden = tips; $('.op-panel').hidden = tips; $('.op-leg').hidden = tips;
        root.querySelectorAll('.op-tab').forEach(b => b.setAttribute('aria-selected', String(b.dataset.g === String(g))));
        root.querySelectorAll('[data-m]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.m === mode)));
        box.classList.toggle('no-en', !en);
        if (tips) { $('.op-body').innerHTML = TIPS; return; }
        $('.op-leg').textContent = mode === 'explore' ? `${GROUPS[g].sub}. Tap a picture to hear the word and see an example.`
            : mode === 'point' ? 'Listen, then tap the right picture.' : 'Look at the picture and pick its word.';
        $('.op-body').innerHTML = mode === 'name' ? '' : grid();
        if (mode === 'explore') $('.op-panel').innerHTML = '<span class="op-small">Tap any picture.</span>';
        else newQ();
    }
    root.addEventListener('click', (e) => {
        const t = e.target.closest('[data-g],[data-m],[data-id],[data-o],[data-act],[data-say]'); if (!t) return;
        if (t.dataset.g !== undefined) { g = t.dataset.g === 'tips' ? 'tips' : Number(t.dataset.g); show(); return; }
        if (t.dataset.m) { mode = t.dataset.m; show(); return; }
        if (t.dataset.say) { say(t.dataset.say); return; }
        if (t.dataset.act === 'again') { if (q) say(q.s.fr); return; }
        if (t.dataset.act === 'next') { newQ(); return; }
        if (t.dataset.id && mode === 'explore') {
            root.querySelectorAll('.op-side.hl').forEach(b => b.classList.remove('hl')); t.classList.add('hl');
            say(sideOf(t.dataset.id).s.fr); explain(t.dataset.id); return;
        }
        const pick = t.dataset.id || t.dataset.o;
        if (pick && q && mode !== 'explore') {
            const picked = sideOf(pick).s, ok = picked.fr === q.s.fr;
            t.classList.add(ok ? 'ok' : 'no'); q.tries += 1;
            if (!ok) { say(picked.fr); return; }
            grade(q.p, q.tries === 1);
            say(q.s.fr);
            $('.op-panel').insertAdjacentHTML('beforeend', `<div class="op-row" style="margin-top:10px"><span class="op-small" lang="fr">${esc(q.s.ex[0])}</span><button type="button" class="op-btn" data-act="next" style="margin-left:auto">Next →</button></div>`);
            q = null;
        }
    });
    root.querySelector('.op-en input').addEventListener('change', (e) => { en = e.target.checked; box.classList.toggle('no-en', !en); });
    show();
}

window.VocabTools = window.VocabTools || {};
window.VocabTools[16] = { name: 'Opposites', next: 'See the opposites', mount };
})();
