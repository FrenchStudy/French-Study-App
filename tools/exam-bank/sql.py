#!/usr/bin/env python3
"""Write supabase/speaking/02_bank_s1..s3.sql and supabase/writing/02_bank_w1..w3.sql: the question banks as SQL inserts.

Every speaking question in content/tcf/<topic>.json (past exam and practice), with its theme (run themes.py
first; build.py does). Re-running the SQL updates the rows (on conflict … do update), so it is safe to run again.

  python3 tools/exam-bank/sql.py
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
TCF = ROOT / 'content' / 'tcf'
OUT = ROOT / 'supabase' / 'speaking'
COLS = ['id', 'task', 'source', 'theme', 'tcf_theme', 'exam_no', 'level', 'title', 'title_en', 'fr', 'en', 'owner']


def lit(v):
    if v is None:
        return 'null'
    if isinstance(v, int):
        return str(v)
    return "'" + str(v).replace("'", "''") + "'"


def main():
    ix = json.loads((TCF / 'index.json').read_text(encoding='utf-8'))
    rows = {'S1': [], 'S2': [], 'S3': [], 'W1': [], 'W2': [], 'W3': []}
    for meta in ix['themes']:
        t = json.loads((TCF / f'{meta["slug"]}.json').read_text(encoding='utf-8'))
        for p in t['prompts']:
            if p['task'] not in rows:
                continue
            fr = p['title'] if p['task'] == 'S3' else '\n'.join(p['prompt'])
            en = p.get('title_en', '') if p['task'] == 'S3' else ' '.join(p.get('prompt_en') or []) or None
            rows[p['task']].append([f'tcf-{t["slug"]}-{p["id"]}', p['task'], 'exam' if p.get('src') == 'exam' else 'pack',
                                    p.get('th'), t['slug'], p.get('exam') or None, 'B2', p['title'], p.get('title_en') or None, fr, en, None])
    for task, rs in rows.items():
        kind = 'speaking' if task[0] == 'S' else 'writing'
        OUT = ROOT / 'supabase' / kind
        OUT.mkdir(parents=True, exist_ok=True)
        rs.sort(key=lambda r: r[0])
        parts = [f'-- 02_bank_{task.lower()}.sql (made by tools/exam-bank/sql.py: do not edit by hand)\n'
                 f'-- The {len(rs)} {task} questions of the {kind} bank. Run after 01_{kind}.sql. Safe to run again.\n']
        for i in range(0, len(rs), 100):
            vals = ',\n'.join('(' + ', '.join(lit(v) for v in r) + ')' for r in rs[i:i + 100])
            parts.append(f'insert into "French-schema".{kind}_questions ({", ".join(COLS)}) values\n{vals}\n'
                         'on conflict (id) do update set task = excluded.task, source = excluded.source, theme = excluded.theme, '
                         'tcf_theme = excluded.tcf_theme, exam_no = excluded.exam_no, title = excluded.title, title_en = excluded.title_en, '
                         'fr = excluded.fr, en = excluded.en;\n')
        parts.append(f"select count(*) as {task.lower()}_questions from \"French-schema\".{kind}_questions where task = '{task}' and owner is null;\n")
        (OUT / f'02_bank_{task.lower()}.sql').write_text('\n'.join(parts), encoding='utf-8')
        print(task, len(rs))


if __name__ == '__main__':
    main()
