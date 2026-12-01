#!/usr/bin/env python3
"""Merge the past-exam speaking questions into the TCF theme files.

Sources (this folder):
  source-s2.txt, source-s3.txt  the role-plays and opinion topics as shared (one "Sujet (FR):<tab>…" per line)
  s1.tsv  number | topic | French | English          (Speaking 1, the interview questions)
  s2.tsv  number | topic | French title | English title
  s3.tsv  number | topic | English                   (French = the line in source-s3.txt)

Each question becomes a prompt in content/tcf/<topic>.json with id S1.1nn / S2.1nn / S3.1nn (100 + its
number, so ids never clash with the theme pack's own S2.1–S2.10), "exam": its number and "src": "exam".
They have no stored answer: the Speaking page asks the AI for a model answer (and keeps it).
Running this again first removes every "src": "exam" prompt, so it is safe to re-run.
Also refreshes the task counts in content/tcf/index.json.

  python3 tools/exam-bank/build.py
"""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TCF = HERE.parent.parent / 'content' / 'tcf'

# Small fixes to the shared text (typos, labels in front of the task)
FIXES = {
    ('S2', 67): ('comment cela se (tarifs', 'comment cela se passe (tarifs'),
    ('S2', 273): ('Cours de musique → ', ''),
    ('S2', 302): ('Voyage à la campagne → ', ''),
    ('S2', 328): ('. Nous sommes amis(e)s.', 'Nous sommes ami(e)s.'),
    ('S2', 261): ('Je suis un(e) ami(e) francophone.', 'Je suis un(e) ami(e) francophone.'),
}


def clean(s):
    s = s.replace('’', "'").replace(' ', ' ').replace(' ', ' ')
    s = re.sub(r'\s+', ' ', s).strip()
    s = re.sub(r'\s+([?!:;])', r' \1', s)          # one space before ? ! : ; (French typography, as in the packs)
    s = s.replace(' )', ')').replace('( ', '(')
    if s and s[-1] not in '.?!)…':
        s += '.'
    return s


def source(name):
    out = {}
    for n, line in enumerate((HERE / name).read_text(encoding='utf-8').splitlines(), 1):
        m = re.match(r'^Sujet \(FR\):\s*(.*)$', line.strip())
        if m and m.group(1).strip():
            out[n] = m.group(1).strip()
    return out


def tsv(name, cols):
    rows = []
    for line in (HERE / name).read_text(encoding='utf-8').splitlines():
        if not line.strip() or line.startswith('#'):
            continue
        parts = line.split('\t')
        if len(parts) != cols:
            sys.exit(f'{name}: expected {cols} columns: {line!r}')
        rows.append([int(parts[0])] + [p.strip() for p in parts[1:]])
    return rows


