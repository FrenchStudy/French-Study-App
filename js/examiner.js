// examiner.js - an animated speaking partner for role-plays (no libraries, no images).
// const ex = new Examiner(hostElement, { character: 'camille' });
// await ex.say("Bonjour !", { mood: 'happy', wave: true });   ex.listen(); ex.think(); ex.idle();
// ex.react('nod' | 'hmm'); ex.setMood('surprised'); ex.setCharacter('karim'); ex.setScene('hotel');
(function () {
    'use strict';

    // ---------- the cast ----------
    const CHARACTERS = {
        camille: { name: 'Camille', role: 'Your neighbour', reg: 'vous', gender: 'f', pitch: 1, scene: 'hallway',
            skin: '#f6caa7', shade: '#e8b18a', hair: '#5b3a2c', hairDark: '#3f271e', brow: '#4a2e23', hairStyle: 'bob',
            top: 'blazer', topColor: '#2b3474', topLight: '#3b46a0', inner: 'stripes', earrings: '#f5c542' },
        lea: { name: 'Léa', role: 'Your friend', reg: 'tu', gender: 'f', pitch: 1.12, rate: 1, scene: 'cafe',
            skin: '#fbd5b8', shade: '#efbd99', hair: '#c88a3c', hairDark: '#a56d27', brow: '#8a5a24', hairStyle: 'ponytail',
            top: 'hoodie', topColor: '#ef8a5b', topLight: '#f6a37c', freckles: true },
        karim: { name: 'Karim', role: 'Hotel receptionist', reg: 'vous', gender: 'm', pitch: 1, scene: 'hotel',
            skin: '#c98e64', shade: '#b07650', hair: '#1f1a17', hairDark: '#151110', brow: '#1f1a17', hairStyle: 'short',
            beard: true, top: 'uniform', topColor: '#7a1f2b', topLight: '#94303d' },
        bernard: { name: 'M. Bernard', role: 'Landlord', reg: 'vous', gender: 'm', pitch: 0.92, rate: 0.92, scene: 'office',
            skin: '#f2c4a2', shade: '#e0aa86', hair: '#c9c9c9', hairDark: '#a9a9a9', brow: '#9a9a9a', hairStyle: 'bald',
            mustache: true, glasses: '#334155', wrinkles: true, top: 'cardigan', topColor: '#8b5e3c', topLight: '#a3714b' },
        sophie: { name: 'Sophie', role: 'Course advisor', reg: 'vous', gender: 'f', pitch: 1.04, scene: 'classroom',
            skin: '#8d5a3b', shade: '#774a2f', hair: '#2a1a14', hairDark: '#1b100c', brow: '#1b100c', hairStyle: 'curly',
            glasses: '#7c2d12', top: 'blouse', topColor: '#0f766e', topLight: '#14937f', necklace: '#fbbf24' }
    };

    // ---------- mouth shapes (o open, w wide, r round, t teeth, p pressed) ----------
    const VIS = {
        rest: { o: 0, w: .5, r: 0, t: 0, p: 0 }, A: { o: .85, w: .55, r: .1, t: .55, p: 0 }, E: { o: .42, w: .95, r: 0, t: .85, p: 0 },
        I: { o: .28, w: 1, r: 0, t: .9, p: 0 }, O: { o: .62, w: .15, r: 1, t: 0, p: 0 }, U: { o: .3, w: 0, r: 1, t: 0, p: 0 },
        M: { o: 0, w: .42, r: 0, t: 0, p: 1 }, F: { o: .17, w: .5, r: 0, t: 1, p: 0 }, C: { o: .24, w: .6, r: 0, t: .5, p: 0 },
        L: { o: .36, w: .5, r: .15, t: .6, p: 0 }
    };
    // ---------- moods (bh brow height, bt brow tilt, ba right-brow extra, sq squint, s smile, bl blush, ob open, rb round, tb teeth) ----------
    const MOODS = {
        neutral: { bh: 0, bt: 0, ba: 0, sq: 0, s: .3, bl: .45, ob: 0, rb: 0, tb: 0 },
        happy: { bh: 2, bt: 0, ba: 0, sq: .28, s: 1, bl: .75, ob: 0, rb: 0, tb: 0 },
        surprised: { bh: 7, bt: 0, ba: 0, sq: -.14, s: .1, bl: .45, ob: .3, rb: .8, tb: 0 },
        sorry: { bh: 2, bt: 1, ba: 0, sq: .06, s: -.4, bl: .35, ob: 0, rb: 0, tb: 0 },
        laugh: { bh: 3, bt: 0, ba: 0, sq: .6, s: 1, bl: .95, ob: .4, rb: 0, tb: .9 },
        thinking: { bh: 1, bt: -.2, ba: 4, sq: .12, s: -.05, bl: .4, ob: 0, rb: 0, tb: 0 },
        listening: { bh: 2.5, bt: 0, ba: 0, sq: .06, s: .5, bl: .5, ob: 0, rb: 0, tb: 0 },
        hmm: { bh: 4, bt: .5, ba: 0, sq: 0, s: .35, bl: .5, ob: 0, rb: 0, tb: 0 }
    };

    const lerp = (a, b, k) => a + (b - a) * k;
    const f1 = (n) => Math.round(n * 10) / 10;

    function viseme(text, i) {
        const c = (text[i] || ' ').toLowerCase(), n = (text[i + 1] || ' ').toLowerCase(), p = (text[i - 1] || ' ').toLowerCase();
        if ((c === 'o' && n === 'u') || (p === 'o' && c === 'u')) return 'U';
        if ('aàâ'.includes(c)) return (c === 'a' && n === 'u') ? 'O' : 'A';
        if (p === 'a' && c === 'u') return 'O';
        if ('éèêë'.includes(c)) return 'E';
        if (c === 'e') return /[\s,.!?;:'’-]/.test(n) ? 'C' : 'E';
        if ('iîïy'.includes(c)) return 'I';
        if ('oôœ'.includes(c)) return 'O';
        if ('uùû'.includes(c)) return 'U';
        if ('mbp'.includes(c)) return 'M';
        if ('fv'.includes(c)) return 'F';
        if ('lndt'.includes(c)) return 'L';
        if (/[a-zç]/.test(c)) return 'C';
        return 'rest';
    }
    // When each letter is "said", in ms from the start
    function schedule(text, msPerChar) {
        const times = [];
        let t = 0;
        for (let i = 0; i < text.length; i++) {
            times.push(t);
            const c = text[i], n = text[i + 1] || ' ';
            if (/[.!?…]/.test(c)) t += 420;
            else if (/[,;:]/.test(c)) t += 240;
            else if (/\s/.test(c)) t += 35;
            else if (/['’-]/.test(c)) t += 10;
            else if (/[stxdep]/i.test(c) && /[\s,.!?;:]/.test(n)) t += msPerChar * 0.45;   // silent end letters
            else t += msPerChar;
        }
        times.push(t);
        return times;
    }

    // ---------- drawing the character (300 x 300 space) ----------
    function hairBack(c) {
        const g = `url(#ex-hair-${c.id})`;
        switch (c.hairStyle) {
            case 'bob': return `<path d="M84 118 C78 62 112 38 150 38 C190 38 224 62 216 120 C220 166 212 200 224 220 C204 230 184 226 172 214 L128 214 C116 226 96 230 76 220 C88 200 80 166 84 118 Z" fill="${g}"/>`;
            case 'ponytail': return `<path d="M196 82 C236 86 246 136 232 184 C228 196 218 200 214 190 C220 160 214 124 194 104 Z" fill="${g}"/>
                <path d="M90 120 C86 66 116 44 150 44 C186 44 214 66 210 120 L206 142 L94 142 Z" fill="${g}"/>
                <circle cx="200" cy="90" r="6" fill="#ec4899"/>`;
            case 'curly': {
                let s = '';
                const pts = [[78,120,26],[84,160,24],[92,196,22],[222,120,26],[216,160,24],[208,196,22],[150,40,30],[112,50,28],[188,50,28],[90,84,26],[210,84,26],[120,206,18],[180,206,18],[74,140,22],[226,140,22],[100,214,16],[200,214,16],[132,40,24],[168,40,24]];
                for (const [x, y, r] of pts) s += `<circle cx="${x}" cy="${y}" r="${r}" fill="${g}"/>`;
                return s;
            }
            case 'short': return `<path d="M94 116 C90 64 120 44 150 44 C182 44 212 64 206 116 L200 104 L100 104 Z" fill="${g}"/>`;
            default: return '';
        }
    }
    function hairFront(c) {
        const g = `url(#ex-hair-${c.id})`, hl = 'rgba(255,255,255,.18)';
        switch (c.hairStyle) {
            case 'bob': return `<path d="M97 116 C95 72 124 52 158 54 C188 57 208 80 204 116 C198 98 188 86 172 79 C156 96 126 104 97 116 Z" fill="${g}"/>
                <path d="M150 62 C138 78 118 92 106 101" fill="none" stroke="${hl}" stroke-width="3" stroke-linecap="round"/>`;
            case 'ponytail': return `<path d="M98 112 C98 70 126 54 156 56 C186 58 206 80 202 112 C190 92 170 80 150 79 C132 86 114 98 98 112 Z" fill="${g}"/>
                <path d="M160 62 C176 66 190 76 196 90" fill="none" stroke="${hl}" stroke-width="3" stroke-linecap="round"/>`;
            case 'curly': {
                let s = '';
                const pts = [[104,88,16],[122,72,17],[142,64,17],[162,64,17],[182,72,17],[198,88,16],[96,108,12],[204,108,12]];
                for (const [x, y, r] of pts) s += `<circle cx="${x}" cy="${y}" r="${r}" fill="${g}"/>`;
                return s + `<path d="M118 66 C128 60 138 58 146 58" fill="none" stroke="${hl}" stroke-width="3" stroke-linecap="round"/>`;
            }
            case 'short': return `<path d="M97 112 C93 70 122 50 152 50 C184 50 210 70 203 112 C200 96 194 88 186 82 C168 90 130 88 112 84 C104 92 99 100 97 112 Z" fill="${g}"/>
                <path d="M97 112 L101 140 L105 140 L104 112 Z M203 112 L199 140 L195 140 L196 112 Z" fill="${c.hair}"/>
                <path d="M130 60 C150 54 170 56 186 66" fill="none" stroke="${hl}" stroke-width="3" stroke-linecap="round"/>`;
            case 'bald': return `<path d="M98 132 C92 104 100 84 114 74 C108 92 106 110 109 132 Z" fill="${c.hair}"/>
                <path d="M202 132 C208 104 200 84 186 74 C192 92 194 110 191 132 Z" fill="${c.hair}"/>
                <path d="M122 70 C138 62 162 62 178 70" fill="none" stroke="${c.hair}" stroke-width="3" stroke-linecap="round" opacity=".8"/>`;
            default: return '';
        }
    }
    function clothes(c) {
        const base = `<path d="M34 306 C38 258 78 236 122 230 L178 230 C222 236 262 258 266 306 Z" fill="${c.topColor}"/>`;
        switch (c.top) {
            case 'blazer': return base + `<path d="M124 230 L150 272 L176 230 Z" fill="#fff"/>
                <g clip-path="url(#ex-vneck)" stroke="${c.topColor}" stroke-width="4"><path d="M110 240 H190"/><path d="M110 251 H190"/><path d="M110 262 H190"/></g>
                <path d="M122 230 L150 276 L138 306 L104 306 L100 250 Z" fill="${c.topLight}"/>
                <path d="M178 230 L150 276 L162 306 L196 306 L200 250 Z" fill="${c.topLight}"/>
                <rect x="198" y="262" width="32" height="13" rx="3" fill="#fbbf24"/>`;
            case 'hoodie': return `<path d="M100 240 C104 214 196 214 200 240 C190 232 110 232 100 240 Z" fill="${c.topLight}"/>` + base +
                `<path d="M124 230 Q150 250 176 230" fill="${c.skin}"/><path d="M124 230 Q150 252 176 230" fill="none" stroke="${c.topLight}" stroke-width="6"/>
                <path d="M138 246 L136 280 M162 246 L164 280" stroke="#fff" stroke-width="3" stroke-linecap="round"/>
                <circle cx="136" cy="282" r="3" fill="#fff"/><circle cx="164" cy="282" r="3" fill="#fff"/>`;
            case 'uniform': return base + `<path d="M126 230 L150 268 L174 230 Z" fill="#fff"/>
                <path d="M138 240 L150 246 L138 252 Z M162 240 L150 246 L162 252 Z" fill="#111827"/><circle cx="150" cy="246" r="2.6" fill="#111827"/>
                <path d="M124 230 L150 274 L140 306 L104 306 L100 250 Z" fill="${c.topLight}"/>
                <path d="M176 230 L150 274 L160 306 L196 306 L200 250 Z" fill="${c.topLight}"/>
                <rect x="196" y="258" width="38" height="14" rx="3" fill="#fbbf24"/><rect x="201" y="263" width="28" height="3" rx="1.5" fill="#92400e"/>`;
            case 'cardigan': return base + `<path d="M126 230 L150 290 L174 230 Z" fill="#dbeafe"/>
                <path d="M126 230 L140 244 L150 236 L160 244 L174 230 Z" fill="#bfdbfe"/>
                <path d="M126 230 L150 292" stroke="${c.topLight}" stroke-width="6"/><path d="M174 230 L150 292" stroke="${c.topLight}" stroke-width="6"/>
                <circle cx="150" cy="298" r="3.5" fill="#f3e8d8"/>`;
            case 'blouse': return base + `<path d="M120 230 Q150 258 180 230" fill="${c.skin}"/>
                <path d="M126 238 Q150 262 174 238" fill="none" stroke="${c.necklace || '#fbbf24'}" stroke-width="2.5"/>
                <circle cx="150" cy="251" r="4" fill="${c.necklace || '#fbbf24'}"/>`;
            default: return base;
        }
    }
    function eye(c, x, side) {
        const lash = c.gender === 'f' ? `<path d="M${x - 10 * side} ${122.5} L${x - 14 * side} ${119.5}" stroke="#2a1c18" stroke-width="2.2" stroke-linecap="round"/>` : '';
        return `<g class="ex-eye" data-cx="${x}">
            <ellipse cx="${x}" cy="129" rx="7.5" ry="9.5" fill="#2a1c18"/>
            <g class="ex-pupil"><circle cx="${x + 2.5}" cy="125.5" r="2.6" fill="#fff"/><circle cx="${x - 2}" cy="133" r="1.2" fill="#fff" opacity=".7"/></g>
            <path d="M${x - 10} 122 Q${x - 1} 116 ${x + 10} 121" fill="none" stroke="#2a1c18" stroke-width="2.4" stroke-linecap="round" transform="${side < 0 ? `scale(-1 1) translate(${-2 * x} 0)` : ''}"/>
            ${lash}</g>`;
    }
    function hand(c) {
        return `<g id="ex-hand" transform="translate(250 360)">
            <rect x="-17" y="4" width="34" height="150" rx="12" fill="${c.topColor}"/>
            <rect x="-18" y="2" width="36" height="12" rx="6" fill="${c.topLight}"/>
            <path d="M-13 4 C-15 -14 -14 -26 -12 -31 L12 -31 C14 -26 15 -14 13 4 Z" fill="${c.skin}"/>
            <rect x="-12.5" y="-46" width="6.4" height="20" rx="3.2" fill="${c.skin}"/>
            <rect x="-5.6" y="-51" width="6.4" height="24" rx="3.2" fill="${c.skin}"/>
            <rect x="1.3" y="-49" width="6.4" height="22" rx="3.2" fill="${c.skin}"/>
            <rect x="8" y="-42" width="6" height="17" rx="3" fill="${c.skin}"/>
            <rect x="-24" y="-22" width="7" height="18" rx="3.5" fill="${c.skin}" transform="rotate(-38 -14 -10)"/>
            <path d="M-8 -6 Q0 -2 8 -6" fill="none" stroke="${c.shade}" stroke-width="1.6" stroke-linecap="round"/>
        </g>`;
    }
    function characterSvg(c) {
        const id = c.id;
        const extras = [];
        if (c.freckles) for (const [x, y] of [[114,146],[120,150],[110,152],[186,146],[180,150],[190,152]]) extras.push(`<circle cx="${x}" cy="${y}" r="1.3" fill="#c97b52" opacity=".7"/>`);
        if (c.wrinkles) extras.push(`<path d="M128 84 Q150 80 172 84 M132 92 Q150 89 168 92" fill="none" stroke="${c.shade}" stroke-width="1.8" stroke-linecap="round"/>
            <path d="M113 132 l-5 2 M113 127 l-5 -1 M187 132 l5 2 M187 127 l5 -1" stroke="${c.shade}" stroke-width="1.5" stroke-linecap="round"/>`);
        const beard = c.beard ? `<path d="M101 136 C104 178 128 196 150 196 C172 196 196 178 199 136 C194 152 186 160 178 164 C168 156 132 156 122 164 C114 160 106 152 101 136 Z" fill="${c.hair}" opacity=".92"/>` : '';
        const mustache = c.mustache ? `<path d="M134 160 Q142 154 150 158 Q158 154 166 160 Q158 165 150 162 Q142 165 134 160 Z" fill="${c.hair}"/>`
            : c.beard ? `<path d="M135 160 Q150 154 165 160 Q150 163 135 160 Z" fill="${c.hair}"/>` : '';
        const glasses = c.glasses ? `<g fill="none" stroke="${c.glasses}" stroke-width="2.6"><rect x="113" y="117" width="30" height="24" rx="9"/><rect x="157" y="117" width="30" height="24" rx="9"/><path d="M143 126 Q150 122 157 126 M113 125 L99 122 M187 125 L201 122"/></g>
            <rect x="113" y="117" width="30" height="24" rx="9" fill="#fff" opacity=".12"/><rect x="157" y="117" width="30" height="24" rx="9" fill="#fff" opacity=".12"/>` : '';
        const ear = (x) => `<ellipse cx="${x}" cy="130" rx="9" ry="13" fill="${c.shade}"/>`;
        const rings = c.earrings ? `<circle cx="97" cy="147" r="3.6" fill="${c.earrings}"/><circle cx="203" cy="147" r="3.6" fill="${c.earrings}"/>` : '';
        return `<defs>
                <linearGradient id="ex-hair-${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${c.hair}"/><stop offset="1" stop-color="${c.hairDark}"/></linearGradient>
                <clipPath id="ex-vneck"><path d="M124 230 L150 272 L176 230 Z"/></clipPath>
                <clipPath id="ex-mclip"><path id="ex-mclip-path" d=""/></clipPath>
            </defs>
            <g id="ex-body">
                <path d="M133 168 L167 168 L169 240 L131 240 Z" fill="${c.shade}"/>
                <path d="M133 186 Q150 200 167 186 L167 198 Q150 210 133 198 Z" fill="#000" opacity=".08"/>
                ${clothes(c)}
            </g>
            <g id="ex-head">
                ${hairBack(c)}
                ${ear(97)}${ear(203)}${rings}
                <path d="M97 116 C97 78 121 60 150 60 C179 60 203 78 203 116 C203 158 181 190 150 190 C119 190 97 158 97 116 Z" fill="${c.skin}"/>
                <path d="M110 168 C122 186 136 190 150 190 C164 190 178 186 190 168 C180 184 166 192 150 192 C134 192 120 184 110 168 Z" fill="${c.shade}" opacity=".5"/>
                <ellipse id="ex-cheekL" cx="119" cy="153" rx="11" ry="6.5" fill="#f19d8f" opacity=".45"/>
                <ellipse id="ex-cheekR" cx="181" cy="153" rx="11" ry="6.5" fill="#f19d8f" opacity=".45"/>
                ${extras.join('')}
                ${beard}
                <path id="ex-browL" d="" fill="none" stroke="${c.brow}" stroke-width="${c.gender === 'm' ? 5.5 : 4.5}" stroke-linecap="round"/>
                <path id="ex-browR" d="" fill="none" stroke="${c.brow}" stroke-width="${c.gender === 'm' ? 5.5 : 4.5}" stroke-linecap="round"/>
                ${eye(c, 128, 1)}${eye(c, 172, -1)}
                <g id="ex-happy" opacity="0" fill="none" stroke="#2a1c18" stroke-width="3.4" stroke-linecap="round"><path d="M119 132 Q128 120 137 132"/><path d="M163 132 Q172 120 181 132"/></g>
                ${glasses}
                <path d="M150 137 Q146 150 152.5 152" fill="none" stroke="${c.shade}" stroke-width="2.8" stroke-linecap="round"/>
                <g id="ex-mouth">
                    <path id="ex-mfill" d="" fill="#6b1a25"/>
                    <g clip-path="url(#ex-mclip)">
                        <rect id="ex-teeth" x="120" y="150" width="60" height="0" fill="#fff"/>
                        <ellipse id="ex-tongue" cx="150" cy="180" rx="7" ry="0" fill="#e0707a"/>
                    </g>
                    <path id="ex-mline" d="" fill="none" stroke="#b0434b" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
                </g>
                ${mustache}
                ${hairFront(c)}
                <g id="ex-dots" opacity="0" fill="#f59e0b"><circle cx="214" cy="76" r="5"/><circle cx="230" cy="64" r="5"/><circle cx="246" cy="52" r="5"/></g>
            </g>
            ${hand(c)}`;
    }

    // ---------- backgrounds (400 x 320) ----------
    const chalk = "font-family:'Caveat','Comic Sans MS',cursive";
    const SCENES = {
        hallway: { label: "Hallway of the building", back: `<rect width="400" height="320" fill="#efe2cf"/><rect y="250" width="400" height="70" fill="#d9c3a5"/><rect y="246" width="400" height="6" fill="#c4a582"/>
            <rect x="18" y="64" width="74" height="188" rx="4" fill="#8a5a3b"/><rect x="28" y="76" width="54" height="70" rx="3" fill="#7a4d31"/><rect x="28" y="158" width="54" height="80" rx="3" fill="#7a4d31"/>
            <circle cx="80" cy="160" r="4" fill="#fbbf24"/><rect x="42" y="50" width="26" height="12" rx="2" fill="#fff"/><text x="55" y="60" font-size="10" text-anchor="middle" fill="#334155" font-weight="700">12</text>
            <rect x="312" y="66" width="66" height="54" rx="3" fill="#fff" stroke="#8b5a3c" stroke-width="5"/><rect x="318" y="72" width="54" height="42" fill="#bae6fd"/><path d="M318 114 L334 94 L346 106 L356 98 L372 114 Z" fill="#4ca56a"/><circle cx="362" cy="82" r="5" fill="#fde047"/>
            <rect x="318" y="208" width="44" height="40" rx="5" fill="#c2683f"/><ellipse cx="330" cy="196" rx="10" ry="22" fill="#3f8f5a" transform="rotate(-20 330 196)"/><ellipse cx="350" cy="192" rx="10" ry="26" fill="#4ca56a" transform="rotate(18 350 192)"/><ellipse cx="340" cy="184" rx="9" ry="26" fill="#2f7a4a"/>` },
        cafe: { label: 'Café', back: `<rect width="400" height="320" fill="#f6dcc3"/>
            <rect x="270" y="56" width="116" height="150" rx="6" fill="#fff"/><rect x="278" y="64" width="100" height="134" fill="#bfe3f5"/>
            <rect x="286" y="120" width="26" height="78" fill="#94a3b8"/><rect x="316" y="100" width="30" height="98" fill="#cbd5e1"/><rect x="350" y="130" width="22" height="68" fill="#a5b4c7"/>
            <path d="M266 40 H390 V58 H266 Z" fill="#ef4444"/><path d="M276 40 H286 V58 H276 Z M296 40 H306 V58 H296 Z M316 40 H326 V58 H316 Z M336 40 H346 V58 H336 Z M356 40 H366 V58 H356 Z M376 40 H386 V58 H376 Z" fill="#fff"/>
            <rect x="16" y="54" width="92" height="116" rx="6" fill="#2f3b35" stroke="#8b5a3c" stroke-width="5"/>
            <text x="62" y="82" font-size="20" text-anchor="middle" fill="#fff" style="${chalk}">Menu</text>
            <text x="26" y="108" font-size="14" fill="#f8fafc" style="${chalk}">café 2 €</text><text x="26" y="128" font-size="14" fill="#f8fafc" style="${chalk}">croissant 1,50 €</text><text x="26" y="148" font-size="14" fill="#f8fafc" style="${chalk}">crêpe 4 €</text>
            <path d="M140 0 V22" stroke="#57534e" stroke-width="2"/><path d="M126 22 H154 L148 34 H132 Z" fill="#1f2937"/><circle cx="140" cy="40" r="12" fill="#fde68a" opacity=".55"/>`,
            front: `<rect x="0" y="292" width="400" height="28" fill="#8b5a3c"/><rect x="0" y="288" width="400" height="8" fill="#a36d48"/>
            <ellipse cx="66" cy="290" rx="24" ry="5" fill="#fff"/><path d="M50 266 H82 L78 288 H54 Z" fill="#fff"/><path d="M82 272 C92 272 92 284 80 284" fill="none" stroke="#fff" stroke-width="4"/>
            <path d="M60 258 C56 252 64 248 60 242 M70 258 C66 252 74 248 70 242" fill="none" stroke="#a8a29e" stroke-width="2" stroke-linecap="round" opacity=".7"/>` },
        hotel: { label: 'Hotel reception', back: `<rect width="400" height="320" fill="#e7e0d6"/><rect y="0" width="400" height="10" fill="#c7b8a3"/>
            <rect x="18" y="56" width="86" height="96" rx="5" fill="#7c4a2d"/>
            ${[0,1,2].map(r => [0,1,2].map(k => `<circle cx="${36 + k * 25}" cy="${76 + r * 28}" r="2.5" fill="#d6b48a"/><path d="M${36 + k * 25} ${79 + r * 28} v6" stroke="#fbbf24" stroke-width="3" stroke-linecap="round"/><circle cx="${36 + k * 25}" cy="${88 + r * 28}" r="3" fill="#fbbf24"/>`).join('')).join('')}
            <rect x="274" y="44" width="110" height="30" rx="5" fill="#1e293b"/><text x="329" y="64" font-size="14" text-anchor="middle" fill="#fbbf24" font-weight="700" letter-spacing="1">Réception</text>
            <circle cx="350" cy="124" r="22" fill="#fff" stroke="#7c4a2d" stroke-width="4"/><path d="M350 124 V110 M350 124 L360 130" stroke="#1e293b" stroke-width="3" stroke-linecap="round"/>`,
            front: `<rect x="0" y="282" width="400" height="38" fill="#6b3f26"/><rect x="0" y="276" width="400" height="10" rx="3" fill="#8b5a3c"/>
            <path d="M318 276 C318 260 342 260 342 276 Z" fill="#fbbf24"/><rect x="314" y="274" width="32" height="4" rx="2" fill="#d97706"/><circle cx="330" cy="257" r="3" fill="#d97706"/>` },
        office: { label: 'Office', back: `<rect width="400" height="320" fill="#e6ebf0"/>
            <rect x="14" y="40" width="104" height="140" rx="4" fill="#fff"/><rect x="20" y="46" width="92" height="128" fill="#cfe8ff"/>
            ${[0,1,2,3,4,5,6,7].map(i => `<rect x="20" y="${52 + i * 15}" width="92" height="5" fill="#f8fafc" opacity=".85"/>`).join('')}
            <rect x="284" y="96" width="104" height="6" fill="#8b5a3c"/>
            <rect x="290" y="62" width="10" height="34" fill="#ef4444"/><rect x="302" y="56" width="12" height="40" fill="#3b82f6"/><rect x="316" y="66" width="9" height="30" fill="#f59e0b"/><rect x="327" y="60" width="11" height="36" fill="#10b981"/>
            <rect x="300" y="128" width="56" height="44" rx="3" fill="#fff" stroke="#8b5a3c" stroke-width="4"/><path d="M310 160 L322 146 L332 156 L340 150 L348 160 Z" fill="#93c5fd"/>
            <rect x="330" y="210" width="40" height="40" rx="5" fill="#64748b"/><ellipse cx="340" cy="196" rx="9" ry="22" fill="#3f8f5a" transform="rotate(-18 340 196)"/><ellipse cx="360" cy="194" rx="9" ry="24" fill="#4ca56a" transform="rotate(16 360 194)"/>` },
        classroom: { label: 'Language school', back: `<rect width="400" height="320" fill="#f3efe6"/>
            <rect x="10" y="34" width="380" height="164" rx="6" fill="#8b5a3c"/><rect x="18" y="42" width="364" height="148" rx="3" fill="#24443a"/>
            <text x="34" y="84" font-size="28" fill="#f8fafc" style="${chalk}">Bonjour !</text>
            <text x="300" y="80" font-size="20" fill="#f8fafc" style="${chalk}">le / la / les</text>
            <text x="300" y="108" font-size="20" fill="#fde68a" style="${chalk}">je suis</text><text x="300" y="134" font-size="20" fill="#fde68a" style="${chalk}">tu es</text>
            <path d="M34 98 Q80 92 120 98" stroke="#fde68a" stroke-width="2" fill="none"/>
            <rect x="150" y="196" width="100" height="6" rx="2" fill="#a8a29e"/>` }
    };

    // ---------- voices ----------
    const FEMALE = /denise|eloise|vivienne|ariane|am[ée]lie|audrey|aur[ée]lie|marie|julie|hortense|c[ée]line|brigitte|coralie|jacqueline|yvette|charline|sylvie|virginie|google/i;
    const MALE = /henri|r[ée]my|thomas|paul|nicolas|daniel|j[ée]r[ôo]me|antoine|alain|claude|jean|maurice|fabrice|g[ée]rard|louis|mathieu|yves|guillaume|alexandre/i;
    function voiceScore(v) {
        let s = 0;
        if (/natural|online|neural|premium|enhanced|plus/i.test(v.name)) s += 3;
        if (/google/i.test(v.name)) s += 2;
        if (/fr[-_]FR/i.test(v.lang)) s += 1;
        return s;
    }
    function frenchVoices() {
        if (!('speechSynthesis' in window)) return [];
        return speechSynthesis.getVoices().filter(v => /^fr/i.test(v.lang) && !/compact/i.test(v.name));
    }
    function pickVoice(gender, wanted) {
        const vs = frenchVoices();
        if (wanted) { const v = vs.find(v => v.name === wanted); if (v) return { voice: v, match: true }; }
        const fits = vs.filter(v => gender === 'm' ? MALE.test(v.name) : (FEMALE.test(v.name) && !MALE.test(v.name)));
        const pool = fits.length ? fits : vs;
        pool.sort((a, b) => voiceScore(b) - voiceScore(a));
        return { voice: pool[0] || null, match: !!fits.length };
    }

    // ---------- the Examiner ----------
    class Examiner {
        constructor(host, opts = {}) {
            this.host = host;
            this.opts = opts;
            this.state = 'idle';
            this.mood = 'neutral';
            this.cur = { o: 0, w: .5, r: 0, t: 0, p: 0, bh: 0, bt: 0, ba: 0, sq: 0, s: .3, bl: .45, gx: 0, gy: 0, hx: 250, hy: 360, ha: 0, ang: 0, dy: 0 };
            this.gaze = { x: 0, y: 0, next: 0 };
            this.blink = { until: 0, next: performance.now() + 2000 };
            this.handMode = 'none';
            this.handUntil = 0;
            this.reacts = [];
            this.speech = null;
            this.voiceName = {};
            this.onstate = opts.onstate || null;
            host.innerHTML = `<svg viewBox="0 0 400 320" role="img" aria-label="Your speaking partner" style="display:block;width:100%;height:100%">
                <defs><clipPath id="ex-frame"><rect width="400" height="320" rx="26"/></clipPath></defs>
                <g clip-path="url(#ex-frame)"><g id="ex-scene"></g><g id="ex-char" transform="translate(50 18)"></g><g id="ex-front"></g></g></svg>`;
            this.svg = host.querySelector('svg');
            this.setCharacter(opts.character || 'camille', opts.scene);
            this._frame = this._frame.bind(this);
            this._raf = requestAnimationFrame(this._frame);
        }
        static get characters() { return CHARACTERS; }
        static get scenes() { return SCENES; }
        static portrait(id) {   // a small static face for buttons
            const c = Object.assign({ id: 'p' + id }, CHARACTERS[id]);
            return `<svg viewBox="70 30 160 160" aria-hidden="true"><circle cx="150" cy="110" r="80" fill="#eef2ff"/>${characterSvg(c).replace(/id="ex-(?!hair|vneck)[^"]*"/g, '').replace(/ex-mclip/g, 'none')}
                <path d="M138 166 Q150 176 162 166" fill="none" stroke="#b0434b" stroke-width="3.2" stroke-linecap="round"/></svg>`;
        }
        $(id) { return this.svg.getElementById ? this.svg.getElementById(id) : this.svg.querySelector('#' + id); }
        setCharacter(id, scene) {
            const c = Object.assign({ id }, CHARACTERS[id] || CHARACTERS.camille);
            this.c = c;
            this.svg.querySelector('#ex-char').innerHTML = characterSvg(c);
            this.setScene(scene || c.scene);
            this.els = {
                head: this.$('ex-head'), body: this.$('ex-body'), browL: this.$('ex-browL'), browR: this.$('ex-browR'),
                eyes: [...this.svg.querySelectorAll('.ex-eye')], pupils: [...this.svg.querySelectorAll('.ex-pupil')],
                mfill: this.$('ex-mfill'), mline: this.$('ex-mline'), mclip: this.$('ex-mclip-path'), teeth: this.$('ex-teeth'),
                tongue: this.$('ex-tongue'), cheeks: [this.$('ex-cheekL'), this.$('ex-cheekR')], dots: this.$('ex-dots'), hand: this.$('ex-hand'), happy: this.$('ex-happy')
            };
        }
        setScene(name) {
            const s = SCENES[name] || SCENES.hallway;
            this.sceneName = name;
            this.svg.querySelector('#ex-scene').innerHTML = s.back + '<rect width="400" height="320" fill="#fff" opacity=".12"/>';
            this.svg.querySelector('#ex-front').innerHTML = s.front || '';
        }
        _setState(s) { this.state = s; if (this.onstate) this.onstate(s); }
        setMood(m) { this.mood = MOODS[m] ? m : 'neutral'; }
        wave(ms = 1800) { this.handMode = 'wave'; this.handUntil = performance.now() + ms; }
        gesture(ms = 2200) { this.handMode = 'gesture'; this.handUntil = performance.now() + ms; }
        react(kind) {
            const now = performance.now();
            if (kind === 'nod') this.reacts.push({ kind, t0: now, dur: 700 });
            if (kind === 'hmm') { this.reacts.push({ kind, t0: now, dur: 1600 }); }
        }
        listen() { this.stop(); this.mood = 'listening'; this._setState('listening'); }
        think() { this.stop(); this.mood = 'thinking'; this._setState('thinking'); }
        idle() { this.stop(); this.mood = 'neutral'; this._setState('idle'); }
        stop() {
            if (this.speech && this.speech.resolve) this.speech.resolve();
            this.speech = null;
            if ('speechSynthesis' in window) speechSynthesis.cancel();
        }
        setVoice(name) { this.voiceName[this.c.id] = name || ''; }
        voiceInfo() { const p = pickVoice(this.c.gender, this.voiceName[this.c.id]); return { name: p.voice ? p.voice.name : '', match: p.match }; }
        say(text, o = {}) {
            this.stop();
            this.mood = o.mood && MOODS[o.mood] ? o.mood : 'neutral';
            if (o.wave) this.wave(1900); else if (o.gesture) this.gesture(2400);
            this._setState('speaking');
            const rate = (o.rate || this.c.rate || 1) * 0.95;
            const sp = { text, times: schedule(text, 66 / rate), t0: performance.now() + 150, offset: 0, boundary: false, ended: false };
            sp.total = sp.times[sp.times.length - 1];
            this.speech = sp;
            return new Promise((resolve) => {
                const finish = () => { if (sp.done) return; sp.done = true; if (this.speech === sp) { this.speech = null; this.mood = o.after || 'neutral'; this._setState('idle'); } resolve(); };
                sp.resolve = finish;
                if (!('speechSynthesis' in window) || o.silent) { setTimeout(finish, sp.total + 200); return; }
                const u = new SpeechSynthesisUtterance(text);
                u.lang = 'fr-FR'; u.rate = rate;
                const pick = pickVoice(this.c.gender, this.voiceName[this.c.id]);
                if (pick.voice) u.voice = pick.voice;
                // a man with only women's voices on the device: lower the voice a little
                u.pitch = (this.c.pitch || 1) * (this.c.gender === 'm' && !pick.match ? 0.78 : 1);
                u.onstart = () => { sp.t0 = performance.now(); };
                u.onboundary = (e) => {
                    if (e.name && e.name !== 'word') return;
                    sp.boundary = true;
                    const now = performance.now(), want = sp.times[e.charIndex] || 0, at = now - sp.t0 + sp.offset;
                    if (Math.abs(want - at) > 90) sp.offset += want - at;
                };
                u.onend = finish; u.onerror = finish;
                speechSynthesis.speak(u);
                // a safety net if the browser never says it ended
                setTimeout(() => { if (!sp.done && !speechSynthesis.speaking) finish(); }, sp.total + 6000);
            });
        }

        // ---------- every frame ----------
        _frame(now) {
            this._raf = requestAnimationFrame(this._frame);
            const t = now / 1000, c = this.cur, M = MOODS[this.mood] || MOODS.neutral;
            let reactMood = null;
            this.reacts = this.reacts.filter(r => now - r.t0 < r.dur);
            for (const r of this.reacts) if (r.kind === 'hmm') reactMood = MOODS.hmm;
            const mood = reactMood || M;

            // mouth target
            let v = VIS.rest;
            const sp = this.speech;
            if (sp && now >= sp.t0) {
                const at = now - sp.t0 + sp.offset;
                if (at < sp.total) {
                    let lo = 0, hi = sp.times.length - 1;
                    while (lo < hi) { const mid = (lo + hi + 1) >> 1; if (sp.times[mid] <= at) lo = mid; else hi = mid - 1; }
                    v = VIS[viseme(sp.text, lo)] || VIS.rest;
                }
            }
            const speaking = !!sp;
            const tgt = {
                o: Math.max(v.o * (speaking && mood.ob ? 1.1 : 1), speaking ? 0 : mood.ob), w: v.w, r: Math.max(v.r, speaking ? 0 : mood.rb),
                t: Math.max(v.t, speaking ? 0 : mood.tb), p: v.p
            };
            const km = speaking ? 0.42 : 0.2, kf = 0.1;
            for (const k of ['o', 'w', 'r', 't', 'p']) c[k] = lerp(c[k], tgt[k], km);
            for (const k of ['bh', 'bt', 'ba', 'sq', 's', 'bl']) c[k] = lerp(c[k], mood[k], kf);

            // eyes: blink and gaze
            if (now > this.blink.next) { this.blink.until = now + 140; this.blink.next = now + 2200 + Math.random() * 3200; if (Math.random() < .15) this.blink.next = now + 320; }
            if (now > this.gaze.next) {
                const st = this.state;
                if (st === 'thinking') { this.gaze.x = 3 + Math.random(); this.gaze.y = -4; this.gaze.next = now + 1200; }
                else if (st === 'listening') { const away = Math.random() < .3; this.gaze.x = away ? (Math.random() * 4 - 2) : 0; this.gaze.y = away ? Math.random() * 2 : 0; this.gaze.next = now + 900 + Math.random() * 2200; }
                else { this.gaze.x = Math.random() * 3 - 1.5; this.gaze.y = Math.random() * 2 - 1; this.gaze.next = now + 700 + Math.random() * 2500; }
            }
            c.gx = lerp(c.gx, this.gaze.x, .25); c.gy = lerp(c.gy, this.gaze.y, .25);

            // head
            let ang = 0, dy = 0;
            if (this.state === 'speaking') { ang = Math.sin(t * 1.7) * 1.6 + Math.sin(t * 0.9) * 0.8; dy = Math.sin(t * 2.3) * 0.6; }
            else if (this.state === 'listening') { ang = -4 + Math.sin(t * 0.7) * 0.8; }
            else if (this.state === 'thinking') { ang = 3 + Math.sin(t * 0.8) * 0.5; }
            else { ang = Math.sin(t * 0.6) * 1.1; }
            if (this.mood === 'laugh') { dy -= Math.abs(Math.sin(t * 9)) * 2.2; ang += Math.sin(t * 4.5) * 1.5; }
            for (const r of this.reacts) {
                const p = (now - r.t0) / r.dur;
                if (r.kind === 'nod') dy += Math.sin(p * Math.PI * 2) * 3.2 * (1 - p);
                if (r.kind === 'hmm') ang += Math.sin(p * Math.PI) * 3;
            }
            c.ang = lerp(c.ang, ang, .12); c.dy = lerp(c.dy, dy, .3);

            // hand
            if (this.handMode !== 'none' && now > this.handUntil) this.handMode = 'none';
            let hx = 250, hy = 360, ha = 0;
            if (this.handMode === 'wave') { hx = 236; hy = 182; ha = Math.sin(t * 11) * 16; }
            else if (this.handMode === 'gesture') { hx = 224; hy = 250 + Math.sin(t * 4) * 4; ha = -32 + Math.sin(t * 3) * 9; }
            c.hx = lerp(c.hx, hx, .14); c.hy = lerp(c.hy, hy, .14); c.ha = lerp(c.ha, ha, .3);

            this._render(now);
        }
        _render(now) {
            const c = this.cur, e = this.els;
            e.head.setAttribute('transform', `rotate(${f1(c.ang)} 150 200) translate(0 ${f1(c.dy)})`);
            e.body.setAttribute('transform', `translate(0 ${f1(Math.sin(now / 1000 * 1.6) * 0.8)})`);
            // brows
            const bh = c.bh, bt = c.bt;
            e.browL.setAttribute('d', `M115 ${f1(109 - bh + bt)} Q127 ${f1(101 - bh - bt * .5)} 140 ${f1(106 - bh - bt * 3.5)}`);
            e.browR.setAttribute('d', `M160 ${f1(106 - bh - bt * 3.5 - c.ba)} Q173 ${f1(101 - bh - bt * .5 - c.ba)} 185 ${f1(109 - bh + bt - c.ba)}`);
            // eyes
            const blink = now < this.blink.until ? 0.08 : 1;
            const arcs = Math.max(0, Math.min(1, (c.sq - 0.4) / 0.15));
            e.happy.setAttribute('opacity', f1(arcs * 10) / 10);
            const sy = arcs > 0.5 ? 0.02 : Math.max(0.08, Math.min(blink, 1 - c.sq));
            for (const g of e.eyes) { const x = +g.dataset.cx; g.setAttribute('transform', `translate(${x} 129) scale(1 ${f1(sy * 100) / 100}) translate(${-x} -129)`); }
            for (const p of e.pupils) p.setAttribute('transform', `translate(${f1(c.gx)} ${f1(c.gy)})`);
            for (const ch of e.cheeks) ch.setAttribute('opacity', f1(c.bl * 10) / 10);
            e.dots.setAttribute('opacity', this.state === 'thinking' ? 1 : 0);
            e.hand.setAttribute('transform', `translate(${f1(c.hx)} ${f1(c.hy)}) rotate(${f1(c.ha)})`);
            // mouth
            const cx = 150, cy = 167, s = c.s;
            const hw = 10 + 7 * c.w - 5 * c.r - 1.5 * c.p;
            const Ly = cy - 3.2 * s, Lx = cx - hw, Rx = cx + hw;
            if (c.o < 0.06) {
                const sag = 4 + 5 * s - 3 * c.p;
                const d = `M${f1(Lx)} ${f1(Ly)} Q${cx} ${f1(cy + sag)} ${f1(Rx)} ${f1(Ly)}`;
                e.mline.setAttribute('d', d); e.mline.setAttribute('stroke-width', f1(3.2 + 1.3 * c.p));
                e.mfill.setAttribute('d', ''); e.mclip.setAttribute('d', ''); e.teeth.setAttribute('height', 0); e.tongue.setAttribute('ry', 0);
                return;
            }
            const r = c.r, o = c.o;
            const top = cy - 1 - 2.5 * o * (0.5 + 0.5 * r) - 0.5 * s;
            const bot = cy + 2 + 17 * o * (1 - 0.25 * c.w) + (s > 0 ? 2 * s * o : 0);
            const a = 0.3 * (1 - r), b = 1 - 0.45 * r, k = 0.4 + 0.15 * r;
            const d = `M${f1(Lx)} ${f1(Ly)}` +
                ` C${f1(Lx + hw * a)} ${f1(Ly + (top - Ly) * b)} ${f1(cx - hw * k)} ${f1(top)} ${cx} ${f1(top)}` +
                ` C${f1(cx + hw * k)} ${f1(top)} ${f1(Rx - hw * a)} ${f1(Ly + (top - Ly) * b)} ${f1(Rx)} ${f1(Ly)}` +
                ` C${f1(Rx - hw * a)} ${f1(Ly + (bot - Ly) * b)} ${f1(cx + hw * k)} ${f1(bot)} ${cx} ${f1(bot)}` +
                ` C${f1(cx - hw * k)} ${f1(bot)} ${f1(Lx + hw * a)} ${f1(Ly + (bot - Ly) * b)} ${f1(Lx)} ${f1(Ly)} Z`;
            e.mfill.setAttribute('d', d); e.mclip.setAttribute('d', d); e.mline.setAttribute('d', d); e.mline.setAttribute('stroke-width', 2.2);
            e.teeth.setAttribute('y', f1(top - 2)); e.teeth.setAttribute('height', f1(Math.max(0, (2 + 4.2 * c.t) * Math.min(1, o * 4))));
            e.tongue.setAttribute('cy', f1(bot - 2)); e.tongue.setAttribute('rx', f1(hw * 0.55)); e.tongue.setAttribute('ry', f1(Math.max(0, (o - 0.3) * 7)));
        }
        destroy() { cancelAnimationFrame(this._raf); this.stop(); this.host.innerHTML = ''; }
    }
    Examiner.frenchVoices = frenchVoices;
    window.Examiner = Examiner;
})();
