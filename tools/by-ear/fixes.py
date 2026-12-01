# tools/by-ear/fixes.py - the corrections kept on top of the « by ear » word data:
#   levels.txt    per-word A1–C2 levels (topics only give the default)
#   examples.txt  example sentences for words that had none
# Used by build.py (the app) and by apply_fixes.py (the standalone page's words.json).
import json, os, re
H = os.path.dirname(os.path.abspath(__file__))
LEVELS = ('A1', 'A2', 'B1', 'B2', 'C1', 'C2')

def _lines(name):
    p = os.path.join(H, name)
    if not os.path.exists(p): return []
    return [l.rstrip('\n') for l in open(p, encoding='utf-8') if l.strip() and not l.startswith('#')]

def levels():
    out = {}
    for l in _lines('levels.txt'):
        lv, rest = l.split(':', 1); lv = lv.strip()
        assert lv in LEVELS, l
        for w in rest.split(' | '):
            w = w.strip()
            assert w not in out or out[w] == lv, ('two levels for', w)
            out[w] = lv
    return out

def examples():
    # word ⟶ French sentence ⟶ English sentence, one per line, separated by " ⟶ "
    out = {}
    for l in _lines('examples.txt'):
        parts = [p.strip() for p in l.split(' ⟶ ')]
        assert len(parts) == 3 and all(parts), l
        out[parts[0]] = (parts[1], parts[2])
    return out

def apply(W, strict=True):
    """W is the words.json object ({topics, words}); changes it in place and returns what changed."""
    names = {d['v'] for d in W['words']}
    L, X = levels(), examples()
    missing = sorted((set(L) | set(X)) - names)
    if strict and missing: raise SystemExit('Not in the word list: ' + ', '.join(missing))
    n_l = n_x = 0
    for d in W['words']:
        if d['v'] in L and d['l'] != L[d['v']]: d['l'] = L[d['v']]; n_l += 1
        if d['v'] in X and not d.get('ex'): d['ex'], d['exe'] = X[d['v']]; n_x += 1
    # the debate connectors are in Connectors & Small Words too
    T = '3. Connectors & Small Words'
    for d in W['words']:
        if d['v'] in ("d'ailleurs", 'quand bien même', "il n'en demeure pas moins que", 'compte tenu de', 'en somme', 'à première vue') and T not in d['tp']:
            d['tp'] = [T] + d['tp']
    return n_l, n_x

def verb_levels():
    out = {}
    for l in _lines('verb_levels.txt'):
        lv, rest = l.split(':', 1); lv = lv.strip()
        assert lv in LEVELS, l
        for w in rest.split(' | '):
            w = w.strip(); assert w not in out, ('twice', w); out[w] = lv
    return out

def verb_level(r):
    if r is None: return 'C1'
    return 'A1' if r <= 300 else 'A2' if r <= 800 else 'B1' if r <= 1800 else 'B2' if r <= 3500 else 'C1' if r <= 5500 else 'C2'

def apply_verbs(V):
    """V is the verbs list; gives every verb an A1–C2 level. Returns the names in verb_levels.txt not in the list."""
    L = verb_levels()
    for d in V:
        d['l'] = L.get(d['v']) or verb_level(d.get('r'))
    names = {d['v'] for d in V}
    return sorted(set(L) - names)

def verb_themes():
    out = {}
    for l in _lines('verb_themes.txt'):
        v, codes = l.rsplit(':', 1)
        out[v.strip()] = [int(c) for c in codes.split(',')]
    return out

def apply_verb_themes(V):
    """Gives every verb its themes (th: up to two numbers); a reflexive verb without its own line takes its base verb's."""
    T = verb_themes()
    base = lambda v: re.sub(r"^(se |s')", '', v)
    for d in V:
        d['th'] = T.get(d['v']) or T.get(base(d['v'])) or []
    return sorted(d['v'] for d in V if not d['th'])