def main():
    slugs = [t['slug'] for t in json.loads((TCF / 'index.json').read_text(encoding='utf-8'))['themes']]
    themes = {s: json.loads((TCF / f'{s}.json').read_text(encoding='utf-8')) for s in slugs}
    for t in themes.values():
        t['prompts'] = [p for p in t['prompts'] if p.get('src') != 'exam']

    added = {s: [] for s in slugs}

    def add(slug, task, n, p):
        if slug == '-':
            return
        if slug not in themes:
            sys.exit(f'{task} {n}: unknown topic {slug!r}')
        base = {'id': f'{task}.{100 + n}', 'task': task, 'exam': n, 'src': 'exam'}
        base.update(p)
        base.update({'answer': [], 'answer_en': [], 'followup': '', 'followup_en': ''})
        added[slug].append(base)

    for n, slug, fr, en in tsv('s1.tsv', 4):
        q = clean(fr)
        add(slug, 'S1', n, {'title': q, 'title_en': en, 'prompt': [q], 'prompt_en': [en]})

    s2 = source('source-s2.txt')
    rows = tsv('s2.tsv', 4)
    if sorted(r[0] for r in rows) != sorted(s2):
        sys.exit('s2.tsv and source-s2.txt do not have the same numbers')
    for n, slug, fr, en in rows:
        text = s2[n]
        if ('S2', n) in FIXES:
            a, b = FIXES[('S2', n)]
            text = text.replace(a, b)
        add(slug, 'S2', n, {'title': fr, 'title_en': en, 'prompt': [clean(text)], 'prompt_en': []})

    s3 = source('source-s3.txt')
    rows = tsv('s3.tsv', 3)
    if sorted(r[0] for r in rows) != sorted(s3):
        sys.exit('s3.tsv and source-s3.txt do not have the same numbers')
    for n, slug, en in rows:
        add(slug, 'S3', n, {'title': clean(s3[n]), 'title_en': en, 'prompt': [], 'prompt_en': []})

    # Writing (writing/): the subjects as exported, ranked by how often they were seen
    sys.path.insert(0, str(HERE / 'writing'))
    from parse import parse
    MONTHS = {'janvier': 1, 'fevrier': 2, 'février': 2, 'mars': 3, 'avril': 4, 'mai': 5, 'juin': 6, 'juillet': 7,
              'aout': 8, 'août': 8, 'septembre': 9, 'octobre': 10, 'novembre': 11, 'decembre': 12, 'décembre': 12}
    NAMES = ['', 'janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre']

    def last_seen(months):
        seen = []
        for m in months:
            parts = m.split()
            if len(parts) == 2 and parts[0].lower() in MONTHS and parts[1].isdigit() and int(parts[1]) >= 2020:
                seen.append((int(parts[1]), MONTHS[parts[0].lower()]))
        return f'{NAMES[max(seen)[1]]} {max(seen)[0]}' if seen else ''

    def no_counts(text):   # "(120 mots minimum / 150 mots maximum)": the page shows the limits itself
        return re.sub(r'\s*\(?\s*\d+\s*mots\s*minimum\s*/\s*\d+\s*mots\s*maximum\s*\)?\.?', '', text).strip()

    for task in ('W1', 'W2', 'W3'):
        src = {x['n']: x for x in parse(str(HERE / 'writing' / f'source-{task.lower()}.txt'))}
        rows = tsv(f'writing/{task.lower()}.tsv', 4)
        if sorted(r[0] for r in rows) != sorted(src):
            sys.exit(f'writing/{task.lower()}.tsv and its source do not have the same numbers')
        for n, slug, fr, en in rows:
            x = src[n]
            if task == 'W3':
                docs = [re.sub(r'^(Document|Opinion|Avis)\s*\d\s*:\s*', '', x.get(k, '')).strip() for k in ('Document 1', 'Document 2')]
                prompt = [f'Document {i + 1}. {clean(d)}' for i, d in enumerate(docs) if d]
            else:
                prompt = [clean(no_counts(x['Sujet']))]
            add(slug, task, n, {'title': fr, 'title_en': en, 'prompt': prompt, 'prompt_en': [], 'freq': x['freq'], 'last': last_seen(x['months'])})

    order = {'W1': 0, 'W2': 1, 'W3': 2, 'S1': 3, 'S2': 4, 'S3': 5}
    for s, t in themes.items():
        own = t['prompts']
        new = sorted(added[s], key=lambda p: (order[p['task']], p['exam']))
        # keep each task's own questions first, then its past-exam questions
        t['prompts'] = sorted(own + new, key=lambda p: (order[p['task']], p.get('src') == 'exam', p.get('exam', 0)))
        (TCF / f'{s}.json').write_text(json.dumps(t, ensure_ascii=False), encoding='utf-8')

    ix_path = TCF / 'index.json'
    ix = json.loads(ix_path.read_text(encoding='utf-8'))
    for meta in ix['themes']:
        counts, exam = {}, {}
        for p in themes[meta['slug']]['prompts']:
            counts[p['task']] = counts.get(p['task'], 0) + 1
            if p.get('src') == 'exam':
                exam[p['task']] = exam.get(p['task'], 0) + 1
        meta['tasks'] = {k: counts[k] for k in sorted(counts, key=order.get)}
        meta['exam'] = {k: exam[k] for k in sorted(exam, key=order.get)}
    ix_path.write_text(json.dumps(ix, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')

    tot = {k: sum(1 for s in slugs for p in added[s] if p['task'] == k) for k in ('W1', 'W2', 'W3', 'S1', 'S2', 'S3')}
    print('Added past-exam questions:', tot)
    for s in slugs:
        c = {k: sum(1 for p in added[s] if p['task'] == k) for k in ('S1', 'S2', 'S3')}
        print(f'  {s:15} S1 {c["S1"]:3}  S2 {c["S2"]:3}  S3 {c["S3"]:3}')


if __name__ == '__main__':
    main()
    import themes   # then give every question its theme (1–70)
    themes.main()
