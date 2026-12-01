import re, sys, json
def parse(path):
    txt = open(path, encoding='utf-8').read()
    out = []
    for block in re.split(r'\n─+\n(?=\s*#\d+)', txt):
        m = re.match(r'\s*#(\d+)\s*\|\s*Frequency:\s*(\d+)\s*\|\s*Months:\s*(.*)', block)
        if not m: continue
        n, freq, months = int(m.group(1)), int(m.group(2)), [x.strip() for x in m.group(3).split('|')]
        body = block.split('\n', 1)[1]
        fr = {}
        for key, val in re.findall(r'^\s*(Sujet|Document \d) \(FR\):\s*\n(.*?)(?=^\s*(?:ترجمه|Document \d \((?:FA|FR)\)|─)|\Z)', body, re.S | re.M):
            fr[key] = re.sub(r'\s+', ' ', val).strip()
        out.append({'n': n, 'freq': freq, 'months': months, **fr})
    return out
if __name__ == '__main__':
    for t in ('w1', 'w2', 'w3'):
        d = parse(f'source-{t}.txt'); print(t, len(d), [x['n'] for x in d if not (x.get('Sujet') or x.get('Document 1'))])
