import glob, re, os

fpath = glob.glob('ERB/KOUJO/*新設*.ERB')[0]
with open(fpath, 'r', encoding='cp932') as f:
    lines = f.readlines()

print('Checking all conditions in template...')

# Load Talent.csv, Flag.csv, Cflag.csv, Tflag.csv
talents = {}
with open('CSV/Talent.csv', 'r', encoding='cp932') as f:
    for l in f:
        p = l.strip().split(',')
        if len(p) >= 2 and p[0].isdigit():
            talents[int(p[0])] = p[1]

cflags = {}
with open('CSV/Cflag.csv', 'r', encoding='cp932') as f:
    for l in f:
        p = l.strip().split(',')
        if len(p) >= 2 and p[0].isdigit():
            cflags[int(p[0])] = p[1]

print(f'Known talents: {len(talents)}, cflags: {len(cflags)}')

out = []
for idx, line in enumerate(lines):
    ls = line.strip()
    if ls.startswith('IF ') or ls.startswith('ELSEIF ') or ls.startswith('CASE '):
        # find TALENT:xxx
        for m in re.findall(r'TALENT(?::[A-Za-z0-9_]+)?:(\d+)', ls):
            t_id = int(m)
            if t_id not in talents:
                out.append(f'Line {idx+1}: Unknown TALENT:{t_id} in `{ls}`')
        # find CFLAG:xxx
        for m in re.findall(r'CFLAG(?::[A-Za-z0-9_]+)?:(\d+)', ls):
            c_id = int(m)
            if c_id not in cflags:
                out.append(f'Line {idx+1}: Unknown CFLAG:{c_id} in `{ls}`')

print(f'Issues found: {len(out)}')
for o in out[:30]:
    print(o)
