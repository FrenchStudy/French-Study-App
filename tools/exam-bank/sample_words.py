# The words of the written sample answers (Speaking Tâche 2/3, Writing Tâche 1-3), in one list for
# Vocab → ⭐ My words: content/tcf/sample-words.json  { "w": [[fr, en, [themes], "S2 S3 W1…", example, answers, like], …] }
# Each row: [fr, en, [themes], "S2 S3 W1…", example, answers, like]; answers = how many sample answers list the word;
# like = looks like English? (yes / close / no / false friend), from content/tcf/sample-like.json.
# The list is sorted by it, most useful first.
# One row per word (same key as js/word-bank.js), with every theme and task it appears in, and a short
# sentence from a sample answer that uses it. Run after changing s2-models / s3-models / w-models.
import json, os, re, unicodedata
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
C = lambda f: os.path.join(ROOT, 'content', 'tcf', f)
load = lambda f: json.load(open(C(f))) if os.path.exists(C(f)) else {}

ART = re.compile(r"^(le |la |les |l['’]|un |une )", re.I)
def key(fr):   # same as WordBank.key()
    s = re.sub(r'^\d[\d\s]*\s·\s', '', str(fr)); s = re.sub(r'^le/la ', '', s, flags=re.I).strip()
    if ' / ' in s and not re.search(r'[.?!…]$', s): s = s.split(' / ')[0]
    return re.sub(r'\s+', ' ', ART.sub('', s.lower().replace('’', "'"))).strip()
def plain(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn').replace('’', "'")
def sentences(texts): return [x.strip() for t in texts for x in re.split(r'(?<=[.!?])\s+', t.replace('\n', ' ')) if x.strip()]
def example(fr, sents):
    words = [w for w in re.findall(r"[\w'’-]+", ART.sub('', fr.split(' / ')[0].replace('…', ''))) if len(w) > 2 and w.lower() not in ('quelqu', 'chose', 'avec', 'pour', 'dans', 'son', 'une', 'des')]
    if not words: return ''
    stem = plain(max(words, key=len))[:max(4, len(max(words, key=len)) - 2)]
    hits = [x for x in sents if stem in plain(x) and 25 <= len(x) <= 160]
    return min(hits, key=len) if hits else ''

# exam number -> theme, per task
TH = {}
for f in ('speaking-list.json', 'writing-list.json'):
    for q in load(f).get('q', []):
        if q.get('s') == 'exam': TH[(q['t'], q['n'])] = q.get('th', 0)

rows = {}
def add(task, n, words, texts):
    sents = sentences(texts)
    for fr, en in words:
        k = key(fr)
        if not k: continue
        r = rows.setdefault(k, {'fr': fr, 'en': en, 'th': [], 'src': [], 'ex': '', 'n': 0, 'seen': set()})
        if (task, n) not in r['seen']: r['seen'].add((task, n)); r['n'] += 1
        th = TH.get((task, int(n)), 0)
        if th and th not in r['th']: r['th'].append(th)
        if task not in r['src']: r['src'].append(task)
        if not r['ex']: r['ex'] = example(fr, sents)
for n, m in load('s2-models.json').items():
    add('S2', n, m.get('w', []), [m.get('o', '')] + [q[0] for q in m.get('q', [])] + list(m.get('r', [])) + [m.get('c', '')])
for n, m in load('s3-models.json').items():
    add('S3', n, m.get('w', []), m.get('a', []) + m.get('s', []))
for k, m in load('w-models.json').items():
    add(k[:2], k.split('.')[1], m.get('w', []), m.get('a', []))

# Like English? (yes / close / no / false friend), labelled by hand in content/tcf/sample-like.json, by word key.
# A word with no label yet gets '' (it then shows under no "Like English?" choice): label new words there.
LIKE = load('sample-like.json')
out = [[r['fr'], r['en'], sorted(r['th']), ' '.join(r['src']), r['ex'], r['n'], LIKE.get(key(r['fr']), '')] for r in rows.values()]
out.sort(key=lambda r: (-r[5], plain(ART.sub('', r[0]))))
json.dump({'w': out}, open(C('sample-words.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
missing = [r[0] for r in out if not r[6]]
if missing: print(len(missing), 'words have no "Like English?" label in sample-like.json, e.g.', ', '.join(missing[:8]))
print(len(out), 'words ·', sum(1 for r in out if r[5] >= 5), 'core ·', sum(1 for r in out if r[5] >= 3), 'in 3+ ·', sum(1 for r in out if r[4]), 'with an example ·', sum(1 for r in out if not r[2]), 'without a theme')
