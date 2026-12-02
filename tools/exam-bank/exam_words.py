#!/usr/bin/env python3
"""Files the 1,066 TCF exam words (content/by-ear/lexique.json, "Mon lexique TCF") into the 70 shared themes.

Writes content/vocab/exam-words.json: { "<theme>": [ word, … ] } where a word is
  { fr, key, en, g ('m'|'f'|''), pos ('verb'|''), group, tier ('core'|'useful'|'spec'), hook, ff, ex }
and adds "x": <number of exam words> to each theme in js/themes.js (the Vocab topic list shows "📋 +N").

key is the shared word-bank key of the lexique's own French (js/word-bank.js key()), so a word ticked in
Mon lexique TCF stays ticked in Vocab. A word in two TCF topics goes into both themes.

  python3 tools/exam-bank/exam_words.py
"""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
# Lexique topic -> theme (Vocab topic number, or 66–70 for the exam subjects the topics don't cover)
TO_THEME = {
    'sante': 45, 'travail': 27, 'environnement': 31, 'voyages': 22, 'loisirs': 26, 'technologie': 48, 'logement': 37,
    'education': 33, 'societe': 41, 'consommation': 19, 'immigration': 66, 'agriculture': 18, 'culture': 39, 'egalite': 67,
    'economie': 40, 'temps': 68, 'changement': 42, 'avenir': 69, 'psychologie': 46, 'justice': 43, 'medias': 38,
    'politique': 41, 'mondialisation': 70, 'cadre': 47,
}
ARTICLE = re.compile(r"^(le |la |les |l['’]|un |une )", re.I)


def key(fr):   # same as WordBank.key() in js/word-bank.js
    s = re.sub(r'^\d[\d\s]*\s·\s', '', str(fr or ''))
    s = re.sub(r'^le/la ', '', s, flags=re.I).strip()
    if ' / ' in s and not re.search(r'[.?!…]$', s):
        s = s.split(' / ')[0]
    s = s.lower().replace('’', "'")
    s = ARTICLE.sub('', s)
    return re.sub(r'\s+', ' ', s).strip()


def main():
    lex = json.loads((ROOT / 'content/by-ear/lexique.json').read_text(encoding='utf-8'))
    # example sentences from the theme packs (content/tcf/<topic>.json), by key
    ex = {}
    for p in (ROOT / 'content/tcf').glob('*.json'):
        if p.name in ('index.json', 'speaking-list.json', 'writing-list.json'):
            continue
        for w in json.loads(p.read_text(encoding='utf-8')).get('words', []):
            if w.get('ex'):
                ex.setdefault(key(w['fr']), w['ex'])
    out = {}
    for w in lex['words']:
        fr = w['fr'][0].lower() + w['fr'][1:] if w['fr'][:1].isupper() and not w['fr'][1:2].isupper() else w['fr']
        g = 'm' if str(w.get('g', '')).startswith('m') else 'f' if str(w.get('g', '')).startswith('f') else ''
        k = key(w['fr'])
        en = w['en'][0].lower() + w['en'][1:] if w['en'][:1].isupper() and not w['en'][1:2].isupper() else w['en']
        item = {'fr': fr, 'key': k, 'en': en, 'g': g, 'pos': 'verb' if w.get('v') else '', 'group': w.get('grp', ''),
                'tier': w.get('tier', ''), 'hook': (w.get('h') or [''])[0], 'ff': w.get('ff', ''), 'ex': ex.get(k, '')}
        for t in w.get('t', []):
            n = TO_THEME[t]
            lst = out.setdefault(str(n), [])
            if not any(x['key'] == k for x in lst):
                lst.append(item)
    for lst in out.values():   # by group, then as in the lexique
        order = []
        [order.append(x['group']) for x in lst if x['group'] not in order]
        lst.sort(key=lambda x: order.index(x['group']))
    dest = ROOT / 'content/vocab/exam-words.json'
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(out, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    # the counts into js/themes.js
    tj = ROOT / 'js/themes.js'
    src = tj.read_text(encoding='utf-8')
    m = re.search(r'^window\.THEMES = (\[.*?\]);\n', src, re.S | re.M)
    themes = json.loads(m.group(1))
    for t in themes:
        t.pop('x', None)
        if str(t['id']) in out:
            t['x'] = len(out[str(t['id'])])
    src = src[:m.start(1)] + json.dumps(themes, ensure_ascii=False) + src[m.end(1):]
    if '"x"' in src and '// x:' not in src:
        src = src.replace("// window.themeById(id)", "// x: how many TCF exam words the theme has (tools/exam-bank/exam_words.py; Vocab shows \"📋 +x\").\n// window.themeById(id)")
    tj.write_text(src, encoding='utf-8')
    words = sum(len(v) for v in out.values())
    print(f'{len(lex["words"])} lexique words -> {words} placements in {len(out)} themes')
    print({int(k): len(v) for k, v in sorted(out.items(), key=lambda kv: int(kv[0]))})


if __name__ == '__main__':
    main()
